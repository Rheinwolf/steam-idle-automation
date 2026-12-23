# Instalación

## 1. Elegir el archivo correcto

Abre [Releases](https://github.com/Rheinwolf/steam-idle-automation/releases) y descarga el archivo para tu sistema (`X.Y.Z` es la versión):

| Sistema | Archivo | Qué es |
|---|---|---|
| Windows – ambos programas | `SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe` | un instalador animado para ambos programas y ambas arquitecturas (x64/ARM64), marca lo que quieras |
| Linux – ambos programas | `…-Linux-Setup.run` | un Setup para ambos programas: `sh <archivo>`, elige Python, Flutter o ambos; muestra instalación nueva o actualización; animado, elige x86_64 o ARM64 solo |
| macOS – ambos programas | `…-macOS-Setup.dmg` | ambas apps en una imagen de disco: arrastra la(s) que quieras a *Aplicaciones* |
| Windows – Flutter | `…-Flutter-Dart-Setup.exe` / `…-Flutter-Dart-Portable.exe` | instalador / un archivo, sin instalar |
| Windows – Python | `…-Python-Tkinter-Setup.exe` / `…-Python-Tkinter-Portable.exe` | instalador / un archivo, sin instalar |
| Windows ARM64 (p. ej. Snapdragon) | `…-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe` | ventana nativa ARM64; la parte de Steam corre en la emulación x64 de Windows |
| macOS (Apple Silicon) | `…-Python-Tkinter-macos-arm64.dmg` / `…-macos-arm64-Portable.zip` | arrastrar a *Aplicaciones* / descomprimir y abrir |
| Linux x86_64 / Steam Deck | `…-linux-amd64.deb`, `…-linux-x86_64.tar.gz`, `…-linux-x86_64-Portable.AppImage` | paquete / archivo con `install.sh` / un archivo |
| Linux arm64 | lo mismo con `arm64` | |
| Android | `…-Android.apk` | app móvil, ver [Mando desde el móvil](es-Phone-Remote) |
| iPhone | `…-iOS-unsigned.ipa` | instalar con Sideloadly |
| Código fuente | `steam-idle-automation-….zip` | iniciar con `start.bat` / `./start.sh` |
| Steam Deck | `…-Steam-Deck.zip` | plugin para Decky Loader, no descomprimir, ver [Steam Deck](es-Phone-Remote#steam-deck-435) |

**¿Setup o Portable?** Setup = se instala como cualquier programa, con entrada en el menú Inicio y desinstalador. Portable = un archivo que puedes poner donde quieras (también en un USB); lo borras y desaparece.

## 2. Instalar

- **Setup de Windows:** haz doble clic, confirma la pregunta de Windows (UAC) y pulsa *Siguiente* hasta *Finalizar*. Un Setup más nuevo simplemente actualiza el programa: omite las páginas de licencia y carpeta y solo muestra *Conservar el acceso directo del escritorio* (marcada si el acceso directo está en el escritorio; desmárcala para eliminarlo). Si el programa está en marcha, el Setup pregunta primero y lo cierra (con suavidad, a la fuerza tras 6 segundos).
- **Setup de Windows (animado):** `…-Windows-Setup.exe` muestra para cada programa si se instala nuevo o se actualiza, cierra primero un programa en ejecución y copia con una lista de archivos en directo. Si la animación no puede iniciarse (o con `/VERYSILENT`) se ejecuta el asistente clásico. Todos los demás archivos de la tabla – Setups sueltos, Portables, macOS, Linux – están en `…-All-Files.zip` en la página de la versión.
- **Página de versión más ordenada (3.9.4):** cada plataforma tiene una fila con una casilla Setup y otra Portable. Nuevo: un `…-Portable.zip` por plataforma con los dos programas. Los archivos para Mac y iPhone llegan después de la publicación.
- **Setup de Linux (.run):** `sh SteamIdleAutomation-vX.Y.Z-Linux-Setup.run`. Desde la 4.0.3, un solo archivo para x86_64 y ARM64 con la misma ventana animada que en Windows. Sin escritorio, o si la ventana no se puede abrir, pregunta un menú sencillo (`--classic` lo usa siempre). Muestra para cada programa instalación nueva o actualización, pregunta cuál(es) quieres (ventana o menú de texto), cierra antes un programa en marcha e instala en tu carpeta personal (sin `sudo`). Sin preguntas: `--yes --all` (o `--python` / `--flutter`).
- **Portable de Windows:** doble clic en el `.exe`. SmartScreen puede avisar («editor desconocido») – *Más información → Ejecutar de todas formas*.
- **macOS:** abre el `.dmg`, arrastra la app a *Aplicaciones*. Primer inicio: clic derecho → **Abrir** (la app no está firmada por Apple). O en Terminal: `xattr -cr /Applications/SteamIdleAutomation.app`.
- **Linux .deb:** `sudo apt install ./SteamIdleAutomation-….deb`
- **Linux .tar.gz:** descomprime y ejecuta `./install.sh` (sin `sudo`).
- **Linux AppImage:** hazlo ejecutable con `chmod +x` (o *Propiedades → Permitir ejecutar*) y haz doble clic.

## 3. Qué más necesitas

- El **cliente de Steam**, abierto y con sesión iniciada (para tiempo de juego y logros).
- Opcional: una **clave de Steam Web API** para tiempos exactos en la nube – ver [Primeros pasos](es-Getting-Started).
- El programa usa **automáticamente** el `steamclient64.dll` propio de Steam (`steamclient.so` / `steamclient.dylib`); no hace falta tener ningún juego instalado. El `steam_api64.dll` de un juego es solo una opción de depuración en los ajustes.

## Actualizaciones

Cada programa busca una versión nueva al iniciarse (se puede desactivar: `check_updates`). Muestra primero los cambios comunes de los dos programas y luego los propios, y descarga solo sus propios archivos.

**Desde 3.6.8 – actualización en segundos, sin instalador:** una actualización encontrada se descarga en segundo plano (`…-Update.zip`, ajuste `update_mode`). Luego aparece **⟳ Update now**; un clic sustituye los archivos del programa y reinicia la aplicación en unos segundos. Los juegos de Tiempo de juego y Logros en marcha siguen y la nueva versión los retoma. Una copia portable pasa a una carpeta `Steam Idle Automation (Python)` / `(Flutter)` a su lado en su primera actualización.

**Desde 3.9.3, también si está instalado para todos los usuarios (Archivos de programa):** Windows pregunta una vez si el programa puede hacer cambios; tras *Sí*, la actualización funciona igual, sin Setup y con los juegos en marcha. Una copia con sus datos justo al lado del programa y una copia ejecutada desde el código fuente siguen usando el Setup o la página de descarga.

**4.2.0 – Actualizaciones automáticas, como en el móvil:** **Tres niveles:** desactivadas, solo descargar y avisarte (como hasta ahora) o instalar por sí solo. Los juegos en marcha siguen; la ventana desaparece unos segundos y vuelve al mismo sitio, o sigue oculta si lo estaba. **Un buen momento:** la instalación automática espera a que lleves un rato sin usar el programa. También puedes elegir: nadie en el PC, ningún juego en marcha, solo justo después del inicio o de inmediato, y solo a ciertas horas. Antes aparece un aviso con *Más tarde*, y una versión que falló nunca se vuelve a intentar por sí sola. **Cuándo y con qué frecuencia busca:** desde cada minuto hasta cada varios meses, o a una hora y un día fijos. Con intervalos cortos solo lee el número de la versión más reciente, para no alcanzar el límite de GitHub. **Sin más preguntas de Windows:** si el programa está instalado para todos los usuarios, puedes permitir las actualizaciones una vez en los ajustes. Una tarea del Programador de tareas de Windows hace entonces una sola cosa: descargar de GitHub la última versión terminada de este programa, comprobarla y ponerla en su sitio. Puedes retirar el permiso cuando quieras, y el programa sigue funcionando sin derechos de administrador. **Un último clic:** el paso a la 4.2.0 todavía te necesita. Todas las opciones están en `config.json` (`update_mode`, `update_check_*`, `update_install_when` y más).

**4.2.3 – Actualizaciones automáticas y Free Packages:** **Free Packages ya no frena las actualizaciones:** un Free Packages en marcha contaba como ocupado incluso cuando solo esperaba el final de la pausa de Steam, que a menudo dura horas. Por eso una actualización automática nunca tenía su turno. Ahora se instala durante esa pausa; si se están reclamando paquetes, espera diez minutos como máximo. **Sigue donde estaba:** tras la actualización, Free Packages continúa por sí solo, con el resto de la pausa y el número de paquetes ya reclamados.

**4.2.4 – Free Packages tras una actualización:** **Sigue también sin sesión guardada:** si la opción de recordar el inicio de sesión de Steam estaba desactivada, Free Packages podía quedarse apagado tras una actualización, porque dos partes del programa leían la sesión del mininavegador en el mismo momento y se estorbaban. Ahora una espera a la otra. **Un inicio lento no importa:** la aplicación Flutter espera a que estén la biblioteca y la sesión en lugar de omitir Free Packages sin avisar.

**4.2.5 – El tiempo de juego se cuenta una sola vez:** **Tras una actualización:** los juegos que siguen en marcha durante una actualización vuelven a mostrar las horas correctas. Antes, el tiempo ya jugado podía contarse dos veces, y un juego mostraba 29,5 horas aunque solo tenía 22. Los juegos siempre terminaron a su hora; solo fallaba lo que se mostraba. En la aplicación Flutter solo afectaba a juegos iniciados con 0 horas. **Tras detener o pausar:** una sesión ya no se suma a horas que Steam ya ha actualizado. Antes, esos juegos se daban por terminados y se omitían en el siguiente inicio, hasta reiniciar el programa.

**4.2.6 – Un solo lugar para todas las carpetas:** **Cada carpeta en su propio lugar:** ajustes y progreso, cachés, imágenes de la tienda, copias de partidas, capturas y registros están en una sola vista. Cada una puede tener su propio lugar, o todas van a una sola carpeta. *Predeterminado* devuelve cada una en cualquier momento. **Copiar, comparar y solo entonces borrar:** elige los nuevos lugares y confirma. El programa copia cada archivo, compara la copia con el original y solo después borra el original. Si algo falla, todo se queda donde estaba. Para los ajustes y las cachés el programa se reinicia una vez; los juegos en marcha siguen. **Listo para una reinstalación:** si la carpeta elegida ya contiene ajustes o cachés del programa, pregunta si debe usarlos o apartarlos. Así las cachés de otra unidad se pueden seguir usando tras reinstalar Windows.

**4.1.6 – El Setup actualiza mientras los juegos están en marcha:** **Los juegos siguen:** puedes iniciar un nuevo Setup de Windows o Linux mientras hay juegos en marcha. El programa entrega sus juegos y solo cierra su ventana, el Setup sustituye los archivos y el programa vuelve solo en la nueva versión y retoma los juegos. **Vuelta segura:** si el programa no responde o hay dos ventanas abiertas, el Setup pregunta y cierra primero el programa, como antes. Si el Setup se cancela o falla, el programa vuelve igualmente. **Desde la próxima actualización:** el programa en marcha debe ser la 4.1.6 o posterior. El paso a la 4.1.6 con el Setup lo cierra por última vez.

**4.1.4 – Ventana de actualización con todo el registro de cambios:** Se acabó la actualización vacía: una versión nueva está en GitHub de 10 a 30 minutos antes que sus archivos de Windows. Durante ese tiempo el programa solo podía ofrecer la página de descarga. Ahora toma la última versión terminada, avisa de que se está creando otra más nueva y vuelve a mirar por sí solo. Ventana grande con todas las versiones: primero todas las versiones desde la tuya y debajo las anteriores, con búsqueda. También se abre sin actualización (Ajustes, «Registro de cambios»). En tu idioma: el texto viene de los registros traducidos en GitHub, en inglés donde falta una traducción. Se guarda en la carpeta de caché y se puede leer sin conexión.

**4.2.8 – Las actualizaciones avisan (push):** **Recibir aviso en vez de preguntar:** nueva opción en *Ajustes → Actualizaciones → Mientras se ejecuta*: «En cuanto salga una versión (push)». El programa mantiene una línea abierta con el servicio gratuito ntfy.sh y recibe el aviso cuando una versión está lista. Sigue mirando, descargando y comprobando todo en GitHub, y mira por sí mismo una vez al día por si se pierde un mensaje. Está apagado hasta que lo elijas, porque ntfy.sh ve tu dirección IP. **Cada 5 minutos significa cada 5 minutos:** la hora fija con día, hora y minuto ha desaparecido. Si la habías elegido, ahora vale el intervalo que está al lado. **Solo lo que cuenta:** la ventana clásica oculta las opciones de actualización que no tienen efecto con tu elección.

**4.2.9 – La ventana vuelve como estaba:** **Tras una actualización con la ventana minimizada:** si la ventana estaba minimizada cuando se instalaba una actualización, volvía pequeña en lugar de maximizada. Ahora el programa recuerda cómo estaba antes de minimizarla. **Movida u oculta:** una ventana maximizada que se movió a otro monitor con Win + Mayús + flecha se abre allí la próxima vez, y una ventana oculta junto al reloj conserva su último sitio.

**4.3.1 – Mensajes push al teléfono:** **Llega aunque la app del teléfono esté cerrada:** un juego alcanzó su objetivo, todo ha terminado, algo se detuvo, se añadieron paquetes gratuitos nuevos. El mensaje te llega ahora también fuera de casa, sin que la app esté en marcha. **Cómo funciona:** Apple no permite push en las apps instaladas con Sideloadly, así que la app gratuita *ntfy* (iPhone y Android) recibe los mensajes. Actívalo, introduce una vez el canal privado en ntfy y envía una prueba. **Alarma cuando el PC deja de responder:** si el PC se cuelga o se queda sin corriente o sin Internet, el teléfono suena a los 30 minutos (ajustable). La alarma espera en el servidor y el PC la va aplazando mientras siga vivo. **También desde el teléfono:** las apps móviles tienen una sección nueva que activa el push, muestra y copia el canal y envía una prueba. **Tú decides:** desactivado por defecto, porque los mensajes pasan por el servidor de ntfy. Se puede ajustar qué se avisa, las horas de silencio, la agrupación, la importancia, un límite diario, un servidor propio y más, también en el modo servidor sin ventana.

**4.3.5 – Estado del idle en la Steam Deck:** **Directamente en el modo Juego:** un plugin para Decky Loader muestra en el menú de acceso rápido (botón …) lo que hace el PC: tiempo de juego, logros, paquetes gratis, tiempo restante y juegos en marcha. Puede iniciarlos y detenerlos, y avisa cuando algo termina. **Cifrado como la app móvil:** la misma comprobación del certificado del PC y los mismos códigos de un solo uso. Comparas la huella una vez y escribes el código de 8 caracteres. **A tu manera:** lo que se muestra, los avisos, la frecuencia y el idioma se pueden ajustar, con valores recomendados. **Aún sin probar en una Steam Deck real:** se probó con la parte real del programa del PC y una pantalla de Steam imitada. Avísanos de lo que no se vea bien en tu Deck.

## Desinstalar

Windows: *Configuración → Aplicaciones → Steam Idle Automation (…) → Desinstalar*. Tus ajustes y progreso en `Documentos/Steam Idle Automation` se quedan; borra esa carpeta a mano si quieres eliminarlo todo.
