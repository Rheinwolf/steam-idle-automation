# कमांड लाइन और सर्वर मोड ⌨️

टेक्स्ट कमांड से सब कुछ शुरू करें, रोकें और देखें, या प्रोग्राम को बिना विंडो चलाएँ, जैसे घर के सर्वर पर। वहाँ Steam चालू और लॉग इन होना चाहिए। इसे केवल यह कंप्यूटर और आपका यूज़र खाता इस्तेमाल कर सकता है।

विंडो को कार का डैशबोर्ड समझिए। कमांड लाइन रिमोट चाबी है, और सर्वर मोड वही इंजन है, बस डैशबोर्ड के बिना।

> केवल Python प्रोग्राम (1.5.5 से), Windows, macOS और Linux। सेटिंग्स और प्रगति वही हैं जो विंडो में हैं।

## कमांड कहाँ है?

*सेटिंग्स → कमांड लाइन और सर्वर मोड* आपके कंप्यूटर के लिए सटीक लाइन दिखाता है। आम तौर पर:

| | कमांड |
|---|---|
| Windows (प्रोग्राम फ़ोल्डर में) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (सोर्स कोड से) | `python -m steam_idle.cli status` |

## कमांड

| कमांड | क्या करता है |
|---|---|
| `steam-idle status` | दिखाता है कि क्या चल रहा है, कितना हुआ और कब पूरा होगा |
| `steam-idle start playtime` | खेल का समय शुरू करता है |
| `steam-idle start achievements --yes` | उपलब्धियाँ खोलना शुरू करता है, केवल `--yes` के साथ |
| `steam-idle stop` | एक फ़ंक्शन या सब कुछ रोकता है |
| `steam-idle game 220` | एक गेम शुरू करता है, चल रहा हो तो रोकता है |
| `steam-idle slots 10` | एक साथ 10 गेम |
| `steam-idle list` | गेम की सूची; `running`, `open`, `done`, `checked` भी |
| `steam-idle log` | लॉग की नई लाइनें दिखाता है |
| `steam-idle remote on` | फ़ोन रिमोट चालू करता है; पता, कोड और QR कोड दिखाता है |
| `steam-idle relay show` | घर से बाहर फ़ोन रिमोट: `setup`, `test`, `on`, `off`, `remove` भी |
| `steam-idle relay pair` (2.7.2) | QR कोड जो कहीं से भी फ़ोन जोड़ता है (`--no-qr`: केवल लिंक) |
| `steam-idle notify-test` | Discord, Telegram, Home Assistant या आपके अपने पते पर टेस्ट संदेश (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | जुड़े फ़ोन दिखाता है; एक फ़ोन के लिए `role`, `rename` और `remove` भी |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | सेटिंग्स की सूची दिखाता है या एक बदलता है |
| `steam-idle check` | Steam, लॉगिन और डेटा फ़ोल्डर जाँचता है |
| `steam-idle quit` | सर्वर मोड ख़त्म करता है और उसके गेम ठीक से बंद करता है |

`--json` स्क्रिप्ट के लिए जवाब देता है, `--help` हर कमांड समझाता है।

## स्क्रिप्ट के लिए एग्ज़िट कोड

| कोड | अर्थ |
|---|---|
| 0 | हो गया |
| 1 | मना किया गया या कोई त्रुटि हुई |
| 2 | ग़लत कमांड |
| 3 | न विंडो चल रही है, न सर्वर मोड |
| 4 | Steam नहीं है या कोई लॉग इन नहीं है |
| 5 | प्रोग्राम पहले से चल रहा है |

## सर्वर मोड: कोई विंडो नहीं

इस कंप्यूटर पर Steam खुला और लॉग इन होना चाहिए। फिर:

```bash
steam-idle serve playtime
```

बाक़ी सब सेटिंग्स से आता है; `steam-idle serve --help` एक बार के लिए विकल्प दिखाता है। Steam बंद हो या लॉग आउट हो, तो सर्वर रुक जाता है और बाद में अपने आप जारी रखता है। *Ctrl+C* या `steam-idle quit` उसे ठीक से बंद करता है।

`steam-idle serve playtime --playlist "Name"` नाम से प्लेलिस्ट शुरू करता है। `paid` केवल पेड गेम लेता है, `library` पूरी लाइब्रेरी। (2.0.8) `free` केवल मुफ़्त गेम लेता है, `free-first` और `paid-first` एक के बाद एक प्रकार। `touch` हर गेम कुछ मिनट चलाता है। (3.0.3)

Linux पर अपने आप शुरू करना: इसे `~/.config/systemd/user/steam-idle.service` के रूप में सेव करें, फिर `systemctl --user enable --now steam-idle` चलाएँ।

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) डाउनलोड करें और `docker compose up -d` से शुरू करें।
2. `docker compose logs` ब्राउज़र विंडो का पासवर्ड दिखाता है।
3. `http://localhost:6080/vnc.html` खोलें, Steam के इंस्टॉलेशन को मंज़ूरी दें और “मुझे याद रखें” के साथ ख़ुद लॉग इन करें। प्रोग्राम ये क़दम कभी आपकी जगह नहीं करता और आपका पासवर्ड कभी नहीं देखता।
4. इसके बाद यह अपने आप चलता है। देखने के लिए: `docker compose exec steam-idle steam-idle status`।
5. अपडेट: `docker compose pull && docker compose up -d`। Steam, लॉगिन और प्रगति वॉल्यूम में बने रहते हैं।

## क्या नहीं चलता

- **असली अकाउंट से जाँचा नहीं गया:** शुरू होना, Steam विंडो, लॉगिन पेज और ठीक से बंद होना कंटेनर में जाँचा गया है। वहाँ लॉग इन करना और समय जोड़ना नहीं, क्योंकि डेवलपर की टेस्ट मशीन पर कोई Steam अकाउंट नहीं है।
- Steam के बिना कुछ नहीं चलता: सर्वर पर भी Steam चालू और लॉग इन होना चाहिए। कभी-कभी Steam दोबारा लॉगिन माँगता है; तब क़दम 3 फिर से करें।
- Free Packages और ट्रेडिंग कार्ड को विंडो चाहिए, क्योंकि वे ब्राउज़र के लॉगिन का उपयोग करते हैं।
- इमेज को x86-64 प्रोसेसर चाहिए। Raspberry Pi पर यह नहीं चलती।
- Steam अपना सैंडबॉक्स बनाता है, इसलिए कंटेनर को `seccomp=unconfined` चाहिए (Ubuntu 24.04 पर `apparmor=unconfined` भी)। इससे कंटेनर की दीवारें थोड़ी पतली हो जाती हैं।

## सुरक्षा

- कमांड लाइन का उपयोग केवल यह कंप्यूटर और आपका यूज़र खाता कर सकता है।
- उपलब्धियाँ खोलने के लिए हर बार `--yes` चाहिए, और इसे सेटिंग्स में पूरी तरह रोका जा सकता है।
- पोर्ट 6080 को इंटरनेट पर कभी न खोलें: जो अंदर आया, वह आपके Steam अकाउंट के सामने बैठा है। दूसरे कंप्यूटर से `ssh -L 6080:localhost:6080 user@server` का उपयोग करें।
- कुंजियाँ और पासवर्ड कभी नहीं दिखाए जाते। उन्हें `steam-idle config set KEY --stdin` से डालें, तब वे कमांड इतिहास में नहीं रहते।
