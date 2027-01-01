# Línea de comandos y modo servidor ⌨️

Inicia, detén y vigila todo con comandos de texto, o deja el programa funcionando sin ventana, por ejemplo en un servidor doméstico. Steam debe estar abierto allí y con la sesión iniciada. Solo esta computadora y tu cuenta de usuario pueden usarlo.

Imagina la ventana como el tablero de un auto. La línea de comandos es el control a distancia, y el modo servidor es el mismo motor sin tablero.

> Solo el programa Python (desde 1.5.5), Windows, macOS y Linux. Usa los mismos ajustes y el mismo progreso que la ventana.

## ¿Dónde está el comando?

*Ajustes → Línea de comandos y modo servidor* muestra la línea exacta para tu computadora. En general:

| | Comando |
|---|---|
| Windows (en la carpeta del programa) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (desde el código fuente) | `python -m steam_idle.cli status` |

## Comandos

| Comando | Qué hace |
|---|---|
| `steam-idle status` | muestra qué se ejecuta, cuánto lleva y cuándo terminará |
| `steam-idle start playtime` | inicia el tiempo de juego |
| `steam-idle start achievements --yes` | inicia el desbloqueo de logros, solo con `--yes` |
| `steam-idle stop` | detiene una función o todo |
| `steam-idle game 220` | inicia un solo juego, o lo detiene si está en marcha |
| `steam-idle slots 10` | 10 juegos al mismo tiempo |
| `steam-idle list` | lista los juegos; también `running`, `open`, `done`, `checked` |
| `steam-idle log` | muestra las últimas líneas del registro |
| `steam-idle remote on` | activa el control remoto del celular, muestra dirección, código y código QR |
| `steam-idle relay show` | control remoto fuera de casa: también `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | código QR que vincula un celular desde cualquier lugar (`--no-qr`: solo el enlace) |
| `steam-idle notify-test` | mensaje de prueba a Discord, Telegram, Home Assistant o tu propia dirección (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | muestra los celulares vinculados; también `role`, `rename` y `remove` para uno solo |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | lista los ajustes o cambia uno |
| `steam-idle check` | comprueba Steam, la sesión y la carpeta de datos |
| `steam-idle quit` | termina el modo servidor y cierra sus juegos limpiamente |

`--json` da la respuesta para scripts, `--help` explica cada comando.

## Códigos de salida para scripts

| Código | Significado |
|---|---|
| 0 | hecho |
| 1 | rechazado, o hubo un error |
| 2 | comando incorrecto |
| 3 | no se ejecuta ni la ventana ni el modo servidor |
| 4 | Steam no está o nadie inició sesión |
| 5 | el programa ya se está ejecutando |

## Modo servidor: sin ninguna ventana

Steam debe estar abierto y con la sesión iniciada en esta computadora. Después:

```bash
steam-idle serve playtime
```

Todo lo demás sale de los ajustes; `steam-idle serve --help` lista las opciones para una sola ejecución. Si Steam se cierra o cierra la sesión, el servidor se pausa y luego sigue solo. *Ctrl+C* o `steam-idle quit` lo termina limpiamente.

`steam-idle serve playtime --playlist "Name"` inicia una lista por su nombre. `paid` usa solo juegos de pago y `library` toda la biblioteca. (2.0.8) `free` toma solo los juegos gratuitos, `free-first` y `paid-first` un tipo tras otro. `touch` juega unos minutos a cada juego. (3.0.3)

Inicio automático en Linux: guarda esto como `~/.config/systemd/user/steam-idle.service` y ejecuta `systemctl --user enable --now steam-idle`.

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

1. Descarga [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) e inícialo con `docker compose up -d`.
2. `docker compose logs` muestra la contraseña de la ventana del navegador.
3. Abre `http://localhost:6080/vnc.html`, acepta la instalación de Steam e inicia sesión tú mismo, con “Recordarme”. El programa nunca hace estos pasos por ti y nunca ve tu contraseña.
4. A partir de ahí funciona solo. Míralo con `docker compose exec steam-idle steam-idle status`.
5. Actualizar: `docker compose pull && docker compose up -d`. Steam, la sesión y el progreso se quedan en el volumen.

## Lo que no funciona

- **No probado con una cuenta real:** el inicio, la ventana de Steam, la página de inicio de sesión y el cierre limpio están probados en el contenedor. Iniciar sesión y acumular tiempo allí no, porque el equipo de pruebas de los desarrolladores no tiene cuenta de Steam.
- Sin Steam no funciona nada: Steam debe ejecutarse con la sesión iniciada, también en un servidor. A veces Steam pide iniciar sesión de nuevo; entonces repite el paso 3.
- Free Packages y las tarjetas necesitan la ventana, porque usan una sesión en el navegador.
- La imagen necesita un procesador x86-64. En una Raspberry Pi no funciona.
- Steam crea su propio entorno aislado, así que el contenedor necesita `seccomp=unconfined` (en Ubuntu 24.04 también `apparmor=unconfined`). Las paredes del contenedor quedan un poco más finas.

## Seguridad

- Solo esta computadora y tu cuenta de usuario pueden usar la línea de comandos.
- Desbloquear logros exige `--yes` cada vez y se puede prohibir por completo en los ajustes.
- Nunca abras el puerto 6080 a Internet: quien entre estará delante de tu cuenta de Steam. Desde otra computadora usa `ssh -L 6080:localhost:6080 user@server`.
- Las claves y contraseñas nunca se muestran. Introdúcelas con `steam-idle config set KEY --stdin` y no quedarán en el historial de comandos.
