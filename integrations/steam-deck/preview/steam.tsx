// A stand-in for Steam's Game Mode and Decky Loader, to try the plugin in a normal browser.
// It looks similar, but it is NOT Steam: only a real Deck shows Steam's own controls.
import * as React from "react";
import * as ReactDOM from "react-dom";
import { createRoot } from "react-dom/client";
import * as JSX from "react/jsx-runtime";

const e = React.createElement;
const w = window as any;
type P = any;

// -- Steam's controls -----------------------------------------------------------------
const Row = ({ label, description, children, onClick }: P) => (
  <div className="field" onClick={onClick}>
    <div className="line">{label && <span className="label">{label}</span>}{children}</div>
    {description && <div className="desc">{description}</div>}
  </div>
);
const modals = { list: [] as any[], update: () => {} };
const DFL = {
  staticClasses: { Title: "title" },
  Router: { MainRunningApp: undefined },
  PanelSection: ({ title, spinner, children }: P) => (
    <section>{title && <h3>{title}</h3>}{spinner ? <div className="spinner">…</div> : children}</section>
  ),
  PanelSectionRow: ({ children }: P) => <div className="row">{children}</div>,
  ButtonItem: ({ label, description, children, onClick, disabled }: P) => (
    <Row label={label} description={description}><button disabled={disabled} onClick={onClick}>{children}</button></Row>
  ),
  DialogButton: ({ children, ...rest }: P) => <button {...rest}>{children}</button>,
  Field: Row,
  Focusable: ({ children, style }: P) => <div style={style}>{children}</div>,
  ToggleField: ({ label, description, checked, onChange }: P) => (
    <Row label={label} description={description}>
      <span role="switch" aria-checked={checked} aria-label={label} className={checked ? "toggle on" : "toggle"} onClick={() => onChange(!checked)}><i /></span>
    </Row>
  ),
  SliderField: ({ label, description, value, min, max, step, onChange }: P) => (
    <Row label={label} description={description}>
      <span className="value">{value}</span>
      <input type="range" aria-label={label} {...{ value, min, max, step }} onChange={(x: any) => onChange(Number(x.target.value))} />
    </Row>
  ),
  DropdownItem: ({ label, rgOptions, selectedOption, onChange }: P) => (
    <Row label={label}>
      <select aria-label={label} value={selectedOption} onChange={(x) => onChange(rgOptions.find((o: any) => String(o.data) === x.target.value))}>
        {rgOptions.map((o: any) => <option key={o.data} value={o.data}>{o.label}</option>)}
      </select>
    </Row>
  ),
  TextField: ({ label, description, value, onChange }: P) => (
    <Row label={label} description={description}><input type="text" aria-label={label} value={value} onChange={onChange} /></Row>
  ),
  ProgressBar: ({ nProgress }: P) => <div className="bar"><i style={{ width: `${nProgress}%` }} /></div>,
  ModalRoot: ({ children }: P) => <div className="modal">{children}</div>,
  ConfirmModal: ({ strTitle, strDescription, strOKButtonText, strCancelButtonText, onOK, closeModal }: P) => (
    <div className="modal">
      <div style={{ fontSize: "1.4em", fontWeight: 700 }}>{strTitle}</div>
      <p>{strDescription}</p>
      <div className="buttons">
        <button onClick={() => { onOK?.(); closeModal(); }}>{strOKButtonText}</button>
        <button onClick={closeModal}>{strCancelButtonText}</button>
      </div>
    </div>
  ),
  showModal: (element: any) => {
    const close = () => { modals.list = modals.list.filter((m) => m !== entry); modals.update(); };
    const entry = React.cloneElement(element, { closeModal: close, key: Math.random() });
    modals.list = [...modals.list, entry];
    modals.update();
  },
};

// -- Decky Loader: calls go to preview.py, which runs the real main.py ------------------
const listeners: Record<string, Set<(...args: any[]) => void>> = {};
const toasts = { list: [] as any[], update: () => {} };
async function call(name: string, ...args: any[]) {
  const answer = await fetch("/call", { method: "POST", body: JSON.stringify([name, ...args]) });
  const { result, events } = await answer.json();
  for (const [event, ...rest] of events) listeners[event]?.forEach((f) => f(...rest));
  return result;
}
const api = {
  _version: 3,
  call,
  callable: (name: string) => (...args: any[]) => call(name, ...args),
  addEventListener: (event: string, f: any) => ((listeners[event] ??= new Set()).add(f), f),
  removeEventListener: (event: string, f: any) => listeners[event]?.delete(f),
  toaster: {
    toast: (one: any) => {
      toasts.list = [...toasts.list, one];
      toasts.update();
      setTimeout(() => { toasts.list = toasts.list.filter((x) => x !== one); toasts.update(); }, one.duration);
    },
  },
  useQuickAccessVisible: () => true,
};
Object.assign(w, {
  SP_REACT: React, SP_REACTDOM: ReactDOM, SP_JSX: JSX, DFL,
  __DECKY_SECRET_INTERNALS_DO_NOT_USE_OR_YOU_WILL_BE_FIRED_deckyLoaderAPIInit: { connect: () => api },
  SteamClient: { Settings: { GetCurrentLanguage: async () => new URLSearchParams(location.search).get("lang") ?? "english" } },
});

function Screen({ plugin }: { plugin: any }) {
  const [, again] = React.useReducer((n) => n + 1, 0);
  modals.update = toasts.update = again;
  return (
    <>
      <div className="game" />
      <div className="quick">
        <div className="tabs"><span className="tab">{plugin.icon}</span></div>
        <div className="page">{plugin.titleView}<div className="content">{plugin.content}</div></div>
      </div>
      <div className="toasts">
        {toasts.list.map((one, i) => <div className="toast" key={i}>{one.logo}<div><b>{one.title}</b><div>{one.body}</div></div></div>)}
      </div>
      {modals.list.length > 0 && <div className="shade">{modals.list}</div>}
    </>
  );
}

w.poll = () => call("poll");
// not bundled: the file as it goes to the Deck
void (new Function("return import('/dist/index.js')")() as Promise<any>).then((module) => {
  createRoot(document.getElementById("root")!).render(e(Screen, { plugin: module.default() }));
});
