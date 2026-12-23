// The plugin's icon in the Quick Access menu, with a live dot or the number of running games.
import { CSSProperties } from "react";
import { useShared } from "./store";
import { Status } from "./backend";

export type Look = "running" | "waiting" | "off" | "offline";
export const COLORS: Record<Look, string> = {
  running: "#59bf40", waiting: "#ffc82c", off: "#8b929a", offline: "#d94126",
};

export function lookOf(status: Status | null, failed: boolean): Look {
  if (failed) return "offline";
  const modes = [status?.playtime, status?.achievements].filter((mode) => mode?.running);
  if (modes.some((mode) => !mode?.paused && !mode?.standby) || status?.free?.running) return "running";
  return modes.length ? "waiting" : "off";
}

export function Logo({ size }: { size: number | string }) {
  return (
    <svg viewBox="0 0 24 24" width={size} height={size} fill="none" stroke="currentColor" strokeWidth={2.2} strokeLinecap="round">
      <path d="M20.5 12a8.5 8.5 0 1 1-3.2-6.6" />
      <path d="M12 7.2V12l3.4 2" />
    </svg>
  );
}

const badge: CSSProperties = {
  position: "absolute", right: "-0.35em", bottom: "-0.35em", minWidth: "0.5em", height: "0.5em", borderRadius: "1em",
  boxShadow: "0 0 0 0.1em #0e141b", color: "#0e141b", fontWeight: 700, lineHeight: 1, textAlign: "center",
};

export function LiveIcon() {
  const { state, status, error } = useShared();
  const kind = state?.current ? (state.prefs.icon_badge ?? "off") : "off";
  const look = lookOf(status, !!error);
  const count = (status?.playtime?.active ?? 0) + (status?.achievements?.active ?? 0);
  const asCount = kind === "count" && count > 0;
  return (
    <span style={{ position: "relative", display: "inline-flex" }}>
      <Logo size="1em" />
      {kind !== "off" && (status || error) && (
        <span
          style={{ ...badge, background: COLORS[look], ...(asCount ? { fontSize: "0.5em", height: "1em", padding: "0.12em 0.25em" } : {}) }}
        >
          {asCount ? count : ""}
        </span>
      )}
    </span>
  );
}
