// The page in the Quick Access menu: what the PC is doing right now.
import { useQuickAccessVisible } from "@decky/api";
import { ButtonItem, ConfirmModal, DropdownItem, PanelSection, PanelSectionRow, ProgressBar, showModal } from "@decky/ui";
import { ReactNode, useEffect, useState } from "react";
import { backend, Game, Mode, Prefs, Status } from "./backend";
import { number, t } from "./i18n";
import { COLORS, Look, lookOf } from "./icon";
import { pausedText, toast } from "./messages";
import { AddPc } from "./pairing";
import { CalmSlider, Settings } from "./settings";
import { errorText, refresh, takeState, useShared } from "./store";

const small = { fontSize: "0.8em", opacity: 0.75, lineHeight: 1.35 };
const percent = (part: number) => Math.max(0, Math.min(100, part * 100));

function Dot({ look }: { look: Look }) {
  return <span style={{ flex: "none", width: "0.6em", height: "0.6em", borderRadius: "50%", background: COLORS[look], marginInlineEnd: "0.5em" }} />;
}

function Bar({ value }: { value: number }) {
  return (
    <div style={{ margin: "0.4em 0" }}>
      <ProgressBar nProgress={value} focusable={false} />
    </div>
  );
}

function modeLine(mode: Mode): { look: Look; text: string } {
  if (!mode.running) return { look: "off", text: t("off") };
  if (mode.paused) return { look: "waiting", text: pausedText(mode.paused) };
  if (mode.standby) return { look: "waiting", text: t("standby") };
  return { look: "running", text: t("running", { active: number(mode.active ?? 0), slots: number(mode.slots ?? 0) }) };
}

function Head({ look, text }: { look: Look; text: string }) {
  return (
    <div style={{ display: "flex", alignItems: "center" }}>
      <Dot look={look} />
      <span>{text}</span>
    </div>
  );
}

function sorted(games: Game[], by: Prefs["games_sort"]): Game[] {
  const list = [...games];
  if (by === "name") return list.sort((a, b) => a.name.localeCompare(b.name));
  return list.sort((a, b) => (by === "hours" ? (b.hours ?? 0) - (a.hours ?? 0) : (b.progress ?? 0) - (a.progress ?? 0)));
}

