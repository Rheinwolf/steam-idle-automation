// The calls into main.py and the shapes of their answers.
import { callable } from "@decky/api";

export type Prefs = {
  language: string;
  refresh_seconds: number;
  show_playtime: boolean;
  show_achievements: boolean;
  show_free: boolean;
  show_games: boolean;
  show_controls: boolean;
  show_eta: boolean;
  games_max: number;
  games_sort: "progress" | "name" | "hours";
  confirm_stop: boolean;
  icon_badge: "off" | "dot" | "count";
  background: boolean;
  background_seconds: number;
  notify_in_game: boolean;
  notify_sound: boolean;
  notify_seconds: number;
  notify_group_from: number;
  offline_minutes: number;
  notify_finished: boolean;
  notify_game_finished: boolean;
  notify_free_claimed: boolean;
  notify_standby: boolean;
  notify_started: boolean;
  notify_stopped: boolean;
  notify_paused: boolean;
  notify_notice: boolean;
  notify_offline: boolean;
};

export type Pc = { id: string; name: string; host: string; port: number; tls: boolean; app: string };
export type State = { prefs: Prefs; defaults: Prefs; current: string; version: string; pcs: Pc[] };

export type Mode = {
  running?: boolean;
  standby?: boolean;
  paused?: string;
  slots?: number;
  active?: number;
  open?: number;
  open_games?: number;
  done?: number;
  total?: number;
  unlocked?: number;
  progress?: number;
  eta?: string;
  eta_sub?: string;
};
export type Free = { running?: boolean; available?: boolean; waiting?: number; claimed?: number; total?: number };
export type Game = {
  appid: number;
  name: string;
  mode: string;
  hours?: number;
  target_hours?: number;
  progress?: number;
  ach_unlocked?: number;
  ach_total?: number;
};
export type Status = {
  version?: string;
  library?: { total?: number; loading?: boolean };
  playtime?: Mode;
  achievements?: Mode;
  free?: Free;
  active?: Game[];
};
export type Found = {
  host: string;
  port: number;
  tls: boolean;
  fp: string;
  fp_pretty: string;
  name: string;
  app: string;
  version: string;
};
export type Message = {
  kind: string;
  name?: string;
  count?: number;
  reason?: string;
  title?: string;
  text?: string;
};
export type Failure = { ok: false; error: string; detail?: string };
export type Answer<T> = ({ ok: true } & T) | Failure;

export const backend = {
  state: callable<[], Answer<State>>("get_state"),
  setPrefs: callable<[changes: Partial<Prefs>], Answer<State>>("set_prefs"),
  resetPrefs: callable<[], Answer<State>>("reset_prefs"),
  search: callable<[port: number], Answer<{ found: Found[] }>>("search"),
  look: callable<[address: string], Answer<{ pc: Found; known: boolean; code: string }>>("look"),
  pair: callable<[host: string, port: number, tls: boolean, fp: string, code: string], Answer<State>>("pair"),
  remove: callable<[id: string], Answer<State>>("remove"),
  select: callable<[id: string], Answer<State>>("select"),
  status: callable<[id: string], Answer<{ status: Status }>>("status"),
  action: callable<[id: string, name: string, extra?: object], Answer<{ message: string }>>("action"),
};
