# Baris arahan & mod pelayan ⌨️

Mula, hentikan, dan pantau semuanya dengan menaip arahan, atau biarkan program berjalan tanpa tetingkap, contohnya di pelayan rumah. Steam perlu berjalan di sana dan sudah masuk. Hanya komputer ini dan akaun pengguna anda yang boleh menggunakannya.

Bayangkan tetingkap sebagai papan pemuka kereta. Baris arahan adalah kunci jarak jauhnya, dan mod pelayan adalah mesin yang sama tanpa papan pemuka.

> Hanya program Python (sejak 1.5.5), di Windows, macOS, dan Linux. Menggunakan tetapan dan kemajuan yang sama dengan tetingkapnya.

## Di mana arahannya?

*Tetapan → Baris arahan & mod pelayan* memaparkan baris yang tepat untuk komputer anda. Secara umum:

| | Arahan |
|---|---|
| Windows (dalam folder program) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (daripada kod sumber) | `python -m steam_idle.cli status` |

## Arahan

| Arahan | Yang berlaku |
|---|---|
| `steam-idle status` | memaparkan apa yang berjalan, sejauh mana, dan bila selesai |
| `steam-idle start playtime` | memulakan masa bermain |
| `steam-idle start achievements --yes` | mula membuka pencapaian, hanya dengan `--yes` |
| `steam-idle stop` | menghentikan satu fungsi atau semuanya |
| `steam-idle game 220` | memulakan satu permainan, atau menghentikannya jika sedang berjalan |
| `steam-idle slots 10` | idle 10 permainan pada masa yang sama |
| `steam-idle list` | memaparkan senarai permainan; juga `running`, `open`, `done`, `checked` |
| `steam-idle log` | memaparkan baris log terbaru |
| `steam-idle remote on` | mengaktifkan kawalan telefon, memaparkan alamat, kod, dan kod QR |
| `steam-idle relay show` | kawalan telefon di luar rumah: juga `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | kod QR yang menggandingkan telefon dari mana sahaja (`--no-qr`: hanya pautannya) |
| `steam-idle notify-test` | mesej ujian ke Discord, Telegram, Home Assistant, atau alamat anda sendiri (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | memaparkan telefon yang digandingkan; juga `role`, `rename`, dan `remove` untuk satu telefon |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | memaparkan tetapan, atau mengubah salah satunya |
| `steam-idle check` | menyemak Steam, daftar masuk, dan folder data |
| `steam-idle quit` | mengakhiri mod pelayan dan menutup permainannya dengan kemas |

`--json` mencetak jawapan untuk skrip, `--help` menjelaskan setiap arahan.

## Kod keluar untuk skrip

| Kod | Maksud |
|---|---|
| 0 | selesai |
| 1 | ditolak, atau berlaku ralat |
| 2 | arahan salah |
| 3 | tetingkap mahupun mod pelayan tidak berjalan |
| 4 | Steam tiada atau tiada yang masuk |
| 5 | program sudah berjalan |

## Mod pelayan: tanpa tetingkap sama sekali

Steam perlu terbuka dan sudah masuk di komputer ini. Kemudian:

```bash
steam-idle serve playtime
```

Semua yang lain berasal daripada tetapan; `steam-idle serve --help` memaparkan pilihan untuk satu pusingan. Jika Steam tertutup atau keluar daripada akaun, pelayan berhenti sementara dan meneruskan sendiri selepas itu. *Ctrl+C* atau `steam-idle quit` mengakhirinya dengan kemas.

`steam-idle serve playtime --playlist "Name"` memulakan sebuah senarai main menurut namanya. `paid` hanya mengambil permainan berbayar, `library` seluruh pustaka. (2.0.8) `free` hanya mengambil permainan percuma, `free-first` dan `paid-first` satu jenis selepas jenis lain. `touch` memainkan setiap permainan selama beberapa minit. (3.0.3)

Mula sendiri di Linux: simpan ini sebagai `~/.config/systemd/user/steam-idle.service`, kemudian jalankan `systemctl --user enable --now steam-idle`.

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

1. Muat turun [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) dan mula dengan `docker compose up -d`.
2. `docker compose logs` memaparkan kata laluan tetingkap pelayar.
3. Buka `http://localhost:6080/vnc.html`, luluskan pemasangan Steam, dan masuk sendiri, dengan “Ingat saya”. Program tidak pernah melakukan langkah-langkah ini untuk anda dan tidak pernah melihat kata laluan anda.
4. Mulai sekarang semuanya berjalan sendiri. Semak dengan `docker compose exec steam-idle steam-idle status`.
5. Kemas kini: `docker compose pull && docker compose up -d`. Steam, daftar masuk, dan kemajuan tetap ada di volume.

## Yang belum dapat

- **Belum diuji dengan akaun sebenar:** mula, tetingkap Steam, halaman daftar masuk, dan berhenti dengan kemas sudah diuji di dalam kontena. Masuk dan idle di sana belum, kerana mesin ujian pembangun tidak mempunyai akaun Steam.
- Tanpa Steam tiada yang berfungsi: Steam sendiri perlu berjalan dan sudah masuk, di pelayan juga. Kadang-kadang Steam meminta daftar masuk baru, kemudian langkah 3 perlu diulang.
- Free Packages dan kad dagangan perlu tetingkap, kerana kedua-duanya menggunakan daftar masuk di pelayar.
- Image ini perlu pemproses x86-64. Raspberry Pi tidak dapat menjalankannya.
- Steam membina sandbox-nya sendiri, jadi kontena perlu `seccomp=unconfined` (di Ubuntu 24.04 juga `apparmor=unconfined`). Itu membuat dinding kontena sedikit lebih tipis.

## Keselamatan

- Hanya komputer ini dan akaun pengguna anda yang boleh menggunakan baris arahan.
- Membuka pencapaian selalu perlu `--yes` dan boleh dilarang sepenuhnya dalam tetapan.
- Jangan pernah membuka port 6080 ke internet: siapa pun yang masuk akan duduk di depan akaun Steam anda. Daripada komputer lain, guna `ssh -L 6080:localhost:6080 user@server`.
- Kunci dan kata laluan tidak pernah dipaparkan. Masukkan dengan `steam-idle config set KEY --stdin`, supaya tidak tertinggal di sejarah arahan.
