// Connecting a PC: search the home network or type the address, compare the fingerprint, enter the code.
import { ButtonItem, DialogButton, Field, Focusable, ModalRoot, PanelSection, PanelSectionRow, showModal, TextField } from "@decky/ui";
import { useState } from "react";
import { backend, Failure, Found } from "./backend";
import { t } from "./i18n";
import { errorText, refresh, takeState } from "./store";

const DEFAULT_PORT = 8765;

type PairProps = { pc: Found; known: boolean; code: string; onPaired?: () => void; closeModal?: () => void };

function PairDialog({ pc, known, code: given, onPaired, closeModal }: PairProps) {
  const [code, setCode] = useState(given);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<Failure | null>(null);
  const ready = code.replace(/[^a-z0-9]/gi, "").length === 8 && !busy;

  const connect = async () => {
    if (!ready) return;
    setBusy(true);
    setError(null);
    const failure = takeState(await backend.pair(pc.host, pc.port, pc.tls, pc.fp, code));
    setBusy(false);
    if (failure) return setError(failure);
    void refresh();
    closeModal?.();
    onPaired?.();
  };

  return (
    <ModalRoot closeModal={closeModal} onCancel={closeModal}>
      <div style={{ fontSize: "1.4em", fontWeight: 700 }}>{t("pair_title", { name: pc.name })}</div>
      <div style={{ opacity: 0.7, marginBottom: "0.8em" }}>
        {pc.host}:{pc.port} · {pc.version}
      </div>
      {!pc.tls && <div style={{ color: "#ffc82c", marginBottom: "0.8em" }}>⚠ {t("pair_plain")}</div>}
      {pc.tls && !known && (
        <div style={{ marginBottom: "0.8em" }}>
          <div>{t("pair_compare")}</div>
          <div style={{ fontFamily: "monospace", fontSize: "1.25em", letterSpacing: "0.05em", margin: "0.4em 0" }}>{pc.fp_pretty}</div>
        </div>
      )}
      <TextField label={t("pair_code")} description={t("pair_code_hint")} value={code} onChange={(e) => setCode(e.target.value.toUpperCase())} />
      {error && <div style={{ color: "#ff6b50", marginTop: "0.6em" }}>{errorText(error)}</div>}
      <Focusable style={{ display: "flex", gap: "0.6em", marginTop: "1em" }} flow-children="horizontal">
        <DialogButton disabled={!ready} onClick={() => void connect()}>
          {busy ? t("connecting") : t("connect")}
        </DialogButton>
        <DialogButton onClick={closeModal}>{t("cancel")}</DialogButton>
      </Focusable>
    </ModalRoot>
  );
}

export function AddPc({ first, onDone }: { first: boolean; onDone?: () => void }) {
  const [found, setFound] = useState<Found[] | null>(null);
  const [address, setAddress] = useState("");
  const [busy, setBusy] = useState<"" | "search" | "look">("");
  const [error, setError] = useState<Failure | null>(null);

  const open = (pc: Found, known = false, code = "") => showModal(<PairDialog pc={pc} known={known} code={code} onPaired={onDone} />);
  const search = async () => {
    setBusy("search");
    setError(null);
    const answer = await backend.search(DEFAULT_PORT);
    setBusy("");
    if (answer.ok) setFound(answer.found);
    else setError(answer);
  };
  const look = async () => {
    setBusy("look");
    setError(null);
    const answer = await backend.look(address);
    setBusy("");
    if (answer.ok) open(answer.pc, answer.known, answer.code);
    else setError(answer);
  };

  return (
    <PanelSection title={t("add_pc")}>
      {first && (
        <PanelSectionRow>
          <div style={{ fontSize: "0.85em", lineHeight: 1.4 }}>{t("welcome")}</div>
        </PanelSectionRow>
      )}
      <PanelSectionRow>
        <ButtonItem layout="below" disabled={!!busy} onClick={() => void search()}>
          {busy === "search" ? t("searching") : t("search")}
        </ButtonItem>
      </PanelSectionRow>
      {found?.map((pc) => (
        <PanelSectionRow key={`${pc.host}:${pc.port}`}>
          <ButtonItem layout="below" description={`${pc.host}${pc.tls ? " 🔒" : ""}`} onClick={() => open(pc)}>
            {pc.name}
          </ButtonItem>
        </PanelSectionRow>
      ))}
      {found?.length === 0 && (
        <PanelSectionRow>
          <Field description={t("nothing_found")} focusable />
        </PanelSectionRow>
      )}
      <PanelSectionRow>
        <TextField label={t("address")} description={t("address_hint")} value={address} onChange={(e) => setAddress(e.target.value)} />
      </PanelSectionRow>
      <PanelSectionRow>
        <ButtonItem layout="below" disabled={!!busy || !address.trim()} onClick={() => void look()}>
          {busy === "look" ? t("connecting") : t("next")}
        </ButtonItem>
      </PanelSectionRow>
      {error && (
        <PanelSectionRow>
          <div style={{ color: "#ff6b50", fontSize: "0.85em" }}>{errorText(error)}</div>
        </PanelSectionRow>
      )}
      {onDone && (
        <PanelSectionRow>
          <ButtonItem layout="below" onClick={onDone}>
            {t("cancel")}
          </ButtonItem>
        </PanelSectionRow>
      )}
    </PanelSection>
  );
}
