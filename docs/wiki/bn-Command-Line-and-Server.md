# কমান্ড লাইন ও সার্ভার মোড ⌨️

কমান্ড লিখে সব শুরু করুন, থামান ও নজর রাখুন, বা প্রোগ্রামটি উইন্ডো ছাড়াই চলতে দিন, যেমন বাড়ির সার্ভারে। সেখানে Steam চালু ও লগইন করা থাকতে হবে। এটি শুধু এই কম্পিউটার ও আপনার ব্যবহারকারী অ্যাকাউন্টই ব্যবহার করতে পারে।

উইন্ডোটিকে গাড়ির ড্যাশবোর্ড ভাবুন। কমান্ড লাইন হলো রিমোট চাবি, আর সার্ভার মোড হলো একই ইঞ্জিন, ড্যাশবোর্ড ছাড়া।

> শুধু Python প্রোগ্রাম (1.5.5 থেকে), Windows, macOS ও Linux। উইন্ডোর মতো একই সেটিংস আর একই অগ্রগতি ব্যবহার করে।

## কমান্ডটি কোথায়?

*সেটিংস → কমান্ড লাইন ও সার্ভার মোড* আপনার কম্পিউটারের জন্য ঠিক লাইনটি দেখায়। সাধারণভাবে:

| | কমান্ড |
|---|---|
| Windows (প্রোগ্রামের ফোল্ডারে) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (সোর্স কোড থেকে) | `python -m steam_idle.cli status` |

## কমান্ড

| কমান্ড | কী করে |
|---|---|
| `steam-idle status` | কী চলছে, কতদূর আর কখন শেষ হবে তা দেখায় |
| `steam-idle start playtime` | খেলার সময় শুরু করে |
| `steam-idle start achievements --yes` | অ্যাচিভমেন্ট আনলক শুরু করে, শুধু `--yes` দিলে |
| `steam-idle stop` | একটি ফাংশন বা সবকিছু থামায় |
| `steam-idle game 220` | একটি গেম চালু করে, বা চললে থামায় |
| `steam-idle slots 10` | একসঙ্গে 10টি গেম আইডল করে |
| `steam-idle list` | গেমের তালিকা দেখায়; এছাড়াও `running`, `open`, `done`, `checked` |
| `steam-idle log` | লগের সর্বশেষ লাইনগুলো দেখায় |
| `steam-idle remote on` | ফোন রিমোট চালু করে, ঠিকানা, কোড ও QR কোড দেখায় |
| `steam-idle relay show` | বাইরে থেকে ফোন রিমোট: এছাড়াও `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | QR কোড, যা দিয়ে যেকোনো জায়গা থেকে ফোন জোড়া লাগে (`--no-qr`: শুধু লিংক) |
| `steam-idle notify-test` | Discord, Telegram, Home Assistant বা আপনার নিজের ঠিকানায় পরীক্ষামূলক বার্তা (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | জোড়া লাগানো ফোনের তালিকা; একটি ফোনের জন্য `role`, `rename` ও `remove`-ও আছে |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | সেটিংসের তালিকা দেখায়, বা একটি বদলায় |
| `steam-idle check` | Steam, লগইন ও ডেটা ফোল্ডার যাচাই করে |
| `steam-idle quit` | সার্ভার মোড শেষ করে আর তার গেমগুলো ঠিকঠাক বন্ধ করে |

`--json` স্ক্রিপ্টের জন্য উত্তর ছাপায়, `--help` প্রতিটি কমান্ড ব্যাখ্যা করে।

## স্ক্রিপ্টের জন্য এক্সিট কোড

| কোড | অর্থ |
|---|---|
| 0 | হয়ে গেছে |
| 1 | ফিরিয়ে দেওয়া হয়েছে, বা একটি ত্রুটি হয়েছে |
| 2 | ভুল কমান্ড |
| 3 | উইন্ডো বা সার্ভার মোড কোনোটিই চলছে না |
| 4 | Steam নেই বা কেউ লগইন করা নেই |
| 5 | প্রোগ্রামটি আগে থেকেই চলছে |

## সার্ভার মোড: কোনো উইন্ডোই নেই

এই কম্পিউটারে Steam খোলা ও সাইন ইন করা থাকতে হবে। তারপর:

```bash
steam-idle serve playtime
```

বাকি সব আসে সেটিংস থেকে; `steam-idle serve --help` একটি রানের জন্য অপশনগুলো দেখায়। Steam বন্ধ হলে বা সাইন আউট করলে সার্ভার বিরতি নেয় আর পরে নিজে থেকেই চালিয়ে যায়। *Ctrl+C* বা `steam-idle quit` এটিকে ঠিকঠাক শেষ করে।

`steam-idle serve playtime --playlist "Name"` নাম দিয়ে একটি প্লেলিস্ট চালু করে। `paid` শুধু কেনা গেম নেয়, `library` পুরো লাইব্রেরি। (2.0.8) `free` শুধু ফ্রি গেম নেয়, `free-first` ও `paid-first` এক ধরনের পর আরেক ধরন। `touch` প্রতিটি গেম কয়েক মিনিট করে চালায়। (3.0.3)

Linux-এ নিজে থেকে চালু হওয়া: এটি সংরক্ষণ করুন এই নামে `~/.config/systemd/user/steam-idle.service`, তারপর চালান `systemctl --user enable --now steam-idle`.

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

1. [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) ডাউনলোড করুন আর `docker compose up -d` দিয়ে চালু করুন।
2. `docker compose logs` ব্রাউজার উইন্ডোর পাসওয়ার্ড দেখায়।
3. `http://localhost:6080/vnc.html` খুলুন, Steam ইনস্টলে সম্মতি দিন আর নিজে সাইন ইন করুন, “Remember me”-তে টিক দিয়ে। প্রোগ্রাম কখনও আপনার হয়ে এই ধাপগুলো করে না, আর আপনার পাসওয়ার্ড কখনও দেখে না।
4. এখন থেকে এটি নিজে থেকেই চলে। দেখতে চাইলে `docker compose exec steam-idle steam-idle status`।
5. আপডেট: `docker compose pull && docker compose up -d`। Steam, সাইন ইন ও অগ্রগতি ভলিউমে থেকে যায়।

