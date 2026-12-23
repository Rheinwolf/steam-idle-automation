// What the panel, the icon and the messages share.
import { useEffect, useState } from "react";
import { Answer, backend, Failure, State, Status } from "./backend";
import { Key, setLanguage, t } from "./i18n";

type Shared = { state: State | null; status: Status | null; error: Failure | null };
let shared: Shared = { state: null, status: null, error: null };
const listeners = new Set<() => void>();

function change(part: Partial<Shared>): void {
  shared = { ...shared, ...part };
  listeners.forEach((listener) => listener());
}

export function useShared(): Shared {
  const [value, setValue] = useState(shared);
  useEffect(() => {
    const listener = () => setValue(shared);
    listeners.add(listener);
    listener();
    return () => void listeners.delete(listener);
  }, []);
  return value;
}

export const current = () => shared;

/** Takes over the state from a backend answer; returns the failure, if it is one. */
export function takeState(answer: Answer<State>): Failure | null {
  if (!answer.ok) return answer;
  const other = shared.state?.current !== answer.current;
  setLanguage(answer.prefs.language);
  change({ state: answer, ...(other ? { status: null, error: null } : {}) });
  return null;
}

export function takeStatus(id: string, status: Status | null, error = ""): void {
  if (id !== shared.state?.current) return;
  change(status ? { status, error: null } : { status: null, error: { ok: false, error: error || "offline" } });
}

export async function refresh(): Promise<void> {
  const id = shared.state?.current;
  if (!id) return;
  const answer = await backend.status(id);
  if (id !== shared.state?.current) return; // another PC was chosen meanwhile
  if (answer.ok) change({ status: answer.status, error: null });
  else change({ status: null, error: answer });
}

const ERRORS: Record<string, Key> = {
  offline: "err_offline", wrong_code: "err_wrong_code", locked: "err_locked", cert_changed: "err_cert",
  not_sia: "err_not_sia", api_new: "err_api_new", busy: "err_busy", bad_address: "err_address", not_saved: "err_not_saved",
};

export function errorText(failure: Failure): string {
  if (failure.error === "refused" && failure.detail) return failure.detail; // the PC's own words, already translated
  return t(ERRORS[failure.error] ?? "err_internal");
}
