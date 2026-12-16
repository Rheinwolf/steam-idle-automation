# Registro de cambios

> 🌍 [English](../../../CHANGELOG.md) · Español

Todos los cambios relevantes de este proyecto se documentan en este archivo. El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el proyecto usa [Versionado Semántico](https://semver.org/lang/es/).

## [2.7.2] – 2026-12-16

### Corregido – paquetes de Windows limpios, recuentos reales de logros y número de versión correcto
- **Python y Flutter ya no se sobrescriben:** ambos instaladores usaban el mismo AppId, carpeta y nombre de acceso directo; instalar uno reemplazaba al otro y el acceso directo podía abrir la app equivocada. La edición Python tiene ahora su propio AppId, carpeta y acceso directo *Steam Idle Automation (Python)*; la edición Flutter se instala como *Steam Idle Automation (Flutter)* y elimina restos de Python de su carpeta.
- **Nombres de archivo claros:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` y `…-Python-Portable.exe`.
- **Los recuentos de logros se cargan para toda la biblioteca:** la app Flutter consultaba a Steam juego por juego (unas 1.800 peticiones a la vez); Steam limitaba la mayoría y esos juegos quedaban en *abierto (?)*. Ahora pide 100 juegos por petición como la app Python, reintenta las peticiones limitadas con pausa y reconoce los juegos sin logros (servidores dedicados, herramientas).
- **Versión correcta en todas partes:** el título de la ventana y la barra lateral mostraban *v2.2* / *v2.3* fijos; ahora la versión sale de una sola constante.
- **Pruebas:** 2 pruebas Flutter nuevas (`ach_counts_test.dart`), 43 en total.

## [2.7.1] – 2026-12-16

### Corregido – la pasada de logros se atascaba en un juego que Steam rechaza
- Si Steam rechaza iniciar un juego para logros (p. ej. *SteamAPI_InitFlat failed (code=1)*), la app Flutter ya no lo reintenta sin fin. Se omite durante el resto de la pasada, la cola sigue con el siguiente juego y un mensaje claro explica los motivos habituales (juego abierto, prestado por Préstamo familiar o licencia no adquirida).

## [2.7.0] – 2026-12-15

### Añadido – App de Python: orden de la lista, pestañas de estado y mosaicos clicables en Free Packages
- **Orden de la lista** con las mismas 8 opciones que la app Flutter: logros (más/menos primero), nombre A–Z / Z–A, AppID (más nuevo/más antiguo primero), estado y aleatorio. Solo reordena lo ya cargado – sin nuevo escaneo de la tienda.
- **Pestañas de estado** sobre la tabla de Free Packages: *Todos*, *Abiertos*, *Añadidos* y *Omitidos*, cada una con su número.
- **Mosaicos clicables:** *Coincidencias* muestra todo, *Añadidos* salta a los añadidos, *Tiempo restante* a los abiertos.
- **Orden de escaneo de la tienda aparte** (relevancia, más nuevos, mejores reseñas), guardado como `free_store_sort_by`. Los ajustes antiguos se migran solos, así ambas apps entienden `free_sort_by` igual (orden de la lista).
- **Guardar conserva los ajustes de la otra app:** la app de Python ya no elimina claves que solo conoce la app Flutter al guardar `config.json`.
- **Pruebas:** 8 pruebas nuevas (`test_free_view.py`), 154 pruebas de Python en total.

## [2.6.0] – 2026-12-15

### Añadido – app Flutter en inglés y alemán con selector de idioma
- **Selector de idioma** en Ajustes › Temas: *Automático (sistema)*, *Deutsch* o *English*. El cambio se aplica al instante, sin reiniciar, y se guarda como `language` en `config.json` (misma clave que la app Python).
- **Automático** sigue el idioma del sistema como la app Python: sistema en alemán → alemán, cualquier otro idioma → inglés.
- **Todo traducido:** unos 430 textos – menús, botones, tablas, diálogos, mensajes, líneas de estado, textos explicativos y la ventana de ventajas y desventajas. Los estados de paquetes guardados en alemán y los mensajes del escaneo de la tienda también se muestran en el idioma elegido.
- **Pruebas:** 6 pruebas nuevas (`l10n_test.dart`), entre ellas toda la app en inglés en todas las pestañas sin desbordes y volver al alemán en los ajustes.

## [2.5.0] – 2026-12-15

### Añadido – Flutter: menús contextuales, lista completa de omitidos, textos explicativos, carpeta de datos propia y orden del escaneo de la tienda
- **Menús de clic derecho** en las tablas de tiempo de juego, logros y Free Packages: idlear ya / detener, desbloquear logros ahora (con confirmación), volver a la cola, reclamar ahora, omitir / dejar de omitir, abrir página de Steam, copiar AppID/SubID.
- **Lista de omitidos como en la app Python:** categorías (manual, rechazado, falta juego base, sin SubID gratis, ya en propiedad), búsqueda por nombre/AppID/SubID, abrir página de Steam, desbloquear y **Reintentar todos los rechazados**.
- **Textos explicativos:** modo de biblioteca activo (clave API o local), ventana de **Ventajas y desventajas** de ambos modos, texto en vivo del modo de tiempo de juego (objetivo / por pasada / sin fin) y vista previa del ritmo de logros.
- **Carpeta de datos propia:** la elección de ubicación (Documentos, AppData, Portable, **carpeta propia**) ahora se aplica de verdad y se comparte con la app Python (`location.json`). Al cambiar se copian configuración, progreso, historial de Free Packages y caché; los originales se conservan.
- **Escaneo de la tienda:** orden propio (relevancia, más recientes, mejor valorados) y término de búsqueda opcional (`free_search_term`, misma clave que la app Python).
- **Pruebas:** 8 pruebas nuevas (`stage2_test.dart`) y comprobaciones de interfaz para el menú contextual, la lista de omitidos y la ventana de ventajas/desventajas.

## [2.4.0] – 2026-12-15

### Corregido – Flutter: los ajustes que solo se guardaban ahora funcionan de verdad (pipeline, lote, pausas, espera, actualización automática, limpieza) + confirmaciones, «Mostrar lista» y «Probar sesión»
- **La cola de tiempo de juego continúa:** cuando terminan juegos, los siguientes de la cola arrancan automáticamente hasta vaciarla (antes la ejecución podía detenerse tras la primera ronda). Los juegos que ya alcanzaron el objetivo se marcan como terminados en vez de ejecutarse sin fin.
- **«Espera / esperar juegos nuevos»** ahora se respeta: activado = espera juegos nuevos, desactivado = la ejecución termina cuando todo está hecho.
- **Actualización automática (min)** recarga la biblioteca de Steam en segundo plano durante una ejecución; los juegos nuevos entran en la cola y los que están en marcha nunca se interrumpen (tampoco al guardar los ajustes).
- **Limpiar restos de Steam automáticamente** se ejecuta ahora al terminar una ejecución de tiempo de juego o de logros.
- **Pipeline de Free Packages:** Reclamar → Recargar → Logros → Tiempo de juego → Bucle sigue ahora los 5 interruptores; **Tamaño de lote** (0 = sin parar), **Pausa entre solicitudes** y **Cooldown (min)** sustituyen a los valores fijos; la línea de información muestra el motivo y la cuenta atrás entre rondas.
- **Confirmaciones** antes de desbloquear logros, restablecer el progreso, reiniciar Steam y cerrar la app con juegos en marcha.
- **«Mostrar lista»** (pestañas de tiempo de juego y logros) muestra todos los juegos pendientes con tiempo de juego/duración o logros pendientes y la duración total estimada.
- **«Probar sesión»** en los ajustes de Free Packages comprueba si las cookies de inicio de sesión de Steam siguen siendo válidas.
- **Pruebas:** 10 pruebas nuevas (`run_control_test.dart`) y comprobaciones de interfaz para la lista y la confirmación.

## [2.3.1] – 2026-12-15

### Corregido – lista de Free Packages: logros, orden, motivo de pausa, nombres, AppID y selección
- **Número de logros en lugar de guiones:** los números desconocidos se completan automáticamente en segundo plano: con clave API mediante la consulta por lotes rápida, sin clave mediante el endpoint público de Steam por juego. Los juegos sin respuesta se vuelven a comprobar en lugar de guardarse con un `0` falso. `…` = cargando, `—` = realmente sin logros.
- **Orden estricto:** las 8 opciones ordenan exactamente como se elige (sin reordenación oculta «abiertos primero»); los nombres se ordenan sin distinguir mayúsculas e ignorando comillas/símbolos iniciales; los números desconocidos siempre van al final.
- **Motivo de pausa:** la línea de información sobre la lista explica por qué el escaneo de la tienda (límite HTTP 429, error de servidor o de red) o el Auto-Claim (límite de Steam de ~50 licencias gratuitas nuevas por hora, sesión caducada) está en pausa, con cuenta atrás.
- **Nombres limpios:** entidades HTML como `&amp;`, `&quot;` y `&#39;` se decodifican y se reparan una vez en `free_cache.json`.
- **Columna AppID y selección:** nueva columna AppID (SubID como tooltip); un clic resalta la fila al instante, doble clic abre la página de Steam Store y un clic en la barra lateral, la barra superior o los ajustes quita el resaltado.
- **CI:** las pruebas de Flutter ahora también se ejecutan en cada pull request (finales de línea de las fuentes Flutter de nuevo en LF).

## [2.3.0] – 2026-12-15

### Añadido – Resumen estadístico de Free Packages, filtros de escaneo sobre la lista y 8 opciones de orden
- **Ajustes de escaneo y preajustes directamente sobre la lista de Free Packages (`main.dart`, `free_packages.dart`):** Preajustes (**Todos**, **Sin demos**, **Sin demos + Logros**, **Solo juegos + Logros**), 6 tipos y 3 filtros de características en una barra plegable con guardado en vivo y parámetros reales para Steam Store.
- **Estadísticas y resumen en vivo:** Tarjetas KPI clicables (**Cargados**, **Pendientes**, **Añadidos**, **Omitidos**, **ETA**), barra de progreso global (`%` + fase) y pestañas de estado.
- **8 opciones de ordenación + resaltado de fila:** Orden en vivo (Logros ↓/↑, Nombre A–Z/Z–A, AppID ↓/↑, Estado, Aleatorio + mezclar), guardado en `free_sort_by` para la lista y Auto-Claim.

## [2.2.0] – 2026-12-15

### Añadido – Caché de portadas en Documentos, registro de depuración completo, todos los ajustes e instalador Windows Flutter
- **Caché persistente de portadas en `Documents/Steam Idle Automation/cover_cache/`:** 3 modos (**Desactivado** · **Solo juegos propios** · **Todos incl. Paquetes Gratis**), estadísticas en vivo y botón **🔄 Renovar caché de imágenes** para portadas atascadas.
- **Registro de depuración completo de 3 niveles (`debug_log.dart`):** captura global de fallos con ocultación de secretos, resumen de ajustes en cabecera, interruptor **DEBUG en ventana**, abrir carpeta y copiar.
- **Paridad 100 % con todos los ajustes clásicos + instalador Windows (`flutter-setup.exe`) y ZIP portátil en GitHub Releases.**

## [2.1.0] – 2026-12-15

### Paridad completa de funciones y suite de pruebas de regresión para Flutter + Dart
- **Inicio/Parada independiente + ⏸ Standby + aviso de pool 32/32:** `stopOwner()` aísla Playtime y Achievements; despertar automático tras 2,5 s al recibir juegos en tiempo real.
- **Soporte local completo VDF sin API key (`appinfo.vdf`, `loginusers.vdf`, `localconfig.vdf`):** nombres y tiempos de juego reales.
- **Los 7 órdenes de Logros + motor completo de Paquetes Gratis + ETA adaptativo + Log de 3 niveles + Limpieza/Reinicio de Steam + Barra de título siempre oscura en Win11:** sondeo profundo aleatorio con auto-skip 3×, importación SubID de SteamDB, desbloqueo de omitidos, renovación headless 24h, ocultación de secretos y 12 pruebas de regresión automáticas.

## [2.0.0] – 2026-12-15

### Añadido – Edición de escritorio nativa 100 % Flutter + Dart (`flutter_preview/`)
- **Interfaz moderna en Flutter con 3 temas intercambiables en vivo:** **Steam Neon**, **Arcade Trophy** y **Minimal Studio**, tablas compactas de 38 px con caché local de portadas de Steam (`cover_cache.dart`), **MSI Afterburner OSD-Safe-Zone** y animaciones ambientales que se pausan en segundo plano.
- **Motor Steam 100 % Dart (`steam_worker.exe`):** Worker nativo `dart:ffi` para tiempo de juego y logros (`ISteamUserStats`) con pool de 32 ranuras, biblioteca Steam Web API + `packageinfo.vdf` y progreso real de logros, Paquetes Gratis con escaneo en vivo, envío en tiempo real, inicio de sesión en Mini-Navegador CDP, limpieza de restos y compatibilidad total con `Documents/Steam Idle Automation`.

## [1.2.1] – 2026-12-14

### Corregido
- **Clic traspasado al cerrar la ventana maximizada en Windows 10/11 HiDPI y multimonitor (`src/steam_idle/app.py`):**
  - Activado **Per-Monitor V2 DPI Awareness** nativo de Windows antes de crear `tk.Tk()`, con escalado de geometría y altura de filas (`get_ui_scale()`), eliminando el error de hit-test en la esquina superior derecha donde hacer clic en **X** cerraba la ventana maximizada detrás (p. ej., el navegador) y logrando una interfaz nítida en 4K.
  - Protección contra reentrada (`_closing`) y `root.destroy()` diferido 50 ms en `on_close()` para que Windows complete `WM_NCLBUTTONUP` antes de cerrar la ventana.

## [1.2.0] – 2026-12-14

### Añadido y mejorado
- **Envío en tiempo real de Paquetes Gratis a Tiempo de juego y Logros (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Cada paquete reclamado correctamente por el hilo de **🎁 Free Packages** (flujo continuo, sondeo anticipado de enfriamiento o reclamo individual con clic derecho) se envía **al instante (0 ms)** a las tablas, contadores y ETAs de **⏱ Playtime** y **🏆 Achievements**, incluso en reposo y sin esperar la caché de la API web de Steam.
  - Los planificadores activos añaden el juego directamente a sus colas en vivo (respetando el orden activo de Logros), y los que están en **⏸ Standby** despiertan automáticamente tras una breve pausa de 2,5 s para que el cliente local de Steam registre la licencia.
  - `_merge_live_library()` conserva los juegos recién añadidos aunque la API web de Steam tarde en reflejarlos, y las importaciones solo con SubID programan una reconciliación en segundo plano.

## [1.1.0] – 2026-12-14

### Añadido y Mejorado
- **Barra de título oscura en Windows 10/11 incluso sin foco (`src/steam_idle/app.py`):** Atributos DWM nativos (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`) en la ventana principal y todos los diálogos.
- **Desplegables limpios sin resaltado azul persistente (`src/steam_idle/app.py`):** Colores de selección `TCombobox` adaptados y limpieza automática de selección al elegir.
- **Inicio / reclamo individual con clic derecho en los 3 modos (`app.py`, `scheduler.py`):** **⏱ Tiempo de juego**, **🏆 Logros** y **🎁 Free Packages** (*Añadir este paquete ahora*).

## [1.0.0] – 2026-12-14

### Añadido – Primera versión estable multiplataforma (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 y ARM64)
- **Soporte completo para macOS Apple Silicon (ARM64) y Linux (x86_64 + ARM64):**
  - **Detección multiplataforma de Steamworks (`steamworks.py`):** localiza y valida automáticamente `steam_api64.dll` (Windows PE64), `libsteam_api.dylib` (macOS Mach-O `arm64` / Universal2, incluso dentro de paquetes `.app`/`.bundle`) y `libsteam_api.so` (Linux ELF64 `x86_64` y `aarch64`).
  - **Rutas de Steam, configuración, limpieza y login (`library.py`, `config.py`, `cleanup.py`, `steam_login.py`):** detección de Steam en macOS (`~/Library/Application Support/Steam`) y Linux (nativo, Flatpak y Snap), reinicio de Steam en macOS/Linux y limpieza POSIX del mini-navegador.
  - **Ajustes de interfaz en macOS y Linux (`virtual_table.py`, `app.py`, `start.sh`):** clic derecho en macOS (`<Button-2>` / `Ctrl+Clic`), desplazamiento suave de trackpad y X11, icono PNG y lanzador `start.sh`.
- **Empaquetado multiplataforma y CI en 4 sistemas:** genera `.ico`/`.png`/`.icns` y publica automáticamente **8 artefactos** por versión: Windows (`.exe` portátil e instalador), macOS ARM64 (`.dmg`), Linux x86_64 y ARM64 (`.tar.gz` + `install.sh` y `.deb`), ZIP fuente y paquete GHCR.

## [0.27.1] – 2026-12-14

### Corregido
- **La tabla de Logros y la cola de inicio ahora coinciden 1:1 (sin saltos al iniciar) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Antes, los juegos ya registrados en `achievements_done.json` pero con logros protegidos/DLC seguían apareciendo arriba como **`○ abierto`** antes de iniciar y luego se omitían al comenzar, haciendo saltar la lista.
  - Ahora reciben su propio estado **`✔ comprobado (protegido)`** (`ROW_CHECKED`) debajo de los juegos realmente abiertos, manteniendo idéntico el orden antes y después de iniciar.
- **Menú contextual con clic derecho en la tabla (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Hacer clic derecho en un juego comprobado/completado en **🏆 Logros** permite elegir **↻ Volver a comprobar logros** (reencolándolo en vivo), además de abrir su página de Steam y copiar el AppID.

## [0.27.0] – 2026-12-14

### Añadido
- **Orden configurable para la vista y desbloqueo de logros (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Nuevo selector **Orden** directamente sobre la tabla **🏆 Logros** (sincronizado en **Ajustes → Extras**), guardado como `achievements_order` en `config.json`, con **7 modos**:
    - **📈 Progreso (más cerca del 100 %)** *(predeterminado)*
    - **🏆 Más logros primero (de más a menos)**
    - **🏆 Menos logros primero (de menos a más)**
    - **🎯 Más logros pendientes primero**
    - **🔤 Nombre (A → Z)** y **🔤 Nombre (Z → A)**
    - **🎲 Aleatorio** – estable entre actualizaciones con botón **🔀 Mezclar de nuevo**
  - **Reordenación en vivo y sincronización exacta:** Cambiar el orden actualiza al instante la tabla, la vista previa y cualquier cola de logros **en ejecución** (`Scheduler.reorder_pending`) sin interrumpir los juegos activos.

## [0.26.2] – 2026-12-14

### Corregido
- **Las pruebas aleatorias y de cooldown fallidas vuelven de inmediato a su posición original (sin filas verdes atascadas) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes, las pruebas aleatorias en `run_deep_sanity_probe()` cambiaban a `CLAIM_CLAIMING` (fijadas arriba en verde) y no restablecían su estado al fallar, acumulando filas atascadas en la parte superior.
  - Ahora las pruebas aleatorias fallidas (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) y las sondas de cooldown en segundo plano emiten `waiting` al instante, devolviendo cada paquete a su rango ordenado original (`○ Esperando`).
  - Se eliminó una condición de carrera entre el hilo worker y la interfaz en `_upsert_free_row(..., update_state=False)` y se limpian los estados `CLAIM_CHECKING` / `CLAIM_CLAIMING` pendientes al reiniciar tras el cooldown o al detener la ejecución.
- **Colores de estado más claros en la tabla de Free Packages (`src/steam_idle/app.py`):**
  - **Ámbar (`#f0b429`)** indica ahora las solicitudes en curso (`⏳ Comprobando…` / `▶ Añadiendo…`), mientras que el **Verde (`#a4d007`)** se reserva solo para paquetes **realmente añadidos** (`✔ Añadido`).

## [0.26.1] – 2026-12-14

### Mejorado
- **Prueba aleatoria en todo el catálogo frente a bloques de 3+ paquetes bloqueados (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes de declarar cooldown tras 3 rechazos `HTTP 500` seguidos, prueba hasta **2 paquetes aleatorios nuevos de toda la lista** (si uno funciona, demuestra que no hay cooldown y avanza el contador 3× para omitir todo el bloque automáticamente); las sondas de cooldown también muestrean al azar.

## [0.26.0] – 2026-12-14

### Añadido
- **Menú contextual con clic derecho para omitir paquetes manualmente (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`):**
  - Clic derecho en cualquier fila de **🎁 Free Packages** para **⏭ Omitir paquete** (o deshacer), abrir la página de Steam o copiar AppID/SubID; actúa al instante incluso durante un cooldown activo y aparece en **👤 Omitido manualmente** dentro de **`X omitidos ↗`**.

## [0.25.1] – 2026-12-14

### Mejorado
- **Barras de desplazamiento siempre visibles, más grandes y de alto contraste (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - Altura mínima del 10 % para el control deslizante incluso con 25.000–100.000+ filas, ancho permanente de ~19 px en azul acero con líneas de agarre, prioridad de anclaje a la derecha sin recortes y reemplazo de la barra autoocultable en la pestaña **📜 Registro**.

## [0.25.0] – 2026-12-14

### Añadido
- **Omisión automática de paquetes gratuitos no reclamables tras 3 rechazos confirmados (`src/steam_idle/freepackages.py`):**
  - Si un paquete individual falla 3 veces fuera de un cooldown real (confirmado porque otro paquete sí se añade, p. ej. por bloqueo regional `HTTP 500`, configurable en **Configuración → Free Packages**), se omite automáticamente y las sondas de cooldown rotan para no atascarse nunca.
- **Enlace clicable «X omitidos ↗» debajo de «Añadidos» (`src/steam_idle/app.py`):**
  - Muestra la lista completa de paquetes omitidos con motivo, categoría, búsqueda, doble clic para abrir la página de Steam y botones **↻ Reintentar**.

## [0.24.0] – 2026-12-14

### Añadido
- **Registro de depuración continuo configurable (`src/steam_idle/debug_log.py`):**
  - **Tres niveles de registro** seleccionables en **Configuración → Extras** y directamente en la barra de la pestaña **📜 Registro** (`off` sin archivo, `important` por defecto con eventos clave/errores, y `all` con traza completa en todos los subsistemas incluyendo `worker --debug`, HTTP, CDP, pool de 32 ranuras y capturadores de excepciones).
  - **Archivo único continuo con líneas en blanco en cada reinicio:** Todo se añade de forma continua a `steam_idle.log` (nunca se sobrescribe) insertando **3 líneas en blanco** y un encabezado de sesión en cada inicio.
  - **Ocultación automática de secretos** (API key, `sessionid`, `steamLoginSecure`) y barra mejorada en la pestaña **📜 Registro** (abrir archivo/carpeta, ver detalles de depuración en vivo, tamaño del archivo y vaciado).

## [0.23.1] – 2026-12-14

### Corregido
- **Captura de cookies del Mini-Navegador con Microsoft Edge en Windows 11 (`src/steam_idle/steam_login.py`):**
  - Corrige la cancelación prematura causada por el relanzador de compatibilidad de Edge (`--edge-skip-compat-layer-relaunch`), monitoriza la ventana mediante CDP, cierra limpiamente con `Browser.close` (sin procesos huérfanos) y redirige a la portada de Steam en lugar de `/account/licenses/`.

## [0.23.0] – 2026-12-14

### Añadido
- **Mini-navegador de inicio de sesión Steam integrado y renovación automática cada 24 h (`src/steam_idle/steam_login.py`):**
  - **Botón de un clic `🌐 Steam Login`** en **🎁 Free Packages** y **Ajustes** – ya no hace falta sacar `sessionid` y `steamLoginSecure` manualmente con F12.
  - Abre un mini-navegador limpio (Edge/Chrome/Brave) directamente en `store.steampowered.com/login/` con perfil aislado (`steam_login_profile`), captura y verifica ambas cookies automáticamente y se cierra solo.
  - **Renovación nocturna automática de 24 h:** Al marcar «Recordarme», la pipeline renueva en segundo plano (`--headless=new`) las cookies caducadas sin interrupciones. Incluye botón para borrar el perfil.

## [0.22.0] – 2026-12-14

### Añadido
- **Resaltado de fila al hacer clic y doble clic para abrir la página de Steam (`VirtualTable`):**
  - Hacer clic en cualquier fila en **🎁 Free Packages**, **⏱ Tiempo de juego** o **🏆 Logros** resalta la fila completa de izquierda a derecha (`#2e5c8a`) y sigue al juego al desplazarse o reordenar.
  - Hacer doble clic (o `Enter`) abre directamente la página de Steam Store correspondiente (`/app/<appid>/` o `/sub/<subid>/`).

### Corregido
- **Cierre `UnicodeEncodeError: 'charmap'` del worker en el `.exe` (`entry.py` y `worker.py`):** Fuerza UTF-8 (`errors="replace"`) en `stdout`/`stderr` para que nombres de logros con caracteres Unicode/emojis nunca vuelvan a lanzar una ventana de error.
- **Cobertura completa del 100 % en el escaneo Free Packages:** Usa el orden determinista `Released_DESC` para eliminar los 15–35 % de duplicados de paginación por Relevancia y actualiza cachés antiguas incompletas automáticamente.
- **Aviso no bloqueante al expirar la sesión nocturna y renovación automática de `sessionid`:** Comprueba `verify_session()` antes de detenerse y muestra el aviso integrado sin congelar la interfaz.

## [0.21.0] – 2026-12-14

### Corregido
- **El escaneo de Free Packages ya no se detiene tras unos pocos miles de elementos (`src/steam_idle/freepackages.py`):**
  - **Reanudación automática ante `HTTP 429` con cuenta regresiva:** Guarda la caché de inmediato, ajusta el ritmo adaptivamente (`0,4 s` base), espera automáticamente el límite de Steam (`15 s → 30 s → 60 s …`) con cuenta regresiva en vivo y continúa hasta el 100 %.
  - **Recuperación ante `5xx`, `IncompleteRead` y páginas vacías:** Captura `http.client.HTTPException`, reintenta errores transitorios de red/JSON y páginas vacías a mitad del catálogo sin cerrar el escaneo silenciosamente.

## [0.20.0] – 2026-12-14

### Añadido
- **Actualización automática (al iniciar y en ejecución) + Modo Espera / Pausa para nuevos juegos:**
  - **Biblioteca siempre fresca al iniciar:** Pulsar **▶ Iniciar** en **⏱ Tiempo de juego** o **🏆 Logros** recarga siempre la biblioteca de Steam (incluyendo el progreso de logros).
  - **Autoactualización periódica (`auto_refresh_minutes`, por defecto `3 min`, `0 = desactivado`):** Mientras está activo o en espera, actualiza la biblioteca en segundo plano y encola automáticamente los nuevos juegos.
  - **Despertar automático desde Free Packages:** Cuando **🎁 Free Packages** añade nuevos juegos, una actualización automática despierta al instante **🏆 Logros** y **⏱ Tiempo de juego**.
  - **Modo Espera / Pausa (`watch_for_new_games`, activado por defecto):** Al terminar todos los juegos abiertos, entra en **⏸ Espera** (insignia ámbar + cuenta regresiva) aguardando nuevos juegos hasta pulsar **■ Detener** manualmente. **Recargar** también funciona en directo.

## [0.19.0] – 2026-12-14

### Añadido
- **Tablas virtualizadas completas (`src/steam_idle/virtual_table.py`) – TODOS los paquetes desplazables a 60 FPS:**
  - **🎁 Free Packages:** Se eliminó por completo el límite anterior de 450 filas visibles. Todos los paquetes cargados e importados (10.000–66.000+ entradas) aparecen ahora en la lista desplazable – Activos → todos Pendientes → todos Añadidos/Omitidos → todos Ya en biblioteca – con nueva columna de posición **`#`** e indicador en vivo del rango visible.
  - **⏱ Tiempo de juego y 🏆 Logros:** La tabla de la biblioteca también usa `VirtualTable` para mantener 60 FPS incluso con más de 10.000 títulos.
  - **Caché de propiedad local:** Las lecturas de `packageinfo.vdf` se almacenan en caché durante 30 s para que la carga en vivo de más de 66.000 paquetes nunca trabe la interfaz.

## [0.18.0] – 2026-12-14

### Añadido
- **ETA adaptativa en los 3 modos (`eta.py` + `eta_stats.json`):**
  - **⏱ Tiempo de juego:** Duración restante y fecha/hora de finalización tanto antes de iniciar como en vivo, considerando el grupo de 32 ranuras (o `∞` en modo infinito).
  - **🏆 Logros:** Usa logros abiertos, retraso configurado y sobrecarga real aprendida (`aprox.` → `aprendiendo` → `preciso`).
  - **🎁 Free Packages:** Tarjeta **ETA** con estimación inicial, protección contra picos en los primeros 90 s y aprendizaje del ritmo real a lo largo de horas/días guardado en `eta_stats.json` + ETA de escaneo en vivo.

## [0.17.0] – 2026-12-13

### Añadido
- **Grupo compartido de 32 ranuras (`SteamSlotPool`) e inicio/parada independientes:** **⏱ Tiempo de juego**, **🏆 Logros** y **🎁 Free Packages** se inician y detienen por separado, con aviso en vivo al llegar a `32 / 32` de que los juegos reales adicionales no registrarán tiempo.
- **Máx. horas por pase `0 = desactivado` y modo infinito (`∞`):** Con `0` solo aplica el objetivo de horas; con ambos en `0` funciona de forma infinita hasta detener manualmente (con advertencia clara).
- **Carga en vivo de TODOS los Free Packages + caché en disco (`free_cache.json`):** Sin límite de 250 ni `x/50`: transmite y ordena en tiempo real todos los paquetes en la tabla y guarda el catálogo en Documentos.

### Cambiado
- **Eliminada la antigua casilla «Desbloquear logros» de Extras:** Tiempo de juego y Logros quedan completamente separados en sus propias pestañas.

## [0.16.0] – 2026-12-13

### Añadido
- **Auto-prueba de cooldown configurable (`free_cooldown_probe_enabled`, cada 60 s por defecto):**
  - Prueba periódicamente el primer paquete rechazado durante la ventana móvil de 50/hora de Steam para reanudar al instante si se liberan cupos antes de los 61 minutos.
- **Reinicio desde el principio sin perder juegos tras el cooldown:** Todos los juegos rechazados durante o justo antes del cooldown se conservan y se reintentan desde el inicio en orden descendente de logros.

### Cambiado
- **🎁 Free Packages movido dentro de Resumen (`⏱` / `🏆` / `🎁`):** Vista y filtros de búsqueda más compactos; la sesión web y los ajustes de la pipeline ahora viven ordenadamente en **Ajustes** (con acceso directo **⚙ Session & Pipeline**).

## [0.15.0] – 2026-12-13

### Añadido
- **Vista en vivo detallada en 🎁 Free Packages:** tabla de 6 columnas con colores y motivo/detalle por juego, barra de progreso y aviso de cooldown.
- **Orden `🏆 Más logros primero`:** obtiene el total exacto de logros de los juegos gratuitos y los ordena de mayor a menor.
- **Botón ✔ Probar sesión:** verifica `sessionid` y `steamLoginSecure` en `store.steampowered.com/account/licenses/`.

### Corregido
- **Sesión real con `CookieJar`:** corrige el bucle 302 que impedía leer las páginas de Steam y resolver `AddFreeLicense(subid)`.
- **Detección fiable del cooldown (50/h):** detecta HTTP 429, códigos 53/84, mensajes de límite y 3 rechazos seguidos sin marcarlos como descartados permanentes.

## [0.14.0] – 2026-12-13

### Añadido
- **Pestaña 🎁 Free Packages y Pipeline automática (se ejecuta en segundo plano sin pausarse como una pestaña del navegador):**
  - Búsqueda detallada en Steam Store con preajustes (**TODOS**, **Todos sin demos**, **Sin demos + logros**, **Juegos + logros**), filtros por tipo, logros/cromos, palabra clave y vista previa.
  - Importación de listas/scripts de **SteamDB** (`steamdb.info/freepackages/`) omitiendo los paquetes ya poseídos desde `packageinfo.vdf`.
  - Encadena **1. Añadir Free Packages (límite 50/h con espera automática) → 2. Recargar biblioteca → 3. Logros → 4. Tiempo de juego** con bucle continuo opcional; las cookies se mantienen solo en RAM por defecto.

## [0.13.0] – 2026-12-13

### Añadido
- **Limpieza automática de restos de Steam (`cleanup_steam_leftovers`, activada por defecto):** elimina tras cada juego no instalado la carpeta vacía `steamapps/shadercache/<appid>` (0 archivos) y la clave huérfana del registro `HKCU\Software\Valve\Steam\Apps\<appid>` sin tocar nunca los juegos instalados.
- **Botones de mantenimiento en Configuración:** **🧹 Limpiar restos de Steam ahora** y **🔄 Reiniciar Steam** (reinicio limpio sin cerrar sesión para restablecer el estado temporal de «instalado»).
- Aviso claro en la interfaz y en el registro explicando que los juegos no instalados ocupan 0 bytes y se restablecen al reiniciar Steam.

### Cambiado
- Los procesos en segundo plano ya no establecen `SteamOverlayGameId`, evitando que Steam Overlay se enganche innecesariamente.

## [0.12.0] – 2026-12-13

### Añadido
- **API Key y SteamID64 opcionales (funciona al instante sin configuración):**
  - Sin clave de Steam Web API, la app detecta automáticamente la cuenta activa en `config/loginusers.vdf` (o `userdata/`), carga la biblioteca desde el cliente local de Steam y lee los logros en caché de `appcache/stats/*.bin` en menos de 1 s.
  - Con API key configurada, permanece activa en **modo híbrido** (Web API + caché local) para tiempos en la nube precisos y recuento completo de logros.
- Indicador de **Modo activo**, diálogo **ℹ️ Pros y contras** en Ajustes y tabla comparativa en `README.md`.

### Cambiado
- El primer inicio ya no obliga a abrir la pestaña de Ajustes si no hay API key: la biblioteca local carga automáticamente.

## [0.11.0] – 2026-12-13

### Añadido
- Ajuste independiente **Juegos a la vez (1–32)** para el modo de logros (`achievements_max_parallel`, por defecto: **1**), totalmente separado del límite de tiempo de juego.
- La vista previa en vivo, el diálogo de confirmación y la tarjeta **En ejecución** ahora muestran el límite propio del modo de logros.

## [0.10.1] – 2026-12-13

### Corregido
- Al pulsar **Iniciar (Start)** en la vista **🏆 Logros** ahora se inicia directamente el modo de logros (en lugar de volver a tiempo de juego) y la etiqueta del botón se adapta automáticamente.
- Se añadió una vista previa en vivo en **Ajustes → Ritmo de logros** para aclarar de inmediato `Máx. por juego (0 = todos)` y `Espera (seg.)`.
- El modo de tiempo de juego con logros activados ahora omite juegos sin logros pendientes y los logros protegidos por servidor ya no impiden marcar juegos como completados.

## [0.10.0] – 2026-12-13

### Añadido
- **Vista general completa de logros** junto a la de tiempo de juego, con selector directo (**⏱ Tiempo de juego** | **🏆 Logros**):
  - Muestra toda tu biblioteca (en ejecución, con logros pendientes, completados al 100 %, sin logros, excluidos y filtrados) con `desbloqueados / total`, barra de progreso individual y estado.
  - Barra de progreso global de logros cargada en segundo plano mediante la API por lotes de Steam (`GetTopAchievementsForGames`), con actualización en vivo en cada desbloqueo.
- **Mostrar lista** se adapta al modo activo (cola de horas o juegos con logros pendientes).

### Cambiado
- **🏆 Solo logros** omite automáticamente los juegos ya al 100 % (y los de 0 logros) sin lanzar procesos innecesarios y cambia automáticamente a la vista **🏆 Logros**.

## [0.9.0] – 2026-12-13

### Añadido
- Ritmo configurable para logros (tanto en **Solo logros** como al acumular horas):
  - **Máx. por juego** (`--achievements-max`, `0 = todos`): limita cuántos logros se desbloquean por juego en cada ejecución; los juegos con logros pendientes no se marcan como completados en `achievements_done.json`.
  - **Espera (seg.)** (`--achievements-delay`, `0 = instantáneo`): espera los segundos indicados entre cada logro y llama a `StoreStats()` tras cada desbloqueo para obtener marcas de tiempo distintas, respondiendo al instante al detener.
- **Carpeta de datos** compartida y seleccionable en Ajustes (por defecto: `Documents\Steam Idle Automation`, compartida entre instalador, `.exe` portátil y código fuente), con opciones **Documentos (compartida)**, **Junto al programa (portátil)**, **AppData** y **Carpeta personalizada…** con botones **Examinar** y **Abrir**, e importación automática inicial.

### Cambiado
- La pestaña de Ajustes ahora tiene desplazamiento vertical para que Guardar y Restablecer sean siempre accesibles en pantallas pequeñas o con alto DPI.

## [0.8.2] – 2026-12-13

### Corregido
- Los logros ahora funcionan con copias de `steam_api64.dll` del SDK 1.35–1.49 que no exportan `SteamAPI_SteamUserStats_v011` ni `SteamUserStats()`: el envoltorio ahora obtiene `ISteamUserStats` mediante `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` usando la versión ABI exacta detectada en los exports de la DLL.
- `load_stats()` ahora espera hasta recibir el estado real de logros del usuario desde Steam (no solo el recuento), reintenta `StoreStats()` una vez tras procesar callbacks si hace falta y omite DLLs antiguas sin API plana en la búsqueda automática.

## [0.8.1] – 2026-12-13

### Corregido
- El flujo de publicación de Windows ahora ejecuta las pruebas rápidas de los ejecutables mediante `python packaging/build.py --smoke-test` (`subprocess.run`) en lugar de PowerShell, garantizando que el `.exe` portátil y el `Setup.exe` se suban correctamente a GitHub Releases.

## [0.8.0] – 2026-12-13

### Añadido
- Lector local de la caché del cliente de Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` y `userdata/<id>/config/localconfig.vdf`): encuentra licencias gratuitas, juegos sin jugar o con pocos minutos y aplicaciones/herramientas que la Steam Web API omite, junto con su tiempo de juego local real y datos de logros.
- Ejecutables de Windows listos para usar – sin necesidad de instalar Python:
  - **Portable** (`SteamIdleAutomation-v0.8.0-portable.exe`): un único `.exe` independiente que guarda la configuración, el progreso y el registro junto a sí mismo.
  - **Instalador** (`SteamIdleAutomation-v0.8.0-setup.exe`): instalador Inno Setup con entrada en el menú Inicio, acceso directo opcional en el escritorio, desinstalador y almacenamiento limpio en `%APPDATA%\Steam Idle Automation`.
- Detección automática de `steam_api64.dll` en tus juegos de Steam instalados (prefiriendo una DLL moderna de 64 bits con soporte de logros; una DLL colocada manualmente junto al programa sigue teniendo prioridad).
- Icono de la aplicación (`assets/icon.ico`), script de compilación local (`packaging/build.py`) y compilación automática para Windows en GitHub Actions.

### Cambiado
- Los ejecutables empaquetados inician los procesos en segundo plano mediante `--worker` en lugar de `python -m steam_idle.worker`.
- El resumen de la biblioteca en el registro ahora cuenta todas las aplicaciones y herramientas detectadas localmente, no solo las instaladas.

## [0.7.0] – 2026-12-13

### Añadido
- Más fuentes: licencias gratuitas (`include_free_sub`), títulos aún no revisados por Valve, todas las apps/herramientas/programas instalados en cualquier carpeta de biblioteca de Steam y tus propios AppID.
- Filtros en la vista general: Juegos, Gratis, Apps y herramientas, AppID propios, además de una búsqueda por nombre. Solo se ejecutan los títulos que pasan los filtros.
- Botón 🔄 Recargar; la biblioteca se carga automáticamente al abrir la ventana.

### Cambiado
- La vista general muestra siempre toda la biblioteca: tipo, horas (jugadas / objetivo), progreso en porcentaje y estado (en ejecución, en espera, abierto, terminado, excluido, filtrado) de cada título. Los títulos en ejecución aparecen primero.
- La barra de progreso global abarca ahora toda la biblioteca (los títulos excluidos y filtrados no cuentan).

### Corregido
- Un mensaje de error al cargar la biblioteca podía cerrar la ventana en lugar de mostrarse.

## [0.6.0] – 2026-12-13

### Añadido
- Botón «🏆 Solo logros»: desbloquea todos los logros de cada juego que los tenga, sin acumular tiempo de juego. Cada juego se abre solo unos segundos, hasta el número configurado a la vez. La lista de exclusión sigue activa; los juegos sin logros se omiten.
- Archivo de progreso propio `achievements_done.json`; la lista de terminados muestra los logros desbloqueados por juego y el registro el total de la ronda.
- Opción del worker `--achievements-only`.

## [0.5.0] – 2026-12-13

### Cambiado
- «Omitir a partir de» es ahora el **tiempo de juego objetivo**: cada juego solo corre hasta superar ligeramente el objetivo (+6 minutos de margen), p. ej. 12,5 h jugadas y objetivo 13 h → corre 0,6 h. «Horas por juego» es ahora el límite de una ronda.
- La cola empieza por los juegos más cercanos al objetivo. La lista muestra cuánto correrá cada juego y la estimación del tiempo restante usa la duración de cada juego.
- Un juego cortado por el límite no se marca como terminado y continúa en la siguiente ronda.

## [0.4.0] – 2026-12-13

### Añadido
- Vista general en directo: tabla de juegos en ejecución con estado, tiempo transcurrido, tiempo restante y barra de progreso; tarjetas de en ejecución, en espera, terminados y tiempo restante total; barra de progreso global; listas «A continuación» y «Terminados en esta ronda».
- Diseño oscuro moderno con pestañas (Vista general, Ajustes, Registro).

### Cambiado
- Los ajustes están agrupados y explicados; el campo AppID de prueba indica claramente que es solo para el botón Prueba, y la vista general explica que Iniciar carga toda la biblioteca automáticamente.

## [0.3.0] – 2026-12-13

### Añadido
- Interfaz gráfica (`start.bat`): campos para la clave API (oculta), SteamID64, horas por juego, juegos a la vez, límite de horas, lista de exclusión, logros e idioma; botones Probar, Mostrar lista, Iniciar, Detener y Restablecer la lista de terminados; registro en vivo y línea de estado.
- Carga de la biblioteca mediante `IPlayerService/GetOwnedGames`, incluidos los juegos free-to-play jugados, con mensajes claros ante una clave errónea o un perfil privado.
- Cola de hasta 32 juegos simultáneos que omite juegos terminados, excluidos y muy jugados; progreso guardado en `done.json`, ajustes en `config.json`.
- Duración total estimada en la vista de lista.
- Cierre limpio de todos los juegos al detener y al cerrar la ventana.
- Archivos de registro `steam_idle.log` (interfaz) y `test_worker.log` (script de prueba).

## [0.2.0] – 2026-12-13

### Añadido
- Proceso en segundo plano `steam_idle.worker`: se registra en Steam con el AppID de un juego mediante `steam_api64.dll` (ctypes), se ejecuta durante un tiempo definido y se cierra limpiamente.
- Compatibilidad con varias versiones del SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 y el acceso antiguo; `RequestCurrentStats` opcional).
- Desbloqueo opcional de todos los logros (`--achievements`, desactivado por defecto).
- Detención mediante archivo de parada, vigilancia del proceso padre o Ctrl+C.
- `test_worker.bat`: prueba con doble clic con el AppID 480 (Spacewar) durante 2 minutos.
- Pruebas automáticas con bibliotecas de Steam simuladas y un flujo de pruebas.

## [0.1.1] – 2026-12-13

### Corregido
- El flujo de publicación ahora descarga el código con git directamente, porque `actions/checkout` no admite repositorios SHA-256.

## [0.1.0] – 2026-12-13

### Añadido
- Estructura del proyecto: README, licencia MIT, `.gitignore`, registro de cambios.
- Flujo automático de publicación y paquete (GitHub Actions).
- Guía de instalación y hoja de ruta.
- Traducciones del README y del registro de cambios a 16 idiomas (`docs/i18n/`).