## যা কাজ করে না

- **আসল অ্যাকাউন্ট দিয়ে পরীক্ষা করা হয়নি:** চালু হওয়া, Steam উইন্ডো, সাইন ইন পেজ আর ঠিকঠাক থামা কনটেইনারে পরীক্ষিত। সেখানে সাইন ইন করা ও আইডল করা পরীক্ষিত নয়, কারণ ডেভেলপারদের পরীক্ষার কম্পিউটারে কোনো Steam অ্যাকাউন্ট নেই।
- Steam ছাড়া কিছুই চলে না: সার্ভারেও Steam নিজে চালু ও সাইন ইন করা থাকতে হবে। কখনও কখনও Steam নতুন করে সাইন ইন চায়, তখন ধাপ 3 আবার করতে হয়।
- Free Packages ও ট্রেডিং কার্ডের জন্য উইন্ডো লাগে, কারণ এগুলো ব্রাউজারের সাইন ইন ব্যবহার করে।
- ইমেজটির জন্য x86-64 প্রসেসর লাগে। Raspberry Pi এটি চালাতে পারে না।
- Steam নিজের স্যান্ডবক্স বানায়, তাই কনটেইনারের `seccomp=unconfined` লাগে (Ubuntu 24.04-এ `apparmor=unconfined`-ও)। এতে কনটেইনারের দেয়াল একটু পাতলা হয়।

## নিরাপত্তা

- শুধু এই কম্পিউটার আর আপনার ব্যবহারকারী অ্যাকাউন্টই কমান্ড লাইন ব্যবহার করতে পারে।
- অ্যাচিভমেন্ট আনলক করতে প্রতিবার `--yes` লাগে, আর সেটিংসে পুরোপুরি নিষিদ্ধও করা যায়।
- পোর্ট 6080 কখনও ইন্টারনেটে খুলবেন না: যে ঢুকবে সে আপনার Steam অ্যাকাউন্টের সামনে বসে থাকবে। অন্য কম্পিউটার থেকে `ssh -L 6080:localhost:6080 user@server` ব্যবহার করুন।
- কী ও পাসওয়ার্ড কখনও দেখানো হয় না। `steam-idle config set KEY --stdin` দিয়ে লিখুন, তাহলে তা কমান্ডের ইতিহাসে থেকে যাবে না।
