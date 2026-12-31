// Runs on Steam's pages. Knows neither key nor port: it asks background.js, which asks the program on this PC.
// It reads only which game a page or a picture is about.
(() => {
  const api = globalThis.browser ?? chrome;
  let dialect = null;             // its texts, sent along with the settings: no browser speaks one
  const t = (key, ...more) => dialect?.texts[key]?.replace("$1", () => more[0] ?? "") ?? api.i18n.getMessage(key, more);
  const language = () => dialect?.of ?? api.i18n.getUILanguage();       // for numbers and dates
  const ERRORS = { offline: "offline", key: "e_key", locked: "e_locked", control_off: "e_control", excluded: "e_excluded", unknown_game: "e_unknown" };
  const errorText = (error) => t(ERRORS[error] ?? "e_failed");      // lib/core.js has the same; a script in a page cannot import it
  const number = (value, digits = 1) => new Intl.NumberFormat(language(), { maximumFractionDigits: digits }).format(value);

  const store = location.hostname === "store.steampowered.com";
  const page = store ? /^\/app\/(\d+)/ : /^\/(?:app|games)\/(\d+)|^\/(?:id|profiles)\/[^/]+\/gamecards\/(\d+)/;
  const found = page.exec(location.pathname);
  const appid = Number(found?.[1] ?? found?.[2]) || 0;
  const PLACES = store ? ["#game_area_purchase", "#game_area_description"]
    : [".apphub_HeaderBottom", ".badge_detail_tasks", ".apphub_background .apphub_HeaderTop"];

  let settings = null;
  let known = new Map();          // AppID -> what the program said, null = it does not know the game
  let timer = 0;
  let sleeping = false;
  let price = null;               // what the game of this store page costs and cost at best
  let priceAt = 0;                // when that was asked, 0 = not yet

  const market = globalThis.siaMarket({ t, make, send, number, day: (seconds) => day(seconds), settings: () => settings,
    redraw: () => drawBox(last), language });

  /** Null = the extension was reloaded or removed: this copy of the script is an orphan and stays quiet. */
  async function send(message) {
    try {
      return await api.runtime.sendMessage(message) ?? { ok: false, error: "failed" };
    } catch {
      stop();
      return null;
    }
  }

  // -- the box -----------------------------------------------------------------------------------
  const CSS = `
    :host { all: initial; display: block; margin: 0 0 14px; }
    :host([data-place="right"]), :host([data-place="left"]) { position: fixed; bottom: 16px; z-index: 900; width: 320px; max-width: calc(100vw - 32px); margin: 0; }
    :host([data-place="right"]) { right: 16px; } :host([data-place="left"]) { left: 16px; }
    :host([hidden]) { display: none; }
    * { box-sizing: border-box; }
    section { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 18px; padding: 10px 14px; border-radius: 6px;
      background: #16202d; color: #c7d5e0; font: 13px/1.45 "Segoe UI", system-ui, sans-serif; border-inline-start: 4px solid #5c7e10; }
    :host([data-place="right"]) section, :host([data-place="left"]) section { box-shadow: 0 6px 24px #000a; }
    section[data-state="queued"] { border-color: #66c0f4; } section[data-state="excluded"], section[data-state=""] { border-color: #56636f; }
    img { width: 20px; height: 20px; }
    b { color: #fff; font-weight: 600; } span { white-space: nowrap; } p { margin: 0; flex: 1 1 100%; color: #e8b04b; } p:empty { display: none; }
    .bar { flex: 1 1 120px; height: 6px; min-width: 80px; border-radius: 3px; background: #0b1118; overflow: hidden; }
    .bar i { display: block; height: 100%; background: #a4d007; border-radius: 3px; }
    .price { display: flex; flex-wrap: wrap; gap: 4px 18px; } .price.below { flex: 1 1 100%; } .price span { white-space: normal; } .price .low { color: #a4d007; }
    section[data-price="low"] { border-color: #a4d007; }
    details { flex: 1 1 100%; } summary { cursor: pointer; } details div { display: flex; justify-content: space-between; gap: 12px; max-width: 420px; padding: 1px 0; }
    a { color: #66c0f4; } a.button { padding: 6px 16px; border-radius: 3px; background: #3d5a75; color: #fff; font-weight: 600; text-decoration: none; }
    a.button:hover { background: #4e7192; } a:focus-visible, summary:focus-visible { outline: 2px solid #66c0f4; outline-offset: 2px; }
    button { margin-inline-start: auto; padding: 6px 16px; border: 0; border-radius: 3px; background: #5c7e10; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
    button:hover { background: #75a013; } button.stop { background: #3d5a75; } button.stop:hover { background: #4e7192; }
    button:disabled { opacity: .55; cursor: default; } button:focus-visible { outline: 2px solid #66c0f4; outline-offset: 2px; }`;
  let box = null;

  function make(tag, text, className) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  function buildBox() {
    const host = make("sia-box");
    const root = host.attachShadow({ mode: "closed" });     // the page cannot reach the button
    root.append(make("style", CSS), make("section"));
    host.dir = dialect ? "ltr" : t("dir");
    return { host, section: root.lastChild, note: "", sure: 0, busy: false, drawn: "" };
  }

  function putBox() {
    const target = settings.place === "page" ? PLACES.map((s) => document.querySelector(s)).find(Boolean) : null;
    const place = target ? "page" : settings.place === "left" ? "left" : "right";
    if (box.host.dataset.place !== place) box.host.dataset.place = place;
    if (target ? box.host.nextSibling !== target : box.host.parentNode !== document.body) {
      if (target) target.before(box.host);
      else document.body.append(box.host);
    }
  }

  const progress = (game) => Math.min(100, Math.max(0, 100 * (game.progress || 0)));
  const STATES = { running: "running", queued: "waiting", done: "done", excluded: "excluded" };
  const FREE = { waiting: "free_wait", claiming: "free_wait", claimed: "free_done" };

  const money = (value) => new Intl.NumberFormat(language(), { style: "currency", currency: price.currency }).format(value);
  /** \u2068 instead of \u2066: an Arabic date brings its own direction marks, forcing it left to right would jumble it. */
  const day = (seconds) => `\u2068${new Intl.DateTimeFormat(language(), { dateStyle: "medium" }).format(1000 * seconds)}\u2069`;
  /** Only against the lowest price Steam ever asked. What this program has merely seen so far proves nothing. */
  const isLow = () => price.lowest_kind === "ever" && price.current <= price.lowest * (1 + settings.priceNear / 100) + 0.001;

  function priceRow() {
    const row = make("div", undefined, "price");
    const line = (label, value, more, className) => {
      const part = make("span", `${label}: `);
      part.append(make("b", `\u2066${value}\u2069`, className), more ? ` (${more})` : "");
      row.append(part);
      return part;
    };
    line(t("price"), money(price.current), price.cut > 0 ? `\u2066−${number(price.cut, 0)} %\u2069` : "", isLow() ? "low" : "");
    if (price.lowest_kind === "ever") {
      line(t("low_ever"), money(price.lowest), price.lowest_at ? day(price.lowest_at) : "").title = "IsThereAnyDeal";
      const above = price.current - price.lowest;
      row.append(above < 0.005 ? make("b", t("low_now"), "low") : make("span", t("above", `\u2066${money(above)}\u2069`)));
    } else if (price.lowest_kind === "seen") {
      line(t("low_seen", day(price.since)), money(price.lowest));
    }
    return row;
  }

  /** Once per page, and again when it has been open for long. */
  async function askPrice() {
    if (!store || !appid || !settings?.store || !settings.price) { price = null; priceAt = 0; return; }
    if (known.get(appid)?.owned && !settings.priceOwned) return;
    if (priceAt && Date.now() - priceAt < 30 * 60_000) return;
    priceAt = Date.now();
    const answer = await send({ type: "price", appid });
    if (!answer) return;
    price = answer.ok ? answer.price ?? null : null;
    if (["offline", "not_linked", "key", "locked"].includes(answer.error)) priceAt = 0;
    drawBox(last);
  }

  function drawBox(answer) {
    const wanted = store ? settings.store : settings.community;
    const game = known.get(appid);
    const free = settings.free && game && !game.owned ? FREE[game.free] : "";
    const about = Boolean(game && (game.owned || free) && !(settings.hideDone && game.state === "done"));
    const priced = Boolean(price && settings.price && (!game?.owned || settings.priceOwned));
    const worth = market.wanted();
    const quiet = !wanted || (answer.ok ? !about && !priced && !worth : !appid || answer.error === "not_linked");
    if (quiet) {
      if (box) box.host.hidden = true;
      return;
    }
    box ??= buildBox();
    box.host.hidden = false;
    putBox();
    if (Date.now() > box.sure) box.sure = 0;
    const look = JSON.stringify([game, box.note, Boolean(box.sure), box.busy, answer.ok, answer.error, answer.control, settings, price, market.state()]);
    if (look === box.drawn) return;         // nothing new: leave the button alone, somebody may be about to press it
    box.drawn = look;

    const parts = [];
    const logo = make("img");
    logo.src = "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="5" fill="#0e1b28"/><circle cx="12" cy="12" r="8" fill="none" stroke="#66c0f4" stroke-width="2.4"/><path d="M12 20a8 8 0 0 1-8-8" fill="none" stroke="#a4d007" stroke-width="2.4"/><path d="M10 8.2v7.6l6-3.8z" fill="#fff"/></svg>');
    logo.alt = "";
    logo.title = "Steam Idle Automation";
    parts.push(logo);
    let note = box.note;
    if (!answer.ok) note ||= errorText(answer.error);
    if (answer.ok && about && free) parts.push(make("b", t(free)));
    if (answer.ok && about && game.owned) {
      parts.push(make("b", t(STATES[game.state] ?? "waiting")));
      const line = (label, value) => {
        const row = make("span", `${label}: `);
        row.append(make("b", `\u2066${value}\u2069`));       // "12 / 100" also in Arabic
        parts.push(row);
      };
      line(t("hours"), number(game.hours) + (game.target_hours > 0 ? ` / ${number(game.target_hours)}` : ""));
      if (settings.achievements && game.ach_total > 0) line(t("ach"), `${number(Math.max(0, game.ach_unlocked))} / ${number(game.ach_total)}`);
      if (settings.progress && game.target_hours > 0) {
        const bar = make("div", undefined, "bar");
        const fill = make("i");
        fill.style.width = `${progress(game)}%`;
        bar.append(fill);
        bar.title = `${number(progress(game))} %`;
        parts.push(bar);
      }
      if (settings.button && answer.control && game.state !== "excluded") {
        const running = game.state === "running";
        const button = make("button", t(running ? (box.sure ? "sure" : "stop") : "start"), running ? "stop" : "");
        button.type = "button";
        button.disabled = box.busy;
        button.addEventListener("click", (event) => { if (event.isTrusted) press(running); });
        parts.push(button);
      }
    }
    if (answer.ok && priced) {
      parts.push(priceRow());
      if (about) parts.at(-1).classList.add("below");
    }
    if (answer.ok && worth) parts.push(market.draw());
    parts.push(make("p", note));
    parts.at(-1).setAttribute("role", "status");
    box.section.dataset.state = answer.ok ? game?.state ?? "" : "";
    box.section.dataset.price = answer.ok && priced && isLow() ? "low" : "";
    box.section.replaceChildren(...parts);
  }

  let last = { ok: true, control: false };

  async function press(running) {
    if (box.busy) return;
    if (running && settings.confirmStop && !box.sure) {
      box.sure = Date.now() + 5000;
      setTimeout(() => drawBox(last), 5100);
      drawBox(last);
      return;
    }
    box.sure = 0;
    box.busy = true;
    box.note = "";
    drawBox(last);
    const answer = await send({ type: "game", action: running ? "game_stop" : "game_start", appid });
    box.busy = false;
    if (!answer) return;
    if (!answer.ok) {
      box.note = errorText(answer.error);
    }
    await look();
  }

  // -- signs on pictures -------------------------------------------------------------------------
  const PICTURES = '[data-ds-appid], a[href*="store.steampowered.com/app/"], a[href*="steamcommunity.com/app/"]';
  const holders = new Map();      // element that carries a sign -> { id, sign }

  function pictureOf(node) {
    const id = Number(node.dataset.dsAppid ?? /\/app\/(\d+)/.exec(node.href ?? "")?.[1]);     // "1,2" = a bundle: NaN
    if (!id || (id === appid && !node.dataset.dsAppid)) return null;
    const image = node.querySelector("img");
    if (!image || image.clientWidth < 60 || image.clientHeight < 28) return null;           // too small to write on
    return { id, holder: image.parentElement };
  }

  function collect() {
    const ids = new Set(appid ? [appid] : []);
    for (const [holder] of holders) if (!holder.isConnected) holders.delete(holder);
    if (settings?.lists) {
      for (const node of document.querySelectorAll(PICTURES)) {
        const picture = pictureOf(node);
        if (!picture) continue;
        const old = holders.get(picture.holder);
        if (old && old.id !== picture.id) { old.sign?.remove(); holders.delete(picture.holder); }     // a carousel reuses its frames
        if (!holders.has(picture.holder)) holders.set(picture.holder, { id: picture.id, sign: null });
      }
      for (const { id } of holders.values()) ids.add(id);
    }
    return [...ids];
  }

  function signText(game) {
    if (!settings.lists || !game?.owned) return "";
    if (settings.signs === "running" && game.state !== "running") return "";
    if (settings.signs === "open" && !["running", "queued"].includes(game.state)) return "";
    return `${{ running: "▶ ", done: "✓ " }[game.state] ?? ""}${number(game.hours)}${game.target_hours > 0 && game.state !== "done" ? ` / ${number(game.target_hours)}` : ""} h`;
  }

  async function drawSigns() {
    let batch = 0;
    for (const [holder, entry] of holders) {
      const game = known.get(entry.id);
      const text = signText(game);
      if (!text) { entry.sign?.remove(); entry.sign = null; continue; }
      if (!entry.sign?.isConnected) {
        entry.sign = make("span", "", "sia-sign");
        entry.sign.dir = "ltr";
        if (getComputedStyle(holder).position === "static") holder.classList.add("sia-holds-sign");
        holder.append(entry.sign);
      }
      if (entry.sign.textContent !== text) entry.sign.textContent = text;
      if (entry.sign.dataset.state !== game.state) {
        entry.sign.dataset.state = game.state;
        entry.sign.title = t(STATES[game.state] ?? "waiting");
      }
      if (++batch % 40 === 0) await new Promise(requestAnimationFrame);
    }
  }

  // -- the rhythm --------------------------------------------------------------------------------
  let looking = false;
  let again = false;

  /** Asks about everything on the page. `fresh` = only about what has turned up since. */
  async function look(fresh = false) {
    if (looking) { again = true; return; }
    if (sleeping || document.hidden) return;
    looking = true;
    try {
      const ids = collect().filter((id) => !fresh || !known.has(id));
      if (fresh && !ids.length) {
        if (market.turn() || box) drawBox(last);
        if (last.ok) market.look();
        await drawSigns();
        return;
      }
      for (let i = 0; i < Math.max(1, ids.length); i += 300) {
        const part = ids.slice(i, i + 300);
        const answer = await send({ type: "games", appids: part });
        if (!answer) return;
        settings = answer.settings ?? settings;
        dialect = answer.settings ? answer.dialect : dialect;
        last = answer.ok ? answer : { ...last, ok: false, error: answer.error };
        if (!answer.ok) break;
        for (const id of part) known.set(id, answer.games[id] ?? null);
      }
      if (!last.ok) known = new Map();
      if (market.turn() || appid || box) drawBox(last);
      if (last.ok) { askPrice(); market.look(); }
      await drawSigns();
    } finally {
      looking = false;
      plan();
      if (again) { again = false; setTimeout(() => look(true), 50); }
    }
  }

  function plan() {
    clearTimeout(timer);
    if (!sleeping && settings) timer = setTimeout(() => look(), 1000 * settings.refresh);
  }

  let soon = 0;
  const observer = new MutationObserver((changes) => {
    if (soon || !settings || changes.every((c) => [...c.addedNodes].every((n) => n.className === "sia-sign" || n.localName === "sia-box"))) return;
    soon = setTimeout(() => {
      soon = 0;
      if (box && !box.host.hidden) putBox();
      if (settings.lists || settings.marketSigns || settings.market || settings.inventory || settings.cards) look(true);
    }, 700);
  });

  function stop() {
    sleeping = true;
    clearTimeout(timer);
    observer.disconnect();
    box?.host.remove();
    market.stop();
    for (const { sign } of holders.values()) sign?.remove();
  }

  (async () => {
    const first = await send({ type: "games", appids: appid ? [appid] : [] });
    if (!first) return;
    settings = first.settings;
    dialect = first.dialect;
    observer.observe(document.body, { childList: true, subtree: true });
    document.addEventListener("visibilitychange", () => { if (!document.hidden) look(); });
    await look();
  })();
})();
