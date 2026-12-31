// What things are worth: on Steam's market, in the inventory and on the pages of badges. page.js loads right after this
// file and puts the row into its box. Nothing here sells, buys or confirms: the only link leads to Steam's own page.
globalThis.siaMarket = ({ t, make, send, number, day, settings, redraw, language }) => {
  const LISTING = /^\/market\/listings\/(\d+)\/([^/?#]+)/;
  const CARDS = /^\/(?:id|profiles)\/[^/]+\/gamecards\/(\d+)/;
  const INVENTORY = /^\/(?:id|profiles)\/[^/]+\/inventory(?:\/|$)/;
  const ASSET = /^(?:item)?(\d{1,10}_\d{1,20}_\d{1,20})$/;
  const HALF_AN_HOUR = 30 * 60_000;
  const FIVE_MINUTES = 5 * 60_000;
  const community = location.hostname === "steamcommunity.com";

  const things = new Map();       // "753/753-Sack of Gems" -> { value, at }
  const assets = new Map();       // "753_6_123" -> the same; only what lies in the own inventory gets a value
  const holders = new Map();      // element that carries a sign -> { key, asset, sign }
  let currency = "EUR";
  let here = null;                // what the page is about: { kind: "thing" | "cards" | "inventory", … }
  let where = "";                 // its address; the market changes pages without loading a new one
  let row = null;                 // the program's answer about it
  let rowAt = 0;
  let pressed = false;            // somebody asked for the prices of this badge
  let opened = false;             // the list of missing cards
  let soon = 0;
  let quiet = 0;                  // the program did not answer: do not ask at every little change of the page
  let busy = false;

  const money = (value, unit = currency) => new Intl.NumberFormat(language(), { style: "currency", currency: unit }).format(value);
  const ltr = (text) => `\u2066${text}\u2069`;
  const percent = (value) => ltr(`${value > 0 ? "+" : value < 0 ? "−" : ""}${number(Math.abs(value), 0)} %`);

  function thingOf(address) {
    try {
      const url = new URL(address, location.href);
      const found = url.hostname === "steamcommunity.com" ? LISTING.exec(url.pathname) : null;
      return found ? { app: Number(found[1]), name: decodeURIComponent(found[2]) } : null;
    } catch {
      return null;                // an address that is none
    }
  }

  function pageOf() {
    if (!community) return null;
    const thing = thingOf(location.href);
    if (thing) return settings()?.market ? { kind: "thing", ...thing } : null;
    const cards = CARDS.exec(location.pathname);
    if (cards) return settings()?.cards ? { kind: "cards", appid: Number(cards[1]), foil: new URLSearchParams(location.search).get("border") === "1" } : null;
    return INVENTORY.test(location.pathname) && settings()?.inventory ? { kind: "inventory" } : null;
  }

  // -- what is on the page -----------------------------------------------------------------------
  /** The picture of a thing. The new market paints it as a background, older pages have an <img>. */
  function holderOf(link) {
    const picture = link.querySelector('img, [style*="/economy/image/"]');
    const holder = picture?.localName === "img" ? picture.parentElement : picture;
    return holder && holder.clientWidth >= 40 && holder.clientHeight >= 40 ? holder : null;     // too small to write on
  }

  function hold(holder, entry) {
    const old = holders.get(holder);
    if (old && old.key === entry.key && old.asset === entry.asset) return;
    old?.sign?.remove();          // a list reuses its frames
    holders.set(holder, { ...entry, sign: null });
  }

  function collect() {
    for (const [holder, { sign }] of holders) if (!holder.isConnected) { sign?.remove(); holders.delete(holder); }
    const signs = settings()?.marketSigns && settings().community;
    for (const link of signs ? document.querySelectorAll('a[href*="/market/listings/"]') : []) {
      const thing = thingOf(link.href);
      const holder = thing && holderOf(link);
      if (holder) hold(holder, { key: `${thing.app}/${thing.name}`, asset: "" });
    }
    // also without signs: only things of the own inventory tell that this is the own one
    for (const node of signs || here?.kind === "inventory" ? document.querySelectorAll(".item[id]") : []) {
      const asset = ASSET.exec(node.id)?.[1];
      if (asset && node.clientWidth >= 40) hold(node, { key: "", asset });
    }
  }

  const old = (entry) => !entry || Date.now() - entry.at > FIVE_MINUTES;

  /** Asks about what has turned up, and again every five minutes. The program answers from what it has already. */
  async function askSigns() {
    if (Date.now() < quiet) return;
    const names = new Set();
    const ids = new Set();
    for (const { key, asset } of holders.values()) {
      if (key && old(things.get(key))) names.add(key);
      if (asset && old(assets.get(asset))) ids.add(asset);
    }
    const nameList = [...names];
    const idList = [...ids];
    while (nameList.length || idList.length) {
      const part = nameList.splice(0, 40);
      const more = idList.splice(0, 300);
      const answer = await send({ type: "market", things: part.map((key) => { const cut = key.indexOf("/"); return [Number(key.slice(0, cut)), key.slice(cut + 1)]; }), assets: more });
      if (!answer?.ok) { quiet = Date.now() + 10_000; return; }
      if (!answer.market) return;
      const at = Date.now();
      currency = answer.market.currency;
      part.forEach((key, i) => things.set(key, { value: answer.market.things[i], at }));
      for (const id of more) assets.set(id, { value: answer.market.assets[id] ?? null, at });
    }
  }

  function signText({ key, asset }) {
    const wish = settings();
    const value = (key ? things.get(key) : assets.get(asset))?.value;
    if (!wish.marketSigns || !wish.community || !value) return "";
    const amount = wish.marketAmount === "net" ? value.net : value.price;
    const own = key && value.owned > 0 ? `×${number(value.owned)}` : "";
    if (amount === null || amount < wish.marketFrom) return own;
    return [own, `${value.about ? "≈ " : ""}${money(amount)}`].filter(Boolean).join(" · ");
  }

  async function drawSigns() {
    let batch = 0;
    for (const [holder, entry] of holders) {
      const text = signText(entry);
      if (!text) { entry.sign?.remove(); entry.sign = null; continue; }
      if (!entry.sign?.isConnected) {
        entry.sign = make("span", "", "sia-sign");
        entry.sign.dir = "ltr";
        if (getComputedStyle(holder).position === "static") holder.classList.add("sia-holds-sign");
        holder.append(entry.sign);
      }
      if (entry.sign.textContent !== text) entry.sign.textContent = text;
      if (++batch % 40 === 0) await new Promise(requestAnimationFrame);
    }
  }

  // -- the row in the box ------------------------------------------------------------------------
  function turn() {
    const page = pageOf();
    const address = location.pathname + location.search + JSON.stringify(page);
    if (address === where) return;
    where = address;
    here = page;
    row = null;
    rowAt = 0;
    pressed = false;
  }

  async function askRow(work = "") {
    if (!here) return;
    const keep = here.kind === "thing" ? HALF_AN_HOUR : 10_000;
    if (!work && rowAt && Date.now() - rowAt < keep) return;
    const asked = where;
    rowAt = Date.now();
    const answer = await send(here.kind === "thing" ? { type: "thing", app: here.app, name: here.name }
      : here.kind === "cards" ? { type: "cards", appid: here.appid, foil: here.foil, work } : { type: "market", things: [], assets: [], inventory: true });
    if (!answer || asked !== where) return;
    if (!answer.ok) { rowAt = Date.now() - keep + 10_000; row = null; } else row = answer.thing ?? answer.cards ?? answer.market?.inventory ?? null;
    if (answer.market) currency = answer.market.currency;
    clearTimeout(soon);
    if (row?.job) soon = setTimeout(() => { rowAt = 0; askRow(); }, 2500);     // the program is reading: follow it
    redraw();
  }

  /** Is there anything to say? */
  function wanted() {
    if (!here || !row) return false;
    if (here.kind === "thing") return row.price !== null || row.owned > 0;
    if (here.kind === "cards") return row.login && !(row.known && row.level >= row.top);
    return [...assets.values()].some(({ value }) => value);        // somebody else's inventory: ours is none of its business
  }

  function thingRow(line) {
    if (row.price !== null) line(t("m_price"), `${row.about ? "≈ " : ""}${money(row.price, row.currency)}`, row.asked ? day(row.asked) : "");
    if (row.net !== null) line(t("m_net"), money(row.net, row.currency), "", "low");
    if (row.owned) line(t("m_owned"), number(row.owned), row.net !== null && row.owned > 1 ? money(row.net * row.owned, row.currency) : "");
    if (row.month !== null) line(t("m_month"), percent(row.month));
    if (row.year !== null) line(t("m_year"), percent(row.year));
    if (row.low !== null) line(t("m_range"), `${money(row.low, row.currency)} – ${money(row.high, row.currency)}`);
    if (row.sold) line(t("m_sold"), number(row.sold));
  }

  function inventoryRow(line) {
    line(t("m_pieces"), number(row.pieces));
    line(t("m_worth"), money(row.value), row.asked ? day(row.asked) : "", "low");
    if (row.unpriced) line(t("m_unpriced"), number(row.unpriced));
  }

  function button(text, work) {
    const node = make("button", text);
    node.type = "button";
    node.addEventListener("click", (event) => { if (event.isTrusted) work(); });
    return node;
  }

  function cardsRow(line, out) {
    const read = () => { pressed = true; askRow("read"); };
    if (row.job) { out.append(make("span", row.wait ? t("c_wait", number(row.wait)) : t("c_reading"))); return; }
    if (row.error && pressed) out.append(make("span", t(row.error === "login" ? "c_login" : row.error === "limit" ? "c_limit" : "e_failed")));
    if (!row.known && row.looked) { out.append(make("span", t("c_none"))); return; }
    if (!row.read) { out.append(button(t("c_read"), read)); return; }
    const sum = ({ cards, cost }) => (cards ? `${number(cards)}${cost === null ? "" : ` · ${money(cost, row.currency)}`}` : t("c_all"));
    line(t("c_next", number(row.level + 1)), sum(row.next), row.asked ? day(row.asked) : "", row.next.cards ? "" : "low");
    if (row.top > row.level + 1) line(t("c_full", number(row.top)), sum(row.full));
    if (row.next.nowhere) line(t("c_nowhere"), number(row.next.nowhere));
    if (row.cards.length) {
      const list = make("details");
      list.open = opened;
      list.addEventListener("toggle", () => { opened = list.open; });
      list.append(make("summary", t("c_list")));
      for (const card of row.cards) {
        const item = make("div");
        const name = make(card.market ? "a" : "span", card.name);
        if (card.market) {
          name.href = `https://steamcommunity.com/market/listings/753/${encodeURIComponent(card.market)}`;
          name.target = "_blank";
          name.rel = "noopener";
        }
        item.append(name, make("b", card.price === null ? "–" : ltr(money(card.price, row.currency))));
        list.append(item);
      }
      out.append(list);
    }
    for (const address of row.pages.filter((a) => a.startsWith("https://steamcommunity.com/market/multibuy?"))) {
      const link = make("a", t("c_open"), "button");
      link.href = address;
      link.target = "_blank";
      link.rel = "noopener";
      // what is bought there changes the numbers: they are read again before the next time
      link.addEventListener("click", () => setTimeout(() => askRow("opened"), 300));
      out.append(link);
    }
    if (!row.current) out.append(button(t("c_read"), read));
  }

  function draw() {
    const out = make("div", undefined, "price below");
    const line = (label, value, more, className) => {
      const part = make("span", `${label}: `);
      part.append(make("b", ltr(value), className), more ? ` (${more})` : "");
      out.append(part);
    };
    ({ thing: thingRow, inventory: inventoryRow, cards: cardsRow })[here.kind](line, out);
    return out;
  }

  return {
    /** Looks at the page again. True when it is about something the program can put a value on. */
    turn: () => { turn(); return Boolean(here); },
    look: async () => {
      if (!community || busy) return;
      busy = true;
      try {
        collect();
        const signs = async () => { await askSigns(); await drawSigns(); if (here?.kind === "inventory") redraw(); };
        await Promise.all([askRow(), signs()]);
      } finally {
        busy = false;
      }
    },
    wanted, draw,
    state: () => [here, row, pressed],
    stop: () => { clearTimeout(soon); for (const { sign } of holders.values()) sign?.remove(); },
  };
};
