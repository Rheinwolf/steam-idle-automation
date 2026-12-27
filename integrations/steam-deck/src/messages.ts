// Turns the messages of the background check into Steam's own toasts.
import { toaster } from "@decky/api";
import { Router } from "@decky/ui";
import { createElement } from "react";
import { Message } from "./backend";
import { Key, number, t } from "./i18n";
import { Logo } from "./icon";
import { current } from "./store";

const PLAIN: Record<string, Key> = {
  playtime_finished: "msg_playtime_finished", achievements_finished: "msg_achievements_finished",
  free_finished: "msg_free_finished", playtime_started: "msg_playtime_started",
  achievements_started: "msg_achievements_started", free_started: "msg_free_started",
  playtime_stopped: "msg_playtime_stopped", achievements_stopped: "msg_achievements_stopped",
  free_stopped: "msg_free_stopped", playtime_standby: "msg_standby", achievements_standby: "msg_standby",
  resumed: "msg_resumed", offline: "msg_offline", online: "msg_online",
};
const REASONS: Record<string, Key> = {
  own_play: "paused_own_play", other_device: "paused_other_device", schedule: "paused_schedule", steam: "paused_steam",
  cards: "paused_cards",
};

export const pausedText = (reason: string) => t(REASONS[reason] ?? "paused");

function text(message: Message): string {
  switch (message.kind) {
    case "game_finished":
      return t("msg_game_finished", { name: message.name ?? "" });
    case "games_finished":
      return t("msg_games_finished", { count: number(message.count ?? 0) });
    case "free_claimed":
      return t("msg_free_claimed", { count: number(message.count ?? 0) });
    case "paused":
      return pausedText(message.reason ?? "");
    case "notice":
      return [message.title, message.text].filter(Boolean).join(": ");
    default:
      return PLAIN[message.kind] ? t(PLAIN[message.kind]) : "";
  }
}

export function toast(title: string, body: string): void {
  const prefs = current().state?.prefs;
  toaster.toast({
    title,
    body,
    logo: createElement(Logo, { size: 32 }),
    duration: (prefs?.notify_seconds ?? 5) * 1000,
    playSound: prefs?.notify_sound ?? false,
  });
}

export function showMessages(pcName: string, messages: Message[]): void {
  if (!current().state?.prefs.notify_in_game && Router?.MainRunningApp) return;
  const severalPcs = (current().state?.pcs.length ?? 0) > 1;
  for (const message of messages) {
    const body = text(message);
    if (body) toast(severalPcs ? pcName : "Steam Idle Automation", body);
  }
}
