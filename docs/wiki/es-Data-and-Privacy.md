# Datos y privacidad

## ¿Dónde están mis datos?

Por defecto en **`Documentos/Steam Idle Automation`** – compartido por todas las versiones. *Ajustes → Carpeta de datos* permite cambiar a: junto al programa (portable), la carpeta de datos de apps del sistema o cualquier carpeta. Los archivos existentes se copian, no se borra nada.

## Archivos

| Archivo | Contenido |
|---|---|
| `config.json` | todos los ajustes |
| `done.json` / `achievements_done.json` | juegos terminados (para parar y continuar) |
| `claimed_free.json` | paquetes gratis reclamados y omitidos, contador de activaciones |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | cachés de datos de la tienda de Steam; `free_cache.json` y `appdetails_cache.json` se guardan legibles, una entrada por línea (3.3.8) |
| `steam_catalog.json` (3.6.2) | todas las cachés, en su propia carpeta (por defecto `<carpeta de datos>\cache`, se puede cambiar en los ajustes); nuevo en 3.6.2: `steam_catalog.json` = cada aplicación de Steam con su número de logros |
| `steam_cache.db` (3.7.4) | todas las cachés en un archivo SQLite en la carpeta de caché (catálogo, comprobación del perfil, búsqueda de Free Packages, detalles de la tienda, precios, etiquetas, tipos de licencia); las cachés JSON de arriba se adoptan una vez y luego se borran. *Ajustes → Gestión de cachés*: actualizar, borrar, exportar como JSON, solo memoria |
| `store_pictures.db` (4.5.7) | Imágenes de los juegos (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (4.5.7) | Lista de juegos, Familia de Steam, Lista de deseados, Inventario, Precios del mercado, Existencias del bot de intercambio, Últimas versiones de los mods |
| `ping_history` / `steam_cache.db` (4.7.2) | Historial de pings. Cuánto tardaron el móvil y el PC en responderse. La app del móvil lo muestra. Solo existe aquí: «Actualizar» no cambia nada y borrarlo es definitivo. |
| `net_history` / `steam_cache.db` (5.2.3) | Cortes de internet: inicio, fin, duración y resultado de la comparación con Steam. Solo existen aquí, así que borrarlos es definitivo. |
| `store_pictures.db` (4.1.7) | Imágenes de toda la tienda de Steam, solo si las activaste |
| `family.json` (4.1.2) | Familia de Steam: miembros, juegos compartidos, últimas partidas |
| `changelog_cache` / `steam_cache.db` (4.5.6) | Registro de cambios, cargado desde GitHub |
| `steam_packages` / `steam_cache.db` (4.6.2) | Catálogo de paquetes: todos los paquetes de Steam: nombre, precio y contenido, también fuera de la tienda. Actualizar pregunta precios y cambios y no elimina nada. |
| `price_history` / `steam_cache.db` (4.7.6) | Historiales de precios: lo que costaban los artículos y lo que valía tu inventario. Actualizar los marca como antiguos y la próxima vez se pregunta de nuevo a Steam; no se pierde nada. |
| `inventory_log` / `steam_cache.db` (4.7.8) | Historial del inventario: Cuántos tenías de cada objeto y cuándo, con precios. Solo existe aquí: «Actualizar» no cambia nada y borrarlo es definitivo. |
| `market_catalog` / `steam_cache.db` (4.7.6) | Mercado de Steam: cada artículo del mercado de Steam con precio y ofertas. Actualizar recorre el mercado de nuevo y no borra nada. |
| `market_history.db` (4.8.2) | Historiales de precios del mercado: Lo que costaba antes cada artículo del mercado de Steam, en un archivo propio (market_history.db). Actualizar sigue cargando lo que falta. |
| `card_swaps` / `steam_cache.db` (5.0.3) | Tu lista de amigos y los cromos de las personas con las que has comparado. |
| `market_watch.json` (4.9.9) | Lista de seguimiento / Alarma de precio |
| `own_games.json` (4.1.5) | tus propios juegos de los últimos minutos, para que el siguiente programa no los tome por otro dispositivo |
| `eta_stats.json` | lo que ha aprendido la estimación de tiempo |
| `window_python.json` | dónde estaba la ventana la última vez (monitor, posición, tamaño, maximizada/pantalla completa) |
| `first_seen.json` | cuándo apareció un juego por primera vez (protección de reembolso) |
| `own_prices.json` | tus precios propios (objetivo precio por hora) |
| `own_times.json` (4.0.7) | tus propios tiempos para terminar un juego |
| `rank_hunter.json` (4.3.8) | tiempo de juego total medido y la última respuesta de Steam Ladder |
| `free_watch.json`, `wishlist_alerts.json` | memoria del vigilante y de la alarma de ofertas |
| `release_calendar.json` (5.1.9) | fechas del calendario de lanzamientos, avisos ya dados, juegos silenciados |
| `free_live.json` (4.2.7) | hallazgos en directo y paquetes gratuitos que aún no han salido (lista de cambios de Steam) |
| `phone_push.json` (4.3.1) | mensajes push pendientes, contador de hoy y hora de la alarma de desconexión |
| `morning_report.json` (4.3.9) | Imagen de tu biblioteca para el informe de buenos días y el último informe |
| `messenger.json`, `messenger_post.json` (4.9.6) | Mensajería: claves y chats de este PC, cifrados, y cartas selladas que aún esperan a su destinatario |
| `rgb_restore.json` (4.5.2) | La iluminación anterior del PC, para poder restaurarla; solo existe mientras el programa la controla |
| `steam_login_profile/phone_login.json` (4.4.6) | Inicio de sesión en Steam con el móvil: Guardar este inicio de sesión cifrado y renovarlo solo |
| `keys_redeemed.json` | claves activadas, **enmascaradas** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificado del mando móvil |
| `steam_idle.log` (+ partes) | archivo de registro |
| `self_destruct_….log` (5.0.4) | Modo autodestrucción: registros de fallos, uno por ejecución |
| `self_destruct_backup/` (5.0.4) | Modo autodestrucción: copias de ajustes, listas y bases de datos de antes de los tres últimos inicios |
| `accounts/` (4.0.2) | listas y ajustes de las cuentas que no están en uso, una carpeta por cuenta, secretos cifrados; `steam_backup/` contiene las copias de los ajustes de Steam. El paquete de traslado solo incluye los datos de acceso de la cuenta en uso |
| `version_backups/`, `version_back_*.json` (4.6.3) | Volver a una versión anterior: Copiar ajustes y listas antes de volver atrás |
| `screenshots/` (4.0.6) | copias de las capturas borradas (`shots_backup_dir` cambia la carpeta). Los nombres de los elementos de Workshop se piden a Steam sin tu cuenta y se guardan en caché |
| `control_….json` (3.9.8) | cómo encuentra la línea de comandos el programa en marcha (puerto y clave de un solo uso, solo legible por ti, se borra al cerrar) |
| `savegames/`, `collections_backup/` | copias de seguridad |
| `location.json` (por usuario) | qué carpeta de datos está activa |

## Archivos legibles y ordenados (3.6.0)

Todos los archivos JSON se guardan legibles, una entrada por línea, ordenadas de la A a la Z y de 0 a infinito (AppID por valor: 9, 10, 100). Una entrada nueva, por ejemplo un juego recién comprobado, se coloca en su sitio en lugar de al final. Las listas cuyo orden importa (reglas de colecciones, resultados de búsqueda, historiales) conservan su orden. El archivo de registro no se modifica.

## Guardado seguro y recuperación (3.4.5)

- Cada archivo se escribe primero en un archivo temporal con nombre único, se comprueba y solo entonces se reemplaza. Un cierre inesperado, un corte de luz o un disco lleno dejan intacta la versión anterior.
- Antes de cada guardado se conserva la última versión buena como `<archivo>.bak` (una copia por archivo). Si un archivo está dañado al iniciar, el programa lo restaura automáticamente desde `.bak`, guarda el dañado como `<archivo>.corrupt` y te avisa.
- Si el guardado falla (disco lleno, sin permisos de escritura), verás un mensaje claro: nunca se muestra como guardado.

## Qué va adónde

- El programa habla **solo** con Steam (tienda, comunidad, Web API) y – si lo usas – con IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder y GitHub (búsqueda de actualizaciones).
- Si eliges push para las actualizaciones (4.2.8), también con ntfy.sh: ve tu dirección IP y la versión del programa. No recibe nada más del programa.
- Sin telemetría, sin cuenta con nosotros, sin nube.
- Mando móvil: móvil ↔ PC directamente, cifrado.
- Control remoto fuera de casa (4.5.9, solo si lo configuras): los mensajes sellados pasan por tu propia cuenta de Cloudflare. Cloudflare ve direcciones de internet, hora y tamaño, pero no el contenido.
- Internet y direcciones IP (5.2.3): Pregunta a Cloudflare desde qué dirección llega este PC, solo cuando alguien mira el resumen en el PC o el móvil. No se envía nada más.
- Notificaciones – directamente desde la app del móvil (4.7.5): Los avisos son opcionales. La app pregunta ella misma a tu PC por novedades. Solo si pones una clave push de Apple en tu propio buzón de Cloudflare, ese buzón guarda la dirección push de este iPhone y Apple entrega un aviso breve y general, sin nombres de juegos. La app aparte ntfy es otra vía, con sus propias normas.
- Mensajería (4.9.6): Cada mensaje se sella en el dispositivo de quien lo envía y solo se abre en el del destinatario (HPKE con X25519 y AES-256, firmado con Ed25519). Ni Cloudflare ni, entre dos móviles, el PC de en medio pueden leerlo. El PC ve quién escribe a quién, cuándo y más o menos cuánto. Cloudflare solo ve que pasa algo.
- Avisos a Discord, Telegram, Home Assistant o una dirección propia (4.9.8, solo si los configuras): el mensaje va directamente desde tu PC. Discord y Telegram pueden leerlo y ven tu dirección IP. Los nombres de juegos se pueden omitir.
- Juegos gratis en Epic, GOG y Prime Gaming (5.0.2, se puede desactivar): la aplicación lee páginas públicas de Epic, GOG y Amazon, sin iniciar sesión y sin cookies. Las tiendas ven tu dirección IP; Epic y GOG reciben además las dos letras de tu país.
- Steam Replay (5.0.6, se puede desactivar): al abrir el resumen del año, la app pide tu Replay a Steam con tu sesión de Steam o tu clave Web API. La petición va solo a Steam y no se guarda nada de la respuesta.

## Secretos

- **Contraseña de Steam:** nunca hace falta, nunca se guarda.
- **Todos los demás secretos** (clave API, emparejamiento del móvil, clave de IA, clave de IsThereAnyDeal/SteamGridDB, inicio de sesión de Steam recordado): en `config.json`, cifrados con AES-256-GCM (`sia1:…`). La clave maestra está en la bóveda del sistema (Windows DPAPI, llavero de macOS, Secret Service de Linux) o, sin ella, en un archivo de clave que solo tú puedes leer (`master_key.json`). El registro oculta claves, cookies y códigos automáticamente.
- **PC o cuenta nuevos (3.7.9):** *Ajustes → Cifrado y traslado → Crear paquete de traslado*, elige una contraseña, copia la carpeta de datos y el paquete, y luego *Importar paquete de traslado* en el nuevo PC.
- No compartas `config.json` ni capturas de los ajustes.

## Borrarlo todo

Desinstala el programa y borra `Documentos/Steam Idle Automation` y la carpeta de la clave maestra: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (y la entrada del llavero `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Mirar dentro de steam_cache.db (3.7.4)

`steam_cache.db` es un archivo SQLite normal que cualquier visor de SQLite puede abrir. El gratuito [DB Browser for SQLite](https://sqlitebrowser.org) funciona bien:

1. Instala DB Browser for SQLite y elige *Archivo → Abrir base de datos de solo lectura…*, luego `steam_cache.db` en tu carpeta de caché (*Ajustes → Carpeta de caché → Abrir*). Solo lectura es seguro mientras la app funciona.
2. Pestaña *Hoja de datos*, tabla `docs`: `doc` es la caché (por ejemplo `steam_catalog`), `key` la entrada (a menudo un AppID), `value` la entrada en JSON. Escribe en la fila de filtro sobre una columna para buscar, por ejemplo `steam_catalog` bajo `doc` y `620` bajo `key`.
3. La tabla `doc_info` muestra cuándo cambió por última vez cada caché, la tabla `meta` la versión del formato y la hora de la última actualización de cada caché.
4. La pestaña *Ejecutar SQL* responde preguntas, por ejemplo `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. ¿Prefieres un archivo sencillo? *Ajustes → Gestión de cachés → Exportar como JSON* escribe la caché elegida en `<carpeta de caché>\export\<caché>.json`. No edites la base de datos mientras la app funciona.
