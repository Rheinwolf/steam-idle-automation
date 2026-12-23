// All options. The basic ones first, the rest behind "Advanced".
import { ButtonItem, ConfirmModal, DropdownItem, Field, PanelSection, PanelSectionRow, showModal, SliderField, SliderFieldProps, ToggleField } from "@decky/ui";
import { useRef, useState } from "react";
import { backend, Prefs, State } from "./backend";
import { Key, LANGUAGE_NAMES, number, t } from "./i18n";
import { AddPc } from "./pairing";
import { errorText, takeState } from "./store";
import { toast } from "./messages";

type Names<T> = { [K in keyof Prefs]: Prefs[K] extends T ? K : never }[keyof Prefs];

async function save(changes: Partial<Prefs>): Promise<void> {
  const failure = takeState(await backend.setPrefs(changes));
  if (failure) toast(t("settings"), errorText(failure));
}

/** Moves at once, but only the last position is saved. */
export function CalmSlider({ value, onDone, ...rest }: SliderFieldProps & { onDone: (value: number) => Promise<unknown> }) {
  const [moved, setMoved] = useState<number | null>(null);
  const timer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const move = (now: number) => {
    setMoved(now);
    clearTimeout(timer.current);
    timer.current = setTimeout(() => void onDone(now).finally(() => setMoved(null)), 600);
  };
  return <SliderField {...rest} value={moved ?? value} onChange={move} />;
}

export function Settings({ state, onBack }: { state: State; onBack: () => void }) {
  const { prefs, defaults, pcs } = state;
  const [advanced, setAdvanced] = useState(false);
  const [adding, setAdding] = useState(false);

  const toggle = (name: Names<boolean>, label: Key, hint?: Key) => (
    <PanelSectionRow key={name}>
      <ToggleField label={t(label)} description={hint && t(hint)} checked={prefs[name]} onChange={(on) => void save({ [name]: on })} />
    </PanelSectionRow>
  );
  const slider = (name: Names<number>, label: Key, min: number, max: number, step = 1) => (
    <PanelSectionRow key={name}>
      <CalmSlider
        label={t(label)}
        description={t("recommended", { value: number(defaults[name]) })}
        value={prefs[name]}
        min={min}
        max={max}
        step={step}
        showValue
        onDone={(value) => save({ [name]: value })}
      />
    </PanelSectionRow>
  );
  const choice = (name: "language" | "games_sort" | "icon_badge", label: Key, options: { data: string; label: string }[]) => (
    <PanelSectionRow key={name}>
      <DropdownItem label={t(label)} rgOptions={options} selectedOption={prefs[name]} onChange={(o) => void save({ [name]: o.data })} />
    </PanelSectionRow>
  );
  const remove = (id: string, name: string) =>
    showModal(
      <ConfirmModal
        strTitle={t("remove_title", { name })}
        strDescription={t("remove_text")}
        strOKButtonText={t("remove")}
        strCancelButtonText={t("cancel")}
        onOK={() => void backend.remove(id).then(takeState)}
      />,
    );

  if (adding) return <AddPc first={false} onDone={() => setAdding(false)} />;
  return (
    <>
      <PanelSection>
        <PanelSectionRow>
          <ButtonItem layout="below" onClick={onBack}>
            ← {t("back")}
          </ButtonItem>
        </PanelSectionRow>
      </PanelSection>
      <PanelSection title={t("pcs")}>
        {pcs.map((pc) => (
          <PanelSectionRow key={pc.id}>
            <ButtonItem
              layout="below"
              label={pc.name}
              description={`${pc.host}:${pc.port} · ${t(pc.tls ? "encrypted" : "not_encrypted")}`}
              onClick={() => remove(pc.id, pc.name)}
            >
              {t("remove")}
            </ButtonItem>
          </PanelSectionRow>
        ))}
        <PanelSectionRow>
          <ButtonItem layout="below" onClick={() => setAdding(true)}>
            {t("add_pc")}
          </ButtonItem>
        </PanelSectionRow>
      </PanelSection>
      <PanelSection title={t("display")}>
        {choice("language", "language", [
          { data: "auto", label: t("language_auto") },
          ...Object.entries(LANGUAGE_NAMES).map(([data, label]) => ({ data, label })),
        ])}
        {toggle("show_playtime", "playtime")}
        {toggle("show_achievements", "achievements")}
        {toggle("show_free", "free")}
        {toggle("show_games", "games_now")}
        {toggle("show_controls", "show_controls")}
        {advanced && [
          toggle("show_eta", "show_eta"),
          slider("games_max", "games_max", 1, 32),
          choice("games_sort", "games_sort", [
            { data: "progress", label: t("sort_progress") },
            { data: "name", label: t("sort_name") },
            { data: "hours", label: t("sort_hours") },
          ]),
          choice("icon_badge", "icon_badge", [
            { data: "off", label: t("badge_off") },
            { data: "dot", label: t("badge_dot") },
            { data: "count", label: t("badge_count") },
          ]),
          toggle("confirm_stop", "confirm_stop"),
          slider("refresh_seconds", "refresh_seconds", 1, 60),
        ]}
      </PanelSection>
      <PanelSection title={t("notifications")}>
        {toggle("background", "background", "background_hint")}
        {prefs.background && [
          toggle("notify_finished", "notify_finished"),
          toggle("notify_game_finished", "notify_game_finished"),
          toggle("notify_free_claimed", "notify_free_claimed"),
          toggle("notify_stopped", "notify_stopped"),
          toggle("notify_paused", "notify_paused"),
          toggle("notify_offline", "notify_offline"),
          ...(advanced
            ? [
                toggle("notify_started", "notify_started"),
                toggle("notify_standby", "notify_standby"),
                toggle("notify_notice", "notify_notice"),
                toggle("notify_in_game", "notify_in_game"),
                toggle("notify_sound", "notify_sound"),
                slider("notify_seconds", "notify_seconds", 2, 30),
                slider("notify_group_from", "notify_group_from", 2, 20),
                slider("offline_minutes", "offline_minutes", 5, 240, 5),
                slider("background_seconds", "background_seconds", 10, 900, 10),
              ]
            : []),
        ]}
        <PanelSectionRow>
          <ButtonItem layout="below" onClick={() => toast("Steam Idle Automation", t("test_message"))}>
            {t("test")}
          </ButtonItem>
        </PanelSectionRow>
      </PanelSection>
      <PanelSection>
        <PanelSectionRow>
          <ToggleField label={t("advanced")} checked={advanced} onChange={setAdvanced} />
        </PanelSectionRow>
        {advanced && (
          <PanelSectionRow>
            <ButtonItem layout="below" onClick={() => void backend.resetPrefs().then(takeState)}>
              {t("reset")}
            </ButtonItem>
          </PanelSectionRow>
        )}
        <PanelSectionRow>
          <Field label="Steam Idle Automation" description={state.version && `v${state.version}`} focusable />
        </PanelSectionRow>
      </PanelSection>
    </>
  );
}