function GameRow({ game }: { game: Game }) {
  const achievements = game.mode === "achievements";
  const right = achievements
    ? `${number(game.ach_unlocked ?? 0)} / ${number(Math.max(0, game.ach_total ?? 0))}`
    : `${number(game.hours ?? 0, 1)}${game.target_hours ? ` / ${number(game.target_hours, 1)}` : ""} h`;
  const part = achievements ? ((game.ach_total ?? 0) > 0 ? (game.ach_unlocked ?? 0) / (game.ach_total ?? 1) : 0) : (game.progress ?? 0);
  return (
    <div style={{ padding: "0.35em 0" }}>
      <div style={{ display: "flex", justifyContent: "space-between", gap: "0.6em", fontSize: "0.85em" }}>
        <span style={{ overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>{game.name}</span>
        <span style={{ opacity: 0.75, whiteSpace: "nowrap" }}>{right}</span>
      </div>
      <Bar value={percent(part)} />
    </div>
  );
}

function Overview({ id, status, prefs }: { id: string; status: Status; prefs: Prefs }) {
  const [busy, setBusy] = useState("");
  const { playtime = {}, achievements = {}, free = {}, active = [] } = status;

  const act = async (name: string, extra?: object) => {
    setBusy(name);
    const answer = await backend.action(id, name, extra);
    if (!answer.ok) toast("Steam Idle Automation", errorText(answer));
    await refresh();
    setBusy("");
  };
  const ask = (title: string, text: string, ok: string, work: () => void) =>
    showModal(<ConfirmModal strTitle={title} strDescription={text} strOKButtonText={ok} strCancelButtonText={t("cancel")} onOK={work} />);

  const button = (kind: "playtime" | "achievements" | "free", on: boolean, title: string) => {
    if (!prefs.show_controls || (kind === "free" && !free.available && !on)) return null;
    const name = `${kind}_${on ? "stop" : "start"}`;
    const press = () => {
      if (on && prefs.confirm_stop) ask(t("stop_title", { name: title }), t("stop_text"), t("stop"), () => void act(name));
      else if (name === "achievements_start") ask(t("ach_title"), t("ach_text"), t("start"), () => void act(name, { confirm: true }));
      else void act(name);
    };
    return (
      <PanelSectionRow>
        <ButtonItem layout="below" disabled={!!busy} onClick={press}>
          {t(on ? "stop" : "start")}
        </ButtonItem>
      </PanelSectionRow>
    );
  };
  const eta = (mode: Mode): ReactNode =>
    prefs.show_eta && mode.running && mode.eta && mode.eta !== "–" ? <div style={small}>{t("time_left", { eta: mode.eta })}</div> : null;
  const games = sorted(active, prefs.games_sort);

  return (
    <>
      {status.library?.loading && (
        <PanelSection>
          <PanelSectionRow>
            <div style={small}>{t("loading_library")}</div>
          </PanelSectionRow>
        </PanelSection>
      )}
      {prefs.show_playtime && (
        <PanelSection title={t("playtime")}>
          <PanelSectionRow>
            <div>
              <Head {...modeLine(playtime)} />
              <Bar value={percent(playtime.progress ?? 0)} />
              <div style={small}>{t("games_done", { done: number(playtime.done ?? 0), total: number(playtime.total ?? 0) })}</div>
              {eta(playtime)}
            </div>
          </PanelSectionRow>
          {button("playtime", !!playtime.running, t("playtime"))}
          {prefs.show_controls && (
            <PanelSectionRow>
              <CalmSlider
                label={t("slots")}
                value={playtime.slots ?? 1}
                min={1}
                max={32}
                step={1}
                showValue
                onDone={(value) => act("set_playtime_slots", { value })}
              />
            </PanelSectionRow>
          )}
        </PanelSection>
      )}
      {prefs.show_achievements && (
        <PanelSection title={t("achievements")}>
          <PanelSectionRow>
            <div>
              <Head {...modeLine(achievements)} />
              <Bar value={percent(achievements.total ? (achievements.unlocked ?? 0) / achievements.total : 0)} />
              <div style={small}>{t("ach_done", { done: number(achievements.unlocked ?? 0), total: number(achievements.total ?? 0) })}</div>
              {eta(achievements)}
            </div>
          </PanelSectionRow>
          {button("achievements", !!achievements.running, t("achievements"))}
        </PanelSection>
      )}
      {prefs.show_free && (
        <PanelSection title={t("free")}>
          <PanelSectionRow>
            <div>
              <Head look={free.running ? "running" : "off"} text={free.running ? t("on") : t("off")} />
              <div style={{ ...small, marginTop: "0.4em" }}>
                {t("free_line", { waiting: number(free.waiting ?? 0), claimed: number(free.claimed ?? 0) })}
              </div>
            </div>
          </PanelSectionRow>
          {button("free", !!free.running, t("free"))}
        </PanelSection>
      )}
      {prefs.show_games && games.length > 0 && (
        <PanelSection title={t("games_now")}>
          {games.slice(0, prefs.games_max).map((game) => (
            <PanelSectionRow key={`${game.mode}${game.appid}`}>
              <GameRow game={game} />
            </PanelSectionRow>
          ))}
          {games.length > prefs.games_max && (
            <PanelSectionRow>
              <div style={small}>{t("more_games", { count: number(games.length - prefs.games_max) })}</div>
            </PanelSectionRow>
          )}
        </PanelSection>
      )}
    </>
  );
}

export function Panel() {
  const { state, status, error } = useShared();
  const visible = useQuickAccessVisible();
  const [settings, setSettings] = useState(false);
  const id = state?.current ?? "";
  const seconds = state?.prefs.refresh_seconds ?? 3;

  useEffect(() => {
    if (!state) void backend.state().then(takeState);
  }, [!state]);

  // Asks the PC only while the panel is open; the next question waits for the answer.
  useEffect(() => {
    if (!visible || !id || settings) return;
    let timer: ReturnType<typeof setTimeout>;
    let stopped = false;
    const loop = async () => {
      await refresh().catch(() => undefined);
      if (!stopped) timer = setTimeout(() => void loop(), seconds * 1000);
    };
    void loop();
    return () => {
      stopped = true;
      clearTimeout(timer);
    };
  }, [visible, id, seconds, settings]);

  if (!state) return <PanelSection spinner />;
  if (!state.pcs.length) return <AddPc first />;
  if (settings) return <Settings state={state} onBack={() => setSettings(false)} />;
  const pc = state.pcs.find((item) => item.id === id);
  return (
    <>
      <PanelSection>
        {state.pcs.length > 1 ? (
          <PanelSectionRow>
            <DropdownItem
              rgOptions={state.pcs.map((item) => ({ data: item.id, label: item.name }))}
              selectedOption={id}
              onChange={(option) => void backend.select(option.data).then(takeState)}
            />
          </PanelSectionRow>
        ) : (
          <PanelSectionRow>
            <Head look={error ? "offline" : lookOf(status, false)} text={pc?.name ?? ""} />
          </PanelSectionRow>
        )}
        {error && (
          <PanelSectionRow>
            <div style={{ color: "#ff6b50", fontSize: "0.85em", lineHeight: 1.4 }}>{errorText(error)}</div>
          </PanelSectionRow>
        )}
        {!status && !error && (
          <PanelSectionRow>
            <div style={small}>{t("connecting")}</div>
          </PanelSectionRow>
        )}
      </PanelSection>
      {status && <Overview key={id} id={id} status={status} prefs={state.prefs} />}
      <PanelSection>
        <PanelSectionRow>
          <ButtonItem layout="below" onClick={() => setSettings(true)}>
            {t("settings")}
          </ButtonItem>
        </PanelSectionRow>
      </PanelSection>
    </>
  );
}
