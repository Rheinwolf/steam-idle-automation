# Baris perintah & mode server ⌨️

Mulai, hentikan, dan pantau semuanya dengan mengetik perintah, atau biarkan program berjalan tanpa jendela, misalnya di server rumah. Steam harus berjalan di sana dan sudah masuk. Hanya komputer ini dan akun penggunamu yang bisa memakainya.

Bayangkan jendela sebagai dasbor mobil. Baris perintah adalah kunci jarak jauhnya, dan mode server adalah mesin yang sama tanpa dasbor.

> Hanya program Python (sejak 1.5.5), di Windows, macOS, dan Linux. Memakai pengaturan dan kemajuan yang sama dengan jendelanya.

## Di mana perintahnya?

*Pengaturan → Baris perintah & mode server* menampilkan baris yang tepat untuk komputermu. Secara umum:

| | Perintah |
|---|---|
| Windows (di folder program) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (dari kode sumber) | `python -m steam_idle.cli status` |

## Perintah

| Perintah | Yang dilakukannya |
|---|---|
| `steam-idle status` | menampilkan apa yang berjalan, sejauh mana, dan kapan selesai |
| `steam-idle start playtime` | memulai waktu bermain |
| `steam-idle start achievements --yes` | mulai membuka pencapaian, hanya dengan `--yes` |
| `steam-idle stop` | menghentikan satu fungsi atau semuanya |
| `steam-idle game 220` | memulai satu game, atau menghentikannya kalau sedang berjalan |
| `steam-idle slots 10` | idle 10 game pada saat yang sama |
| `steam-idle list` | menampilkan daftar game; juga `running`, `open`, `done`, `checked` |
| `steam-idle log` | menampilkan baris log terbaru |
| `steam-idle remote on` | mengaktifkan remote HP, menampilkan alamat, kode, dan kode QR |
| `steam-idle relay show` | remote HP di luar rumah: juga `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | kode QR yang menyandingkan HP dari mana saja (`--no-qr`: hanya tautannya) |
| `steam-idle notify-test` | pesan tes ke Discord, Telegram, Home Assistant, atau alamatmu sendiri (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | menampilkan HP yang disandingkan; juga `role`, `rename`, dan `remove` untuk satu HP |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | menampilkan pengaturan, atau mengubah salah satunya |
| `steam-idle check` | memeriksa Steam, login, dan folder data |
| `steam-idle quit` | mengakhiri mode server dan menutup game-nya dengan rapi |

`--json` mencetak jawaban untuk skrip, `--help` menjelaskan setiap perintah.

## Kode keluar untuk skrip

| Kode | Arti |
|---|---|
| 0 | selesai |
| 1 | ditolak, atau terjadi galat |
| 2 | perintah salah |
| 3 | jendela maupun mode server tidak berjalan |
| 4 | Steam tidak ada atau tidak ada yang masuk |
| 5 | program sudah berjalan |

## Mode server: tanpa jendela sama sekali

Steam harus terbuka dan sudah masuk di komputer ini. Lalu:

```bash
steam-idle serve playtime
```

Semua yang lain berasal dari pengaturan; `steam-idle serve --help` menampilkan opsi untuk satu putaran. Kalau Steam tertutup atau keluar dari akun, server berhenti sementara dan melanjutkan sendiri sesudahnya. *Ctrl+C* atau `steam-idle quit` mengakhirinya dengan rapi.

`steam-idle serve playtime --playlist "Name"` memulai sebuah playlist menurut namanya. `paid` hanya mengambil game berbayar, `library` seluruh pustaka. (2.0.8) `free` hanya mengambil game gratis, `free-first` dan `paid-first` satu jenis setelah jenis lainnya. `touch` memainkan setiap game selama beberapa menit. (3.0.3)

Mulai sendiri di Linux: simpan ini sebagai `~/.config/systemd/user/steam-idle.service`, lalu jalankan `systemctl --user enable --now steam-idle`.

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

1. Unduh [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) dan mulai dengan `docker compose up -d`.
2. `docker compose logs` menampilkan kata sandi jendela browser.
3. Buka `http://localhost:6080/vnc.html`, setujui pemasangan Steam, dan masuk sendiri, dengan “Ingat saya”. Program tidak pernah melakukan langkah-langkah ini untukmu dan tidak pernah melihat kata sandimu.
4. Mulai sekarang semuanya berjalan sendiri. Periksa dengan `docker compose exec steam-idle steam-idle status`.
5. Pembaruan: `docker compose pull && docker compose up -d`. Steam, login, dan kemajuan tetap ada di volume.

## Yang belum bisa

- **Belum diuji dengan akun sungguhan:** mulai, jendela Steam, halaman login, dan berhenti dengan rapi sudah diuji di dalam kontainer. Masuk dan idle di sana belum, karena mesin tes pengembang tidak punya akun Steam.
- Tanpa Steam tidak ada yang berfungsi: Steam sendiri harus berjalan dan sudah masuk, di server juga. Kadang Steam meminta login baru, lalu langkah 3 harus diulang.
- Free Packages dan kartu trading butuh jendela, karena keduanya memakai login di browser.
- Image ini butuh prosesor x86-64. Raspberry Pi tidak bisa menjalankannya.
- Steam membangun sandbox-nya sendiri, jadi kontainer butuh `seccomp=unconfined` (di Ubuntu 24.04 juga `apparmor=unconfined`). Itu membuat dinding kontainer sedikit lebih tipis.

## Keamanan

- Hanya komputer ini dan akun penggunamu yang bisa memakai baris perintah.
- Membuka pencapaian selalu butuh `--yes` dan bisa dilarang sepenuhnya di pengaturan.
- Jangan pernah membuka port 6080 ke internet: siapa pun yang masuk akan duduk di depan akun Steam-mu. Dari komputer lain, pakai `ssh -L 6080:localhost:6080 user@server`.
- Kunci dan kata sandi tidak pernah ditampilkan. Masukkan dengan `steam-idle config set KEY --stdin`, supaya tidak tertinggal di riwayat perintah.
