import { addEventListener, definePlugin, removeEventListener } from "@decky/api";
import { staticClasses } from "@decky/ui";
import { backend, Message, Status } from "./backend";
import { readSteamLanguage } from "./i18n";
import { LiveIcon } from "./icon";
import { showMessages } from "./messages";
import { Panel } from "./panel";
import { takeState, takeStatus } from "./store";

export default definePlugin(() => {
  // Messages also come while the panel was never opened, so language and options are read right away.
  void readSteamLanguage()
    .then(() => backend.state())
    .then(takeState);
  const onStatus = addEventListener<[id: string, status: Status | null, error: string]>("sia_status", takeStatus);
  const onMessages = addEventListener<[name: string, messages: Message[]]>("sia_messages", showMessages);
  return {
    name: "Steam Idle Automation",
    titleView: <div className={staticClasses?.Title}>Steam Idle Automation</div>,
    content: <Panel />,
    icon: <LiveIcon />,
    onDismount() {
      removeEventListener("sia_status", onStatus);
      removeEventListener("sia_messages", onMessages);
    },
  };
});
