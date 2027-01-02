# Hoja de ruta

> 🌍 [English](../../ROADMAP.md) · [Deutsch](../de/ROADMAP.md) · [Français](../fr/ROADMAP.md) · [Español](../es/ROADMAP.md) · [Italiano](../it/ROADMAP.md) · [Português (BR)](../pt-BR/ROADMAP.md) · [Nederlands](../nl/ROADMAP.md) · [Polski](../pl/ROADMAP.md) · [Русский](../ru/ROADMAP.md) · [Українська](../uk/ROADMAP.md) · [Türkçe](../tr/ROADMAP.md) · [日本語](../ja/ROADMAP.md) · [简体中文](../zh-CN/ROADMAP.md) · [繁體中文](../zh-TW/ROADMAP.md) · [한국어](../ko/ROADMAP.md) · [العربية](../ar/ROADMAP.md) · [हिन्दी](../hi/ROADMAP.md) · [Bahasa Indonesia](../id/ROADMAP.md) · [Tiếng Việt](../vi/ROADMAP.md) · [ไทย](../th/ROADMAP.md) · [বাংলা](../bn/ROADMAP.md) · [اردو](../ur/ROADMAP.md) · **Español (Latinoamérica)** · [Português (Portugal)](../pt-PT/ROADMAP.md) · [Bahasa Melayu](../ms/ROADMAP.md) · [Čeština](../cs/ROADMAP.md) · [Magyar](../hu/ROADMAP.md) · [Română](../ro/ROADMAP.md) · [Svenska](../sv/ROADMAP.md) · [Ελληνικά](../el/ROADMAP.md) · [Български](../bg/ROADMAP.md) · [Dansk](../da/ROADMAP.md) · [Suomi](../fi/ROADMAP.md) · [Norsk bokmål](../nb/ROADMAP.md) · [Hrvatski](../hr/ROADMAP.md) · [Slovenčina](../sk/ROADMAP.md) · [Lietuvių](../lt/ROADMAP.md) · [Slovenščina](../sl/ROADMAP.md) · [Latviešu](../lv/ROADMAP.md) · [Eesti](../et/ROADMAP.md) · [Gaeilge](../ga/ROADMAP.md)

[← Volver a la página principal](README.md)

Cada versión y lo que trajo. Los detalles están en el [registro de cambios](CHANGELOG.md).

