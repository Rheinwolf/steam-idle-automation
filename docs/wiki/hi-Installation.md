# इंस्टॉलेशन

## 1. सही फ़ाइल चुनें

[Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) खोलें और अपने सिस्टम की फ़ाइल डाउनलोड करें (`X.Y.Z` संस्करण है):

| सिस्टम | फ़ाइल | यह क्या है |
|---|---|---|
| Windows – दोनों प्रोग्राम | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | दोनों प्रोग्राम और दोनों आर्किटेक्चर (x64/ARM64) के लिए एक एनिमेटेड इंस्टॉलर, जो चाहिए उस पर टिक करें |
| Linux – दोनों प्रोग्राम | `…-Linux-x86_64-Setup.run` / `…-Linux-arm64-Setup.run` | दोनों प्रोग्राम के लिए एक Setup: `sh <फ़ाइल>`, Python, Flutter या दोनों चुनें; नया इंस्टॉल या अपडेट दिखाता है |
| macOS – दोनों प्रोग्राम | `…-macOS-Setup.dmg` | दोनों ऐप एक डिस्क इमेज में: जो चाहिए उसे *Applications* में खींचें |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | इंस्टॉलर / एक फ़ाइल, इंस्टॉल की ज़रूरत नहीं |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | इंस्टॉलर / एक फ़ाइल, इंस्टॉल की ज़रूरत नहीं |
| Windows ARM64 (जैसे Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | विंडो नेटिव ARM64; Steam वाला हिस्सा Windows के x64 इम्यूलेशन में चलता है |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | *Applications* में खींचें / अनज़िप करके चलाएँ |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | पैकेज / `install.sh` वाला आर्काइव / एक फ़ाइल |
| Linux arm64 | वही, `arm64` के साथ | |
| Android | `…-Android.apk` | फ़ोन ऐप, देखें [फ़ोन रिमोट](hi-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | Sideloadly से इंस्टॉल करें |
| सोर्स कोड | `steam-idle-automation-….zip` | `start.bat` / `./start.sh` से चलाएँ |

**Setup या Portable?** Setup = किसी भी प्रोग्राम की तरह इंस्टॉल होता है, स्टार्ट मेनू एंट्री और अनइंस्टॉलर के साथ। Portable = एक फ़ाइल जिसे कहीं भी (USB स्टिक पर भी) रख सकते हैं; मिटाइए और ख़त्म।

## 2. इंस्टॉल करें

- **Windows Setup:** डबल-क्लिक करें, Windows का सवाल (UAC) स्वीकार करें, *Finish* तक *Next* दबाएँ। बाद में नया Setup चलाने पर प्रोग्राम बस अपडेट हो जाता है: लाइसेंस और फ़ोल्डर पेज छोड़ देता है और सिर्फ़ *डेस्कटॉप शॉर्टकट रखें* दिखाता है (अभी शॉर्टकट डेस्कटॉप पर हो तो टिक – हटाने के लिए टिक हटाएँ)। प्रोग्राम चल रहा हो तो Setup पहले पूछता है और उसे बंद करता है (नरमी से, 6 सेकंड बाद ज़बरदस्ती)।
- **Windows सेटअप (एनिमेटेड):** `…-Windows-Setup.exe` हर प्रोग्राम के लिए दिखाता है कि नया इंस्टॉल होगा या अपडेट, चल रहे प्रोग्राम को पहले बंद करता है और लाइव फ़ाइल सूची के साथ कॉपी करता है। अगर एनिमेशन शुरू नहीं हो पाता (या `/VERYSILENT` के साथ), तो क्लासिक विज़र्ड चलता है। तालिका की बाकी सारी फ़ाइलें – अलग सेटअप, Portable, macOS, Linux – रिलीज़ पेज पर `…-All-Files.zip` में हैं।
- **अधिक साफ़ रिलीज़ पेज (3.9.4):** हर प्लेटफ़ॉर्म की एक पंक्ति है, जिसमें Setup और Portable के अलग खाने हैं। नया: हर प्लेटफ़ॉर्म के लिए दोनों प्रोग्रामों वाली एक `…-Portable.zip`। Mac और iPhone की फ़ाइलें रिलीज़ के बाद जोड़ी जाती हैं।
- **Linux Setup (.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-x86_64-Setup.run` (ARM64: `…-Linux-arm64-Setup.run`)। हर प्रोग्राम के लिए नया इंस्टॉल या अपडेट दिखाता है, पूछता है कि कौन-सा चाहिए (विंडो या टेक्स्ट मेनू), चल रहे प्रोग्राम को पहले बंद करता है और आपके होम फ़ोल्डर में इंस्टॉल करता है (`sudo` नहीं)। बिना सवाल: `--yes --all` (या `--python` / `--flutter`)।
- **Windows Portable:** `.exe` पर डबल-क्लिक करें। SmartScreen चेतावनी दे सकता है ("अज्ञात प्रकाशक") – *More info → Run anyway*।
- **macOS:** `.dmg` खोलें, ऐप को *Applications* में खींचें। पहली बार: राइट-क्लिक → **Open** (ऐप Apple से साइन नहीं है)। या टर्मिनल में: `xattr -cr /Applications/SteamIdleAutomation.app`।
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** अनपैक करें, फिर `./install.sh` (`sudo` की ज़रूरत नहीं)।
- **Linux AppImage:** फ़ाइल पर `chmod +x` (या *Properties → Allow executing*), फिर डबल-क्लिक।

## 3. इसके अलावा क्या चाहिए

- **Steam क्लाइंट**, चालू और लॉग-इन (आइडल और उपलब्धियों के लिए)।
- वैकल्पिक: सटीक क्लाउड प्लेटाइम के लिए **Steam Web API कुंजी** – देखें [शुरुआत](hi-Getting-Started)।
- प्रोग्राम **अपने आप** Steam की अपनी `steamclient64.dll` (`steamclient.so` / `steamclient.dylib`) इस्तेमाल करता है – कोई गेम इंस्टॉल होना ज़रूरी नहीं। किसी गेम की `steam_api64.dll` अब सिर्फ़ सेटिंग्स में एक डिबग विकल्प है।

## अपडेट

हर प्रोग्राम शुरू होते समय नई रिलीज़ देखता है (बंद किया जा सकता है: `check_updates`)। यह पहले दोनों प्रोग्रामों के साझा बदलाव दिखाता है, फिर अपने, और केवल अपनी फ़ाइलें डाउनलोड करता है।

**3.6.8 से – बिना इंस्टॉलर के कुछ सेकंड में अपडेट:** मिला हुआ अपडेट बैकग्राउंड में डाउनलोड होता है (`…-Update.zip`, सेटिंग `update_auto_download`)। फिर **⟳ Update now** दिखता है; एक क्लिक प्रोग्राम फ़ाइलें बदलता है और ऐप को कुछ सेकंड में फिर से शुरू करता है। चल रहे प्लेटाइम और अचीवमेंट गेम चलते रहते हैं और नया संस्करण उन्हें संभाल लेता है। पोर्टेबल कॉपी पहले अपडेट पर बगल के `Steam Idle Automation (Python)` / `(Flutter)` फ़ोल्डर में चली जाती है।

**3.9.3 से – सभी उपयोगकर्ताओं के लिए इंस्टॉल होने पर भी (Program Files):** Windows एक बार पूछता है कि क्या प्रोग्राम बदलाव कर सकता है; *हाँ* के बाद अपडेट उसी तरह चलता है, बिना Setup के और गेम चलते हुए। जिस कॉपी का डेटा प्रोग्राम के ठीक बगल में है और जो कॉपी सोर्स से चलती है, वे अब भी Setup या डाउनलोड पेज का उपयोग करती हैं।

## अनइंस्टॉल

Windows: *Settings → Apps → Steam Idle Automation (…) → Uninstall*। `Documents/Steam Idle Automation` में आपकी सेटिंग्स और प्रगति बनी रहती है; सब हटाना हो तो वह फ़ोल्डर ख़ुद मिटाएँ।
