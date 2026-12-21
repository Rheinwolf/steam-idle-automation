# AI असिस्टेंट (MCP) 🤖

सूचियों में क्लिक करने के बजाय किसी AI से पूछिए: *“मेरी लाइब्रेरी कितनी आगे है?”*, *“कौन-से 10 गेम लगभग पूरे हैं?”*, *“Free Packages क्यों रुका है?”*, *“प्राइस टारगेट कैसे काम करता है?”* – और अनुमति दें तो *“प्लेटाइम रोक दो”*।

प्रोग्राम **MCP** (Model Context Protocol) बोलता है – वह खुला मानक जिसे Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio और कई अन्य समझते हैं। हर AI के लिए एक ही इंटरफ़ेस – किसी को अपना अलग नहीं चाहिए।

MCP को एक यूनिवर्सल सॉकेट समझिए: प्रोग्राम सॉकेट है, हर AI ऐप वही प्लग लेकर आता है।

> दोनों प्रोग्रामों में: Python 3.5.3 से, Flutter 3.9.9 से।

## चालू करें (2 क्लिक)

1. *सेटिंग्स → AI असिस्टेंट (MCP) → AI असिस्टेंट की अनुमति दें।*
2. **Claude जोड़ें** → **एक्सटेंशन को Claude में खोलें** पर क्लिक करें और Claude में *Install* की पुष्टि करें। दूसरा AI ऐप: **अन्य AI ऐप…**, उसे चुनें और दिखाया गया टेक्स्ट कॉपी करें।
3. विंडो में तीन लैंप हैं; Claude के जुड़ते ही तीसरा हरा हो जाता है। Claude से पूछें: *"मेरी Steam लाइब्रेरी कहाँ तक पहुँची?"*

प्रोग्राम चालू रखें: AI उससे तभी बात करता है जब वह खुला हो। बंद होने पर AI को साफ़ जवाब मिलता है “कृपया प्रोग्राम शुरू करें”।

3.9.9 से Claude अपने छोटे एक्सटेंशन से जुड़ता है। यह प्रोग्राम को कभी शुरू या लॉक नहीं करता, इसलिए अपडेट नहीं रोक सकता। सबसे नई फ़ाइल हर रिलीज़ में है (*Claude extension*, `.mcpb`)।

**दूसरा तरीका: प्लगइन के रूप में (Claude Code, Code टैब):** Claude में: + → Plugins → Add marketplace, `Rheinwolf/steam-idle-automation` चिपकाएँ, फिर Install। या टर्मिनल में: `claude plugin install steam-idle --marketplace Rheinwolf/steam-idle-automation`

## कौन-सा ऐप, कौन-सा तरीका?

| AI ऐप | कैसे | कहाँ |
|---|---|---|
| Claude Desktop | *Claude जोड़ें* बटन | एक्सटेंशन, कुछ टाइप नहीं करना |
| Claude Code | टर्मिनल में एक पंक्ति (`claude mcp add …`) | *अन्य AI ऐप…* |
| Cursor · Windsurf · LM Studio · Gemini CLI | JSON को उनकी `mcp.json`/`settings.json` में चिपकाएँ | *अन्य AI ऐप…* |
| VS Code (Copilot) | `.vscode/mcp.json` | *अन्य AI ऐप…* |
| OpenAI Codex CLI | `~/.codex/config.toml` | *अन्य AI ऐप…* |
| ऐसे ऐप जो सिर्फ़ URL लेते हैं | `http://127.0.0.1:8766/mcp` + header `Authorization: Bearer <key>` | *अन्य AI ऐप…* |

क्लाउड की वेबसाइटें (chatgpt.com, gemini.google.com) आपके PC तक सीधे नहीं पहुँच सकतीं। ऊपर दिए डेस्कटॉप या कमांड-लाइन ऐप इस्तेमाल करें।

## AI क्या कर सकता है

**हमेशा (केवल पढ़ना):** तीनों मोड की स्थिति और बचा समय · बड़ी सूचियों (हज़ारों गेम) में नाम, स्थिति, प्रगति, घंटे या बचे अचीवमेंट से खोज · किसी सूची के आँकड़े · किसी गेम को हर जगह ढूँढना · लॉग (गुप्त जानकारी हटाई गई) · घटनाएँ (रन पूरा, लक्ष्य पूरा, पैकेज जुड़े) · 17 भाषाओं में यह मैनुअल।

**केवल *नियंत्रण की अनुमति* के साथ:** प्लेटाइम, अचीवमेंट और Free Packages शुरू/बंद · लाइब्रेरी फिर से लोड · एक साथ गेम · एक गेम शुरू/बंद। अचीवमेंट के लिए चैट में आपकी *हाँ* भी ज़रूरी है: AI को पहले पूछना होगा।

## सुरक्षा

- **डिफ़ॉल्ट रूप से बंद।** नियंत्रण एक दूसरा, अलग स्विच है (एक बार पूछता है)।
- **सिर्फ़ 127.0.0.1** पर सुनता है – आपके नेटवर्क या इंटरनेट से कोई नहीं पहुँच सकता।
- **अपनी अलग कुंजी** चाहिए (फ़ोन कोड नहीं)। 10 गलत कुंजियाँ एक मिनट के लिए लॉक करती हैं। *नई कुंजी* URL इस्तेमाल करने वाले ऐप को काट देती है; `--mcp` से जुड़े ऐप कुंजी खुद पढ़ लेते हैं।
- Steam Web API कुंजी, लॉगिन कुकीज़, फ़ोन कोड या उसका सीक्रेट कभी नहीं देता। लॉग पंक्तियाँ फ़िल्टर होती हैं।
- वेब पेज इसका दुरुपयोग नहीं कर सकते (बाहरी स्रोतों के अनुरोध ठुकरा दिए जाते हैं)।

## जिज्ञासुओं के लिए

| | |
|---|---|
| Endpoint | `POST http://127.0.0.1:8766/mcp` (Streamable HTTP, JSON) |
| stdio | `SteamIdleAutomation.exe --mcp` (`python -m steam_idle.mcp_stdio`) |
| Tools | `get_status`, `search_games`, `find_game`, `library_stats`, `get_log`, `get_events`, `get_help` · `start_mode`, `stop_mode`, `reload_library`, `set_playtime_slots`, `toggle_game` |
| Resources | `sia://status`, `sia://help/<lang>/<page>` |
| Prompts | `status_report`, `what_next` |
| Claude plugin | [`integrations/claude-plugin/`](https://github.com/Rheinwolf/steam-idle-automation/tree/main/integrations/claude-plugin) |

डेवलपर्स के लिए विवरण: [docs/MCP.md](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/MCP.md).