| Versión | Contenido | Estado |
|---|---|---|
| 0.0.1 | Primer commit: el repositorio con su README | ✅ |
| 0.0.2 | Estructura del proyecto, licencia, documentación, traducciones | ✅ |
| 0.0.3 | Corrección: flujo de publicación para el repositorio SHA-256 | ✅ |
| 0.0.4 | Proceso en segundo plano (`steam_api64.dll` mediante `ctypes`, varias versiones del SDK, logros opcionales) | ✅ |
| 0.0.5 | Interfaz Tkinter, carga de la biblioteca, filtros, cola, archivo de progreso, `start.bat` | ✅ |
| 0.0.6 | Interfaz oscura moderna con vista general en directo: juegos en ejecución, tiempo restante, barras de progreso | ✅ |
| 0.0.7 | Tiempo de juego objetivo: cada juego corre solo hasta superar el objetivo, los más cortos primero | ✅ |
| 0.0.8 | Modo “Solo logros”: desbloquear logros sin acumular tiempo de juego | ✅ |
| 0.0.9 | Biblioteca completa: licencias gratuitas, apps/herramientas instaladas, AppID propios, filtros, progreso global | ✅ |
| 0.1.0 | Biblioteca local completa de Steam (`appinfo.vdf` / `packageinfo.vdf` / `localconfig.vdf`), `steam_api64.dll` automática, `.exe` portátil e instalador | ✅ |
| 0.1.1 | Corrección: prueba rápida de la versión de Windows en GitHub Actions | ✅ |
| 0.1.2 | Corrección: logros con las DLL del SDK de Steam 1.35–1.49 (vía ISteamClient) | ✅ |
| 0.1.3 | Ritmo de logros (máx. por juego y espera en seg.) y carpeta de datos compartida seleccionable (`Documents\Steam Idle Automation`) | ✅ |
| 0.1.4 | Vista general completa de logros (`desbloqueados / total`, barras de progreso, juegos abiertos y completados, actualizaciones en vivo) | ✅ |
| 0.1.5 | Botón Iniciar que conoce el modo actual, vista previa del ritmo de logros | ✅ |
| 0.1.6 | Límite independiente de juegos simultáneos para logros (por defecto 1) | ✅ |
| 0.1.7 | API key opcional (modo Steam local inmediato + comparativa de pros y contras, modo híbrido con clave) | ✅ |
| 0.1.8 | Limpieza automática de restos de Steam (carpetas `shadercache` vacías y registro de juegos no instalados), aviso en la interfaz y reinicio de Steam con un clic | ✅ |
| 0.1.9 | **🎁 Free Packages y Pipeline automática:** búsqueda detallada y filtros (TODOS / sin demos / logros / importar SteamDB) → añadir (bucle 50/h en segundo plano) → recargar → logros → tiempo de juego | ✅ |
| 0.2.0 | **🎁 Vista en vivo de Free Packages y orden por más logros:** tabla en vivo de 6 columnas con motivos, `🏆 Más logros primero`, corrección CookieJar, prueba de sesión y detección confiable del cooldown | ✅ |
| 0.2.1 | **🎁 Free Packages dentro de Resumen, Ajustes ordenados y auto-prueba de cooldown:** Vista compacta dentro de Resumen (`⏱` / `🏆` / `🎁`), sesión y pipeline movidos a Ajustes, prueba automática cada 60 s y reinicio desde el principio sin perder juegos | ✅ |
| 0.2.2 | **Grupo compartido de 32 ranuras, inicio/parada independientes, modo `0 = desactivado` / infinito y transmisión en vivo de TODOS los Free Packages + caché:** Control independiente de Tiempo de juego, Logros y Free Packages con aviso `32/32`, sin casilla antigua en Extras y caché `free_cache.json` sin límite `x/50` | ✅ |
| 0.2.3 | **ETA adaptativa en los 3 modos (`eta_stats.json`):** Duración restante y fecha/hora estimada en Tiempo de juego, Logros y Free Packages (aprende tu ritmo real a lo largo de horas y días y mejora su precisión) + ETA de escaneo | ✅ |
| 0.2.4 | **Tablas virtualizadas completas (`VirtualTable`, 60 FPS para 66,000+ filas):** Límite de 450 filas eliminado – todos los Free Packages desplazables con columna `#` y rango en vivo + tabla de biblioteca virtualizada y caché de `packageinfo.vdf` | ✅ |
| 0.2.5 | **Autoactualización (inicio y en vivo) + Modo Espera:** Recarga siempre al iniciar, actualiza periódicamente (3 min por defecto) y tras Free Packages, y permanece en **⏸ Espera** aguardando nuevos juegos hasta detener manualmente | ✅ |
| 0.2.6 | **Escáner Free Packages resiliente al 100 %:** Reanudación automática ante `HTTP 429` con cuenta regresiva y ritmo adaptativo, más reintentos ante `5xx` / `IncompleteRead` / páginas vacías para completar 10,000–66,000+ paquetes sin paradas | ✅ |
| 0.2.7 | **Resaltado + Doble clic a Steam, Fix UTF-8 del worker y Escaneo 100 %:** Clic resalta fila, doble clic abre Steam; corregido fallo `cp1252`; paginación determinista `Released_DESC` sin duplicados + aviso de sesión no bloqueante | ✅ |
| 0.2.8 | **Mini-navegador Steam Login y renovación auto 24 h (`steam_login.py`):** Botón `🌐 Steam Login` que captura y verifica `sessionid` + `steamLoginSecure` sin F12 + renovación silenciosa de 24 h en segundo plano | ✅ |
| 0.2.9 | **Fix Edge Windows 11 para Mini-Navegador:** Corrige cancelación temprana (`--edge-skip-compat-layer-relaunch`), control vía CDP, cierre limpio `Browser.close` sin procesos huérfanos y redirección a portada Steam | ✅ |
| 0.3.0 | **Registro de depuración continuo (`debug_log.py`):** 3 niveles (**Desactivado** / **Solo importante** / **Todo** incl. `worker --debug`, HTTP/CDP/pool/excepciones) en un `steam_idle.log` continuo con líneas en blanco en cada reinicio, ocultación de secretos y barra rápida en **📜 Registro** | ✅ |
| 0.3.1 | **Omisión automática segura tras 3 rechazos y diálogo “Omitidos ↗” clicable:** Omite paquetes bloqueados por región tras 3 rechazos confirmados fuera de cooldown (con sondas rotativas), guarda motivos en `claimed_free.json` y hace clicable **`X omitidos ↗`** bajo **Añadidos** (filtro, búsqueda, enlace Steam y **↻ Reintentar**) | ✅ |
| 0.3.2 | **Barras de desplazamiento siempre visibles y más grandes:** Altura mínima del 10 % (`virtual_table.py`) incluso con 25,000–100,000+ filas, diseño azul acero permanente de ~19 px con agarre, sin recortes y barra fija en **📜 Registro** | ✅ |
| 0.3.3 | **Menú contextual para omitir manualmente:** Clic derecho en cualquier fila de **🎁 Free Packages** para omitir/deshacer, abrir Steam o copiar ID — actúa al instante incluso en cooldown y aparece como **👤 Omitido manualmente** en **`X omitidos ↗`** | ✅ |
| 0.3.4 | **Prueba aleatoria en todo el catálogo contra bloques de 3+ paquetes bloqueados:** Antes de declarar cooldown tras 3 `HTTP 500`, prueba hasta 2 paquetes aleatorios nuevos de toda la lista (sin bloqueos ni con 10+ juegos restringidos seguidos; sondas aleatorias) | ✅ |
| 0.3.5 | Las pruebas aleatorias fallidas vuelven a su lugar original (sin filas verdes atascadas), colores de tabla más claros | ✅ |
| 0.3.6 | Orden de logros a elegir (7 modos + remezcla en vivo) | ✅ |
| 0.3.7 | La tabla de logros coincide 1:1 con la cola de inicio, clic derecho “volver a comprobar” | ✅ |
| 0.3.8 | Versión estable multiplataforma: Windows x64, macOS Apple Silicon, Linux x86_64 y ARM64 | ✅ |
| 0.3.9 | Barra de título de Windows oscura, listas desplegables limpias, iniciar/añadir elementos sueltos con clic derecho | ✅ |
| 0.4.0 | Free Packages envía juegos nuevos en vivo a Tiempo de juego y Logros | ✅ |
| 0.4.1 | Corrección: cerrar una ventana maximizada ya no hace clic en la ventana de detrás | ✅ |
| 0.4.2 | Nueva edición: aplicación de escritorio nativa Flutter/Dart | ✅ |
| 0.4.3 | Edición Flutter: todas las funciones de la aplicación Python, más pruebas de regresión | ✅ |
| 0.4.4 | Edición Flutter: todos los ajustes, caché de portadas, registro de depuración completo e instalador de Windows | ✅ |
| 0.4.5 | Free Packages: estadísticas en vivo, ajustes del escaneo en el mismo lugar, 8 órdenes | ✅ |
| 0.4.6 | Lista de Free Packages corregida: logros, orden, motivos de pausa, nombres, AppID y selección | ✅ |
| 0.4.7 | Flutter: los ajustes que solo se guardaban ahora funcionan de verdad, preguntas de seguridad, “Mostrar lista” y “Probar sesión” | ✅ |
| 0.4.8 | Flutter: menús de clic derecho, lista completa de omitidos, explicaciones, carpeta de datos propia, orden del escaneo de la tienda | ✅ |
| 0.4.9 | Aplicación Flutter en inglés y alemán con selector de idioma | ✅ |
| 0.5.0 | Aplicación Python: orden de la lista de Free Packages, pestañas de estado y mosaicos clicables | ✅ |
| 0.5.1 | Los juegos que Steam rechaza se omiten durante la sesión de logros | ✅ |
| 0.5.2 | Instaladores separados para Python y Flutter, números de versión correctos | ✅ |
| 0.5.3 | Python/Tkinter y Flutter/Dart pasan a ser dos programas independientes | ✅ |
| 0.5.4 | Se vuelve a encontrar toda la biblioteca (nueva caché appinfo dividida de Steam) | ✅ |
| 0.5.5 | Orden del tiempo de juego (menos tiempo restante primero) y parada confiable en el objetivo | ✅ |
| 0.5.6 | Una sola lista en orden de inicio, pestañas de logros, Flutter Portable como un único EXE | ✅ |
| 0.5.7 | 📱 Control remoto desde el celular para ambos programas | ✅ |
| 0.5.8 | Setup combinado para ambos programas; cada Setup también actualiza | ✅ |
| 0.5.9 | Un campo de búsqueda en cada columna de tabla | ✅ |
| 0.6.0 | El límite real de licencias gratuitas de Steam, corrección HTTP 403, los 84 códigos de resultado | ✅ |
| 0.6.1 | Versiones portables para Linux (AppImage) y macOS (ZIP) | ✅ |
| 0.6.2 | Juegos propios desde la cuenta de Steam, comprobación antes de añadir, filtros de ignorados/lista de deseos | ✅ |
| 0.6.3 | Los logros protegidos se omiten, protección del reembolso | ✅ |
| 0.6.4 | Cookies de inicio de sesión de Steam en el Administrador de credenciales de Windows | ✅ |
| 0.6.5 | 📱 Aplicación móvil para Android y iPhone | ✅ |
| 0.6.6 | Free Packages: solo regalos, demos realmente desactivadas | ✅ |
| 0.6.7 | Vista de logros por juego: desbloquear o bloquear logros sueltos | ✅ |
| 0.6.8 | Desbloqueo natural: los más comunes primero, pausas aleatorias | ✅ |
| 0.6.9 | Modo vigilante: reclama automáticamente los regalos por tiempo limitado | ✅ |
| 0.7.0 | Limpiar licencias gratis | ✅ |
| 0.7.1 | Farmear tarjetas | ✅ |
| 0.7.2 | El farmeo se pausa mientras juegas tú | ✅ |
| 0.7.3 | Usa el steamclient64.dll propio de Steam | ✅ |
| 0.7.4 | Canjear muchas claves de Steam a la vez | ✅ |
| 0.7.5 | Lista de deseos y alarma de ofertas | ✅ |
| 0.7.6 | Espacio en disco e instalaciones | ✅ |
| 0.7.7 | Control remoto desde el celular cifrado (TLS con fijación de certificado) | ✅ |
| 0.7.8 | Gestor de partidas guardadas | ✅ |
| 0.7.9 | Los juegos en marcha ya no muestran la sesión actual dos veces | ✅ |
| 0.8.0 | Ordenación opcional de la biblioteca, limpieza más inteligente de licencias gratuitas | ✅ |
| 0.8.1 | Estimación de tiempo restante en varias etapas que aprende tu ritmo | ✅ |
| 0.8.2 | Certificados de bibliotecas probadas (sin criptografía propia) | ✅ |
| 0.8.3 | Objetivo de farmeo “precio por hora” | ✅ |
| 0.8.4 | Actualizaciones verificadas, control remoto más seguro, análisis de código revisado | ✅ |
| 0.8.5 | Panel de estadísticas con el valor de la cuenta | ✅ |
| 0.8.6 | Normas de la comunidad, plantillas y una wiki en 17 idiomas | ✅ |
| 0.8.7 | Wiki completa: 12 páginas en 17 idiomas | ✅ |
| 0.8.8 | Wiki retirado por ahora | ✅ |
| 0.8.9 | Free Packages siguen tras un corte de Internet | ✅ |
| 0.9.0 | Wiki completa: 12 páginas en 17 idiomas | ✅ |
| 0.9.1 | Inicio automático con la PC, continuar tras reiniciar, alarma sin conexión en el celular | ✅ |
| 0.9.2 | Se reconocen DLC y mods sin su juego base | ✅ |
| 0.9.3 | Juegos base gratuitos primero, juegos de pago omitidos, “Reintentar omitidos” corregido | ✅ |
| 0.9.4 | Reintentar logros protegidos, diálogo de recarga de Free Packages | ✅ |
| 0.9.5 | Caché de Free Packages guardada legible (una entrada por línea) | ✅ |
| 0.9.6 | Reintentar logros protegidos desde un menú en su propia pestaña | ✅ |
| 0.9.7 | Contadores honestos al buscar, los diálogos se abren sobre la ventana de la aplicación | ✅ |
| 0.9.8 | Un motivo claro para cada página de la tienda sin licencia gratuita | ✅ |
| 0.9.9 | El Setup cierra primero el programa abierto, conserva el acceso directo del escritorio, aspecto Design Alpha | ✅ |
| 1.0.0 | Se reconoce el Acceso anticipado, Steam decide sobre el límite de activación | ✅ |
| 1.0.1 | El Setup Design Alpha muestra una lista en vivo de los archivos copiados | ✅ |
| 1.0.2 | Guardado a prueba de fallos en ambas aplicaciones, bloqueo de publicación | ✅ |
| 1.0.3 | Los paquetes se añaden en el orden que muestra la lista | ✅ |
| 1.0.4 | Cada versión compila exactamente el commit que la inició | ✅ |
| 1.0.5 | Ya no aparece un falso “sesión caducada” en el límite de Steam | ✅ |
| 1.0.6 | Página de ajustes en hasta tres columnas en pantallas anchas | ✅ |
| 1.0.7 | Tiempo restante total para los tres modos | ✅ |
| 1.0.8 | Objetivo combinado, cambiar el objetivo en vivo durante una sesión | ✅ |
| 1.0.9 | Recuento de logros como en el perfil de Steam (desactivable) | ✅ |
| 1.1.0 | 🤖 Asistentes de IA (MCP): Claude, ChatGPT/Codex, Gemini CLI, Cursor … pueden leer y (opcionalmente) controlar el programa | ✅ |
| 1.1.1 | “Conectar Claude Desktop” encuentra la nueva carpeta de datos de Claude | ✅ |
| 1.1.2 | Sigue funcionando junto al reloj (ícono con resumen), recuerda la ventana | ✅ |
| 1.1.3 | Comprobación del perfil de Steam explicada en los ajustes y reiniciable; cifra del perfil corregida | ✅ |
| 1.1.4 | Hoja de ruta completa otra vez, cada versión se convierte en un despliegue de GitHub | ✅ |
| 1.1.5 | .exe de Windows con bootloader propio y detalles de archivo (editor Rheinwolf), menos falsas alarmas de Defender | ✅ |
| 1.1.6 | Cada versión recibe también su paquete; versiones antiguas registradas como despliegues | ✅ |
| 1.1.7 | Cada archivo JSON legible y ordenado A–Z / 0–∞, las nuevas entradas van a su lugar | ✅ |
| 1.1.8 | Descargas nativas de Windows ARM64 para ambos programas (el worker de Steam sigue en x64) | ✅ |
| 1.1.9 | Guardar en caché todo el catálogo de Steam (actualizar / reconstruir) y carpeta de caché propia | ✅ |
| 1.2.0 | El catálogo indexa cada aplicación (demos, DLC, mods …) con datos de la tienda y ventana de estadísticas | ✅ |
| 1.2.1 | Un único registro común: los cambios compartidos se escriben una vez | ✅ |
| 1.2.2 | Emparejamiento cifrado con Windows, códigos de un solo uso, la PC se vuelve a encontrar, contraseña TOTP propia, pantalla de inicio de la app | ✅ |
| 1.2.3 | Corrección Flutter: cifrar ajustes antiguos ya no bloquea config.json | ✅ |
| 1.2.4 | Un solo Setup animado de Windows para ambos programas (x64/ARM64), archivos sueltos en un ZIP | ✅ |
| 1.2.5 | Actualización en segundos sin instalador: descarga en segundo plano, un clic, los juegos siguen | ✅ |
| 1.2.6 | Programa Flutter en Linux y macOS, un Setup para Linux (.run) y otro para macOS (.dmg) | ✅ |
| 1.2.7 | El inicio de sesión de Steam sobrevive a actualizaciones, cerrar la ventana ya no bloquea el botón | ✅ |
| 1.2.8 | La comprobación del perfil de Steam vuelve a cubrir todo el catálogo (números primero, 429 frena) | ✅ |
| 1.2.9 | El steamclient64.dll propio de Steam es el predeterminado en todas partes (DLL del juego = opción de depuración) | ✅ |
| 1.3.0 | Cada despliegue indica su versión, sin huecos | ✅ |
| 1.3.1 | Todas las cachés en un solo archivo SQLite (steam_cache.db), gestión de cachés en los ajustes | ✅ |
| 1.3.2 | Versión de Windows completa de 1.3.1 (pruebas de Flutter también en Windows) | ✅ |
| 1.3.3 | Siempre el SQLite más reciente en ambos programas, versión en la gestión de cachés | ✅ |
| 1.3.4 | Gestión de cachés en directo y correcta, caché de Free Packages con todos los tipos | ✅ |
| 1.3.5 | Instalador de Windows de prueba para cada pull request (probar antes de publicar) | ✅ |
| 1.3.6 | Cifrado AES-256 de todos los secretos en cada sistema + paquete de traslado (Argon2id) | ✅ |
| 1.3.7 | Editor de estadísticas y logros (cambiar valores como SAM/SGI, copias de seguridad, 20 opciones) | ✅ |
| 1.3.8 | Horarios de idle: cuándo puede funcionar cada función (reglas, por función, periodo) | ✅ |
| 1.3.9 | Ubicaciones de partidas fuera de Steam Cloud desde la base Ludusavi | ✅ |
| 1.4.0 | Interfaz de Python en 17 idiomas, sigue el idioma del sistema | ✅ |
| 1.4.1 | Editor de partidas (JSON/INI/XML/plist/SQLite/registro/hex, copia antes de cada cambio, 22 opciones) | ✅ |
| 1.4.2 | App nativa para iPhone con Liquid Glass (iOS 26), nuevos íconos, 26 opciones de diseño | ✅ |
| 1.4.3 | Interfaz de Flutter en 17 idiomas, sigue el idioma del sistema | ✅ |
| 1.4.4 | Corrección: la ventana de Python se congelaba en “Buscar actualización” | ✅ |
| 1.4.5 | Corrección: Free Packages ya no muestra juegos no publicados (“Próximamente”) | ✅ |
| 1.4.6 | Caché y catálogo de Steam en un solo lugar, la comprobación del perfil ya no reinicia en la biblioteca | ✅ |
| 1.4.7 | Pestaña Partidas propia: buscar en toda la biblioteca, editar, copiar o abrir partidas con un clic; clic derecho → Editar partida | ✅ |
| 1.4.8 | Corrección: la rueda del mouse también desplazaba la ventana detrás de un diálogo | ✅ |
| 1.4.9 | Pestaña Búsqueda en la tienda: todo el catálogo de Steam, filtros, plantillas, ocultar juegos propios | ✅ |
| 1.5.0 | La ventana de actualización muestra los cambios comunes; actualización con un clic en instalaciones para todos los usuarios | ✅ |
| 1.5.1 | Free Packages: filtro fino por valoración, etiquetas e idioma, playtests, pausa mientras juegas | ✅ |
| 1.5.2 | El idle se pausa mientras juegas en otro dispositivo (p. ej. Steam Deck) | ✅ |
| 1.5.3 | Las colecciones se llenan solas según reglas (demos, 100 %, género, etiquetas, valoración …), con vista previa y copia de seguridad | ✅ |
| 1.5.4 | Ritmo de desbloqueo como una partida real: orden y pausas según los porcentajes mundiales o el perfil público de un amigo | ✅ |
| 1.5.5 | Línea de comandos y modo servidor sin ventana, además de una imagen de Docker con Steam | ✅ |
| 1.5.6 | Asistentes de IA también en el programa Flutter; plugin real de Claude en cada versión; ventana de conexión con luces | ✅ |
| 1.5.7 | Partidas guardadas en texto claro, menú de trucos para 20 juegos, mods desde su propio repositorio de GitHub (solo juegos sin conexión) | ✅ |
| 1.5.8 | Nueva ventana de Python (Qt) con diseños, luz giratoria y desplazamiento suave; la ventana clásica sigue disponible | ✅ |
| 1.5.9 | Cambiar entre tus propias cuentas de Steam sin contraseña; cada cuenta con sus listas y ajustes | ✅ |
| 1.6.0 | Un Setup animado para Linux: ambos programas, x86_64 y ARM64 en un solo archivo | ✅ |
| 1.6.1 | Tarjetas, inventario y mercado de la comunidad en una sola ventana: precios, valor en gemas, tarjetas que faltan, venta solo tras tu sí | ✅ |
| 1.6.2 | Ayudante para los eventos de Steam: qué regalan las rebajas, qué falta, fechas y avisos; lista de descubrimientos si lo pides | ✅ |
| 1.6.3 | Gestionar capturas (copia, restaurar, exportar, añadir) y archivos de Workshop, incluidos los restos de juegos desinstalados | ✅ |
| 1.6.4 | Objetivo “lo que se tarda en terminar el juego” (IGDB o tiempos propios) con columna en la biblioteca | ✅ |
| 1.6.5 | 100 % más rápidos de la biblioteca, búsqueda de guía para cada logro, gráfico de tus desbloqueos | ✅ |
| 1.6.6 | Usar las ranuras de logros libres para tiempo de juego | ✅ |
| 1.6.7 | Programa Flutter: utilizable justo después de una actualización, juegos en marcha siempre visibles, ventana en el monitor correcto | ✅ |
| 1.6.8 | Imágenes de juegos que faltan desde Steam y SteamGridDB, imágenes en la lista de la biblioteca de Python | ✅ |
| 1.6.9 | Familia de Steam: juegos prestados con su propietario y reglas prudentes para el idle | ✅ |
| 1.7.0 | Todas las funciones nuevas probadas juntas: ranuras compartidas, ventanas pequeñas y restos de textos en alemán corregidos | ✅ |
| 1.7.1 | Ventana de actualización con todo el registro de cambios en tu idioma; las versiones sin terminar se saltan | ✅ |
| 1.7.2 | Ventana nueva: desplazamiento fluido, filtros sin espera, imágenes cargadas de antemano; los juegos siguen al cambiar de ventana | ✅ |
| 1.7.3 | El Setup actualiza mientras los juegos están en marcha | ✅ |
| 1.7.4 | Las imágenes de toda la tienda de Steam por adelantado, si quieres: tamaño medido antes, pausar y seguir | ✅ |
| 1.7.5 | Los juegos sin licencia cuentan como comprobados en vez de seguir abiertos para siempre | ✅ |
| 1.7.6 | Números de fila a la izquierda de cada lista de juegos, solo como orientación al desplazarse | ✅ |
| 1.7.7 | Actualizaciones automáticas: desactivadas, solo descargar o instalar por sí solo, con tus horarios y sin preguntas de Windows | ✅ |
| 1.7.8 | Las imágenes de la tienda vuelven a cargarse tras la mudanza del servidor de imágenes de Steam, y los errores indican el motivo real | ✅ |
| 1.7.9 | La ventana nueva está ordenada y es compacta: entradas de menú propias, ajustes centrados, zoom de las listas y de la ventana | ✅ |
| 1.8.0 | Las actualizaciones automáticas ya no esperan a Free Packages, que después sigue donde estaba | ✅ |
| 1.8.1 | Free Packages también continúa tras una actualización cuando la sesión de Steam no está guardada | ✅ |
| 1.8.2 | El tiempo de juego se cuenta una sola vez: horas correctas tras actualizar, detener o pausar | ✅ |
| 1.8.3 | Todas las carpetas en una vista: mover cada una a su propio lugar, copiada y comparada con seguridad | ✅ |
| 1.8.4 | Los paquetes gratuitos nuevos llegan en directo desde la lista de cambios de Steam y pasan al principio de la cola | ✅ |
| 1.8.5 | Las actualizaciones pueden avisar por push en vez de buscarse; la hora fija de búsqueda desapareció | ✅ |
| 1.8.6 | Tras una actualización, la ventana vuelve maximizada y en su monitor, aunque estuviera minimizada | ✅ |
| 1.8.7 | El ícono junto al reloj está siempre mientras el programa esté abierto | ✅ |
| 1.8.8 | Mensajes push al teléfono, incluso con la app cerrada, y una alarma cuando la PC deja de responder | ✅ |
| 1.8.9 | Mercado de tarjetas: orden de compra más alta, precios nuevos para tus ofertas, crear y abrir sobres de tarjetas, sesión de la comunidad reparada | ✅ |
| 1.9.0 | Duración, Steam Deck y ProtonDB en la búsqueda de la tienda y las reglas de colecciones, plantillas “Dominados” y “Abandonados” | ✅ |
| 1.9.1 | Las insignias muestran qué tarjetas que faltan tiene el bot de SteamCardExchange, con enlace (no se envían ofertas de intercambio) | ✅ |
| 1.9.2 | Steam Deck: un plugin de Decky muestra el estado del idle en el modo Juego e inicia o detiene la PC | ✅ |
| 1.9.3 | El inventario como página principal: filtrar, proteger y vender todo lo que nunca usas | ✅ |
| 1.9.4 | Alarma: la aplicación nota sola si Steam no suma tiempo de juego o muestra otras horas | ✅ |
| 1.9.5 | Cazador de puestos en la página de estadísticas: tiempo de juego total, cuenta atrás en directo hasta la próxima meta, título propio | ✅ |
| 1.9.6 | Cada mañana un informe en el celular: horas, nuevos juegos gratis, logros y errores desde ayer | ✅ |
| 1.9.7 | Un botón lo detiene todo y otro además cierra el programa de verdad | ✅ |
| 1.9.8 | Resumen del año: el expediente laboral de tu PC con horas, turnos y carta de recomendación, solo con datos registrados | ✅ |
| 1.9.9 | Aviso cuando inicias tú mismo un juego número 33; un juego en idle puede dejar lugar | ✅ |
| 2.0.0 | La sesión de Steam se renueva a tiempo; si caduca, solo espera Free Packages | ✅ |
| 2.0.1 | Cazador de clasificaciones también en la ventana clásica, un único tiempo de juego total, el límite de Steam explicado en tu idioma | ✅ |
| 2.0.2 | Mucha menos memoria: el catálogo de Steam está solo una vez en la RAM, o solo su parte activa si quieres | ✅ |
| 2.0.3 | Iniciar sesión en Steam desde el celular: un toque abre la app de Steam y Free Packages sigue | ✅ |
| 2.0.4 | Inicio más rápido del programa Python: primero ventana, resumen y juegos en marcha, el resto uno a uno | ✅ |
| 2.0.5 | App de iPhone: cada tarjeta y cada juego abre una página, diseño iOS 27, actividad en vivo, widgets, Siri; las mismas páginas en Android | ✅ |
| 2.0.6 | La app para iPhone se llama ahora *Idle Remote*, demo sin PC, preparada para TestFlight y AltStore PAL | ✅ |
| 2.0.7 | Nueva ventana fluida del programa Python: diseños, páginas y listas responden al instante, los juegos en marcha se ven en verde | ✅ |
| 2.0.8 | Listas de hasta 32 juegos favoritos que funcionan hasta que las detengas, y un modo solo para juegos de pago | ✅ |
| 2.0.9 | Iluminación de la PC (RGB): teclado, mouse y ventiladores muestran la luz giratoria de la ventana | ✅ |
| 2.1.0 | Lista de tiempo de juego con las pestañas Todos, Pendientes, Hechos y Omitidos, siempre en directo | ✅ |
| 2.1.1 | Búsqueda de paquetes de juegos baratos con el precio por juego nuevo; los juegos marcados van juntos al carrito de Steam | ✅ |
| 2.1.2 | Steam Ladder en el cazador de clasificaciones: tu puesto en el mundo, la región y el país, y a quién adelantarás después | ✅ |
| 2.1.3 | Mover carpetas: la barra avanza siempre; las ventanas se abren donde está el programa; registro de cambios completo sin conexión | ✅ |
| 2.1.4 | Un solo almacén de imágenes para todas las ventanas; juegos, lista de deseados, inventario y precios visibles al iniciar; todas las cachés en una tabla | ✅ |
| 2.1.5 | Conectar una carpeta de datos antigua tras un Windows nuevo: se reconoce y se fusiona, no se sobrescribe nada | ✅ |
| 2.1.6 | Control remoto fuera de casa sin VPN: mediante un buzón en tu propia cuenta gratuita de Cloudflare; Tailscale sigue como opción con ayuda paso a paso | ✅ |
| 2.1.7 | Los juegos en idle dejan lugar por sí solos cuando inicias un juego y siguen siendo 32; sin 33 juegos tras una actualización | ✅ |
| 2.1.8 | Los logros se cuentan una sola vez durante una sesión; tiempo de juego y línea de estado siguen la vista abierta; la ventana clásica se redibuja sin tirones | ✅ |
| 2.1.9 | Catálogo de paquetes: cada paquete de Steam en la base de datos de la caché, al día gracias a la lista de cambios de Steam | ✅ |
| 2.2.0 | Registro de cambios: las versiones sin terminar están marcadas y se puede recuperar cualquier versión anterior | ✅ |
| 2.2.1 | Tabla en la pestaña Logros: biblioteca, paquetes gratis y todos los juegos de Steam, con lo que cuenta el perfil de Steam | ✅ |
| 2.2.2 | Control desde el celular: la lista de direcciones explica Cloudflare y si está configurado | ✅ |
| 2.2.3 | Control desde el celular: una tarjeta para casa y fuera, dirección fija y camino en uso | ✅ |
| 2.2.4 | App del celular: se abre directamente con la PC principal, lista de PC desactivable, camino de conexión visible | ✅ |
| 2.2.5 | Nuevo README: Insignias, ícono e imágenes | ✅ |
| 2.2.6 | App del celular: botón Ping con los milisegundos de ida y vuelta a la PC, novedades al tocar la versión de la app | ✅ |
| 2.2.7 | Ranuras compartidas: se pausa el juego más alejado de su objetivo, uno casi terminado ya no espera tras un reinicio | ✅ |
| 2.2.8 | Una sola ventana para el programa de PC, la de Qt; la ventana clásica y el programa Flutter para PC reciben una versión de despedida | ✅ |
| 2.2.9 | Un solo programa para la PC, parte 1: El programa Flutter ya no se compila | ✅ |
| 2.3.0 | Un solo programa para la PC, parte 2: Código fuente eliminado | ✅ |
| 2.3.1 | Un solo programa para la PC, parte 3: El resto se eliminó | ✅ |
| 2.3.2 | Un solo programa para la PC: el programa Flutter ya no está incluido, las aplicaciones móviles siguen | ✅ |
| 2.3.3 | Historial de pings: cada medición se guarda en la PC, en ambas direcciones, y se muestra en la app del celular | ✅ |
| 2.3.4 | Nuevas imágenes en el README: Un solo programa para la PC | ✅ |
| 2.3.5 | Actualizaciones bien visibles: botones en la barra de título, notificación de Windows con cuenta atrás y una tarjeta mientras la ventana no está | ✅ |
| 2.3.6 | Fallos del día a día: archivos en uso, juegos que Steam rechaza y el inicio de sesión del mercado | ✅ |
| 2.3.7 | Avisos directamente desde la app del celular, sin ntfy: al momento en Android, preparados para el iPhone | ✅ |
| 2.3.8 | Inventario guardado de forma permanente: contenido, precios, historial y, si quieres, todo el mercado de Steam | ✅ |
| 2.3.9 | La ventana ya no se congela al abrir el registro de cambios | ✅ |
| 2.4.0 | Historial de cada objeto del inventario: cuántos tenías, cuánto costaba y cuándo | ✅ |
| 2.4.1 | Solo quedan dos nombres: aplicación de escritorio y aplicación móvil | ✅ |
| 2.4.2 | La ventana ya no se congela al cargar el inventario; el mercado de Steam dice a qué espera | ✅ |
| 2.4.3 | Todos los ajustes de caché de la aplicación están ordenados en un solo lugar de los ajustes | ✅ |
| 2.4.4 | Si quieres, el historial de precios de todos los artículos del mercado de Steam, e intervalos de actualización separados para tus artículos y todo el mercado | ✅ |
| 2.4.5 | Los logros de un DLC que falta ya no frenan la sesión, y el programa muestra qué DLC contiene el resto y cuánto cuesta | ✅ |
| 2.4.6 | Free Packages busca los DLC gratis de cada juego y los añade justo después | ✅ |
| 2.4.7 | Free Packages vuelve a contar bien: ya no hay paquetes “sin cargar” que ya están en la lista | ✅ |
| 2.4.8 | App móvil: el registro como mini terminal | ✅ |
| 2.4.9 | Cazador de rankings: comparar solo juegos de pago, horas en directo en el iPhone | ✅ |
| 2.5.0 | App de Android: rehecha desde cero con el aspecto Pixel | ✅ |
| 2.5.1 | Corte de internet: los juegos siguen, después la aplicación compara con Steam y un panel en el celular muestra el resultado | ✅ |
| 2.5.2 | La app de Android se actualiza sola, justo al lado de las novedades; la app de iPhone avisa cuando hay una versión nueva | ✅ |
| 2.5.3 | Menos bloqueos: Free Packages, el inventario y las estadísticas ya no frenan la ventana | ✅ |
| 2.5.4 | Ritmo de desbloqueo según perfiles reales: varios perfiles, vista previa y perfil propio por juego, noches tranquilas | ✅ |
| 2.5.5 | Partidas de juegos que no son de Steam y copias más seguras de las partidas en el registro de Windows | ✅ |
| 2.5.6 | Inicio relámpago: la ventana se abre en cuanto está listo el resumen, las demás páginas llegan en un momento tranquilo | ✅ |
| 2.5.7 | Gestionar celulares: lista de todos los celulares vinculados, permisos para cada uno (solo ver, controlar, admin), desconectar uno solo | ✅ |
| 2.5.8 | Mensajería entre la PC y los celulares: chats individuales y de grupo, cifrados de extremo a extremo | ✅ |
| 2.5.9 | Conjuntos de logros con barras y objetivo propio; el desbloqueo manual omite lo inalcanzable | ✅ |
| 2.6.0 | Avisos a Discord, Telegram, Home Assistant o una dirección propia, cada uno con su selección de mensajes y un botón de prueba | ✅ |
| 2.6.1 | Una lista de seguimiento para artículos del mercado de Steam con alarma de precio en la PC y el celular | ✅ |
| 2.6.2 | Se acabó el fallo raro al abrir o cerrar la ventana | ✅ |
| 2.6.3 | App para iPhone: la mensajería funciona en la demo y avisa cuando el llavero está cerrado | ✅ |
| 2.6.4 | Muestra y avisa de juegos gratis en Epic, GOG y Prime Gaming, con fecha de fin y enlace a la tienda | ✅ |
| 2.6.5 | Cambiar tarjetas repetidas una por una con amigos | ✅ |
| 2.6.6 | Modo autodestrucción: toda la biblioteca a la vez | ✅ |
| 2.6.7 | Corregido: Títulos equivocados en los ajustes | ✅ |
| 2.6.8 | Resumen del año con una página de Steam Replay: los números de Steam junto a los de la app | ✅ |
| 2.6.9 | Corregido: Modo autodestrucción en Mac | ✅ |
| 2.7.0 | Corregido: Una sola entrada en la barra de tareas y el menú Inicio de Windows | ✅ |
| 2.7.1 | Corregido: El Setup ya no se rinde por un programa que ya ha terminado | ✅ |
| 2.7.2 | Vincular un celular desde cualquier lugar, con datos móviles y con una VPN activa | ✅ |
| 2.7.3 | El iPhone muestra su propio nombre y los decimales elegidos valen en todas partes | ✅ |
| 2.7.4 | El registro en el celular va en directo y es tan largo como quieras | ✅ |
| 2.7.5 | App de Android: volver a una versión anterior, y un nombre nuevo | ✅ |
| 2.7.6 | Tiempo de juego total con hasta 20 decimales, dividido hasta el attosegundo | ✅ |
| 2.7.7 | El resumen del año ya está también en el celular | ✅ |
| 2.7.8 | Una extensión del navegador muestra en las páginas de Steam cómo va un juego aquí | ✅ |
| 2.7.9 | La PC sigue activa mientras hace idle y puede irse a dormir cuando todo termina | ✅ |
| 2.8.0 | Un dado elige de tu propia biblioteca a qué juegas hoy | ✅ |
| 2.8.1 | Un calendario de lanzamientos muestra cuándo salen los juegos de tu lista de deseos | ✅ |
| 2.8.2 | App del celular: Android 7.0 vuelve a llegar a GitHub | ✅ |
| 2.8.3 | App del celular: El registro ya no se corta al cargar | ✅ |
| 2.8.4 | Cazador de rangos: cuentas atrás sencillas, un segundo objetivo y el total en días | ✅ |
| 2.8.5 | Marcar los cortes de internet, consultarlos después y ver todas las direcciones IP | ✅ |
| 2.8.6 | Alarma: cuánto falta, por qué y cómo arreglarlo | ✅ |
| 2.8.7 | App del celular: Los teléfonos Android muestran su modelo | ✅ |
| 2.8.8 | Un celular puede vincular otro celular | ✅ |
| 2.8.9 | Control desde el celular: todo en una página clara, con un solo código QR | ✅ |
| 2.9.0 | App para Android: demo sin PC, lista para Google Play | ✅ |
| 2.9.1 | Asistente de configuración: los ajustes más importantes, paso a paso | ✅ |
| 2.9.2 | Cazador de rangos: cada puesto siguiente, también muy por debajo del top 100 | ✅ |
| 2.9.3 | App del celular: los valores largos ya no aplastan el texto | ✅ |
| 2.9.4 | Lista de celulares: ¿de cuándo es la actualización de seguridad de Android? | ✅ |
| 2.9.5 | Mensajería: los mismos ajustes en todos los dispositivos | ✅ |
| 2.9.6 | Notificaciones: un mensaje en lugar de 29 y ajustes más ordenados | ✅ |
| 2.9.7 | Los mismos ajustes en todos los dispositivos, no solo en la mensajería | ✅ |
| 2.9.8 | Los ajustes del programa en el celular | ✅ |
| 2.9.9 | App del celular: la demo ya no se mezcla con tu PC de verdad | ✅ |
| 3.0.0 | Volver a consultar Steam Ladder con un toque, en el celular y en la PC | ✅ |
| 3.0.1 | Cazador de puestos: puestos y horas en una sola lista, tarjetas de números arriba | ✅ |
| 3.0.2 | Modo autodestrucción: los juegos instalados de verdad, y ningún celular puede iniciarlo | ✅ |
| 3.0.3 | Juegos gratuitos y de pago uno tras otro, y tú eliges la primera lista | ✅ |
| 3.0.4 | Todas las tarjetas pendientes de una sola vez, con un aviso cuando llega una | ✅ |
| 3.0.5 | Listas del mismo tamaño en todos los modos, y solo filas completas | ✅ |
| 3.0.6 | Un número para cada cambio y una página de ayuda y contacto | ✅ |
| 3.0.7 | Una pequeña fiesta cuando tu tiempo total de juego llega a una meta, en la PC y en el celular | ✅ |
| 3.0.8 | Calculadora para alcanzar a otros en la clasificación de horas de un juego | ✅ |
| 3.0.9 | Lo que cuesta el idle en electricidad | ✅ |
| 3.1.0 | Android: un widget para la pantalla de inicio | ✅ |
| 3.1.1 | Dile a tu PC qué hacer: comandos de voz en la app del celular | ✅ |
| 3.1.2 | Compara tu tiempo de juego con el de tus amigos de Steam | ✅ |
| 3.1.3 | iPhone: el widget alcanza a Android | ✅ |
| 3.1.4 | Las apps de Android y iPhone al mismo nivel | ✅ |
| 3.1.5 | Ajustes del celular reordenados, iguales en todas partes desde el principio | ✅ |
| 3.1.6 | Un botón Guardar en lugar de cambiarlo todo al instante | ✅ |
| 3.1.7 | El tiempo de juego se arma con bloques, en su propia página | ✅ |
| 3.1.8 | Avisos de seguridad revisados y fallos corregidos | ✅ |
| 3.1.9 | Correcciones para los planes de tiempo de juego y las apps móviles | ✅ |
| 3.2.0 | 100 % perdidos: juegos terminados que recibieron logros nuevos | ✅ |
| 3.2.1 | Compara tu tiempo de juego con amigos también en el celular | ✅ |
| 3.2.2 | Ocultar juegos sueltos en todas las listas | ✅ |
| 3.2.3 | Extensión del navegador: precio y precio más bajo en la tienda | ✅ |
| 3.2.4 | Novedades y notas del parche de tus propios juegos | ✅ |
| 3.2.5 | Vender todo el inventario a tu ritmo | ✅ |
| 3.2.6 | Compara tus logros con los de tus amigos de Steam | ✅ |
| 3.2.7 | Comprar las tarjetas que faltan en un solo paquete | ✅ |
| 3.2.8 | Correcciones para ventas, amigos, noticias y juegos ocultos | ✅ |
| 3.2.9 | Invisible para los amigos | ✅ |
| 3.3.0 | Precios pagados | ✅ |
| 3.3.1 | Vigilancia de tarjetas | ✅ |
| 3.3.2 | Correcciones para la vigilancia de tarjetas, la parada y el cambio de cuenta | ✅ |
| 3.3.3 | Precios deseados para tu lista de deseados | ✅ |
| 3.3.4 | Las partidas guardadas se copian solas | ✅ |
| 3.3.5 | Tu nivel de Steam y el camino más barato para subir | ✅ |
| 3.3.6 | Partidas guardadas más seguras, correcciones para los precios deseados y el nivel de Steam | ✅ |
| 3.3.7 | La comprobación de Steam nota cuando Steam cambia algo | ✅ |
| 3.3.8 | Las capturas se copian solas en tu propia carpeta | ✅ |
| 3.3.9 | Copias de capturas más seguras y una revisión de Steam más discreta | ✅ |
| 3.4.0 | Qué juegos pueden irse cuando una unidad está llena | ✅ |
| 3.4.1 | Un diario de lo que jugaste de verdad | ✅ |
| 3.4.2 | “Hacer espacio” y “Diario de juego” dicen lo mismo, y nada se va sin preguntar | ✅ |
| 3.4.3 | Una vitrina con tus logros más raros | ✅ |
| 3.4.4 | Acabar con la pila de la vergüenza | ✅ |
| 3.4.5 | “Vitrina de trofeos” se llena sin el modo de logros, y “Pila de la vergüenza” conoce tu ritmo real | ✅ |
| 3.4.6 | Las descargas de Steam de un vistazo | ✅ |
| 3.4.7 | Ver cuáles de tus juegos ya no se pueden comprar | ✅ |
| 3.4.8 | El idle siempre vuelve tras una descarga, y “Detener todo” llega a cada pregunta a Steam | ✅ |
| 3.4.9 | Ver qué DLC les faltan a tus juegos y cuánto cuestan | ✅ |
| 3.5.0 | Ver, cambiar y recuperar los parámetros de lanzamiento de todos tus juegos | ✅ |
| 3.5.1 | Los parámetros de lanzamiento quedan intactos, las contraseñas ocultas y no falta ningún DLC | ✅ |
| 3.5.2 | Cuántas personas juegan ahora mismo a tus juegos | ✅ |
| 3.5.3 | Ver las partidas de tu Steam Cloud y copiarlas a tu PC | ✅ |
| 3.5.4 | Steam Cloud se copia de verdad y el número de jugadores sabe qué es lo habitual | ✅ |
| 3.5.5 | Tus propias notas, valoraciones y estados para cada juego | ✅ |
| 3.5.6 | Tus juegos de otras tiendas, comparados con Steam | ✅ |
| 3.5.7 | Las notas nunca se sobrescriben y ningún lanzador pierde sus juegos | ✅ |
| 3.5.8 | Programas que empiezan y terminan con tus juegos | ✅ |
| 3.5.9 | Vigilar y guardar tus mods del Workshop | ✅ |
| 3.6.0 | Cada idioma es un archivo propio | ✅ |
| 3.6.1 | La letra que quieras: 60 incluidas y más de 1800 a un clic | ✅ |
| 3.6.2 | Los idiomas se quedan, los mods desconectados no se pierden y los programas arrancan siempre | ✅ |
| 3.6.3 | Cinco idiomas nuevos: indonesio, vietnamita, tailandés, bengalí y urdu | ✅ |
| 3.6.4 | Extensión del navegador: valores del mercado en las páginas de Steam | ✅ |
| 3.6.5 | Los idiomas y las fuentes dependen solo de sus carpetas | ✅ |
| 3.6.6 | El dado de fuentes: otra letra cada pocos minutos, horas, días, semanas o meses | ✅ |
| 3.6.7 | Una noche de juegos con tus amigos de Steam | ✅ |
| 3.6.8 | Las actualizaciones silenciosas conservan el acceso directo y un Setup fallido lo dice | ✅ |
| 3.6.9 | Tres dialectos: bávaro, bajo alemán y alemán de Suiza | ✅ |
| 3.7.0 | La noche de juegos conoce a los nuevos amigos, el navegador pregunta con calma, los sistemas en dialecto reciben alemán | ✅ |
| 3.7.1 | Toda la app del celular en tiempo real | ✅ |
| 3.7.2 | Los dos tiempos en el celular: para los juegos actuales y con todos los paquetes gratis | ✅ |
| 3.7.3 | El inicio de sesión en Steam con el celular vuelve a funcionar, con aviso antes de caducar | ✅ |
| 3.7.4 | Una nueva página principal en GitHub, legible de un vistazo | ✅ |
| 3.7.5 | El nivel de Steam y las tarjetas vuelven a encontrar tus insignias | ✅ |
| 3.7.6 | Cada lista llena la ventana, sea cual sea su tamaño | ✅ |
| 3.7.7 | La pantalla completa tiene una salida visible, y un segundo inicio no abre un segundo programa | ✅ |
| 3.7.8 | Un nuevo banner: un nudo sin fin de alambre de acero | ✅ |
| 3.7.9 | Las insignias de la página principal vuelven a estar ordenadas | ✅ |
| 3.8.0 | El banner ahora se mueve | ✅ |
| 3.8.1 | Los dialectos pasan de la portada a la wiki | ✅ |
| 3.8.2 | Nuevo idioma: español (Latinoamérica) | ✅ |
| 3.8.3 | Un paquete rechazado ya no frena a todos los demás paquetes gratuitos | ✅ |
| 3.8.4 | Tú eliges cuántos paquetes al azar se prueban después de un rechazo | ✅ |
| 3.8.5 | Vuelven doce detalles de la ventana antigua | ✅ |
| 3.8.6 | Nuevo idioma: portugués (Portugal) | ✅ |
| 3.8.7 | Nuevo idioma: malayo | ✅ |
| 3.8.8 | Nuevo idioma: checo | ✅ |
| 3.8.9 | Nuevo idioma: húngaro | ✅ |
| 3.9.0 | Nuevo idioma: rumano | ✅ |
| 3.9.1 | Nuevo idioma: sueco | ✅ |
| 3.9.2 | Nuevo idioma: griego | ✅ |
| 3.9.3 | Nuevo idioma: búlgaro | ✅ |
| 3.9.4 | La ventana sigue al alcance cuando se apagan y encienden los monitores | ✅ |
| 3.9.5 | Nuevo idioma: danés | ✅ |
| 3.9.6 | Nuevo idioma: finés | ✅ |
| 3.9.7 | Nuevo idioma: noruego bokmal | ✅ |
| 3.9.8 | Comprar las tarjetas que faltan: la PC lee los precios de todas las colecciones | ✅ |
| 3.9.9 | Una sola actividad en directo por PC en el iPhone | ✅ |
| 4.0.0 | Un nudo vivo en la vista general y un ícono nuevo | ✅ |
| 4.0.1 | Comprar las tarjetas que faltan: termina las colecciones empezadas y mira qué aporta a tu nivel de Steam | ✅ |
| 4.0.2 | La app del celular avisa de versiones nuevas | ✅ |
| 4.0.3 | Al girar el celular ya no se pierde nada | ✅ |
| 4.0.4 | 404: novedades no encontradas | ✅ |
| 4.0.5 | El programa ya no se congela | ✅ |
| 4.0.6 | Las demos se quedan fuera y tienen su propia casilla | ✅ |
| 4.0.7 | Steam Ladder: un interruptor para patrocinadores y la clasificación completa | ✅ |
| 4.0.8 | Nuevo idioma: croata | ✅ |
| 4.0.9 | Nuevo idioma: eslovaco | ✅ |
| 4.1.0 | Nuevo idioma: lituano | ✅ |
| 4.1.1 | Nuevo idioma: esloveno | ✅ |
| 4.1.2 | Nuevo idioma: letón | ✅ |
| 4.1.3 | Nuevo idioma: estonio | ✅ |
| 4.1.4 | Nuevo idioma: irlandés | ✅ |
