import { byId, send, t, translate } from "../lib/page.js";

const fields = [...document.querySelectorAll("[name]")];
let fade = 0;

function show(settings) {
  for (const field of fields) {
    if (field.type === "checkbox") field.checked = settings[field.name];
    else field.value = settings[field.name];
  }
}

for (const field of fields) {
  field.addEventListener("change", async () => {
    const value = field.type === "checkbox" ? field.checked : field.type === "number" ? field.valueAsNumber : field.value;
    const answer = await send({ type: "save", settings: { [field.name]: value } });
    if (answer.settings) show(answer.settings);
    byId("saved").textContent = t(answer.ok ? "saved" : "e_failed");
    clearTimeout(fade);
    fade = setTimeout(() => { byId("saved").textContent = ""; }, 2500);
  });
}

translate();
show((await send({ type: "settings" })).settings);
