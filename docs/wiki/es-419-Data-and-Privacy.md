# Datos y privacidad

## ¿Dónde están mis datos?

Por defecto en **`Documentos/Steam Idle Automation`** – compartido por todas las versiones. *Ajustes → Carpeta de datos* permite cambiar a: junto al programa (portable), la carpeta de datos de apps del sistema o cualquier carpeta. Los archivos existentes se copian, no se borra nada.

## Archivos

| Archivo | Contenido |
|---|---|
| `config.json` | todos los ajustes |
| `done.json` / `achievements_done.json` | juegos terminados (para parar y continuar) |
| `claimed_free.json` | paquetes gratis reclamados y omitidos, contador de activaciones |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | cachés de datos de la tienda de Steam; `free_cache.json` y `appdetails_cache.json` se guardan legibles, una entrada por línea (0.9.5) |
| `steam_catalog.json` (1.1.9) | todas las cachés, en su propia carpeta (por defecto `<carpeta de datos>\cache`, se puede cambiar en los ajustes); nuevo en 1.1.9: `steam_catalog.json` = cada aplicación de Steam con su número de logros |
| `steam_cache.db` (1.3.1) | todas las cachés en un archivo SQLite en la carpeta de caché (catálogo, comprobación del perfil, búsqueda de Free Packages, detalles de la tienda, precios, etiquetas, tipos de licencia); las cachés JSON de arriba se adoptan una vez y luego se borran. *Ajustes → Gestión de cachés*: actualizar, borrar, exportar como JSON, solo memoria |
| `store_pictures.db` (2.1.4) | Imágenes de los juegos (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Lista de juegos, Familia de Steam, Lista de deseados, Inventario, Precios del mercado, Existencias del bot de intercambio, Últimas versiones de los mods |
| `ping_history` / `steam_cache.db` (2.3.3) | Historial de pings. Cuánto tardaron el celular y la PC en responderse. La app del celular lo muestra. Solo existe aquí: “Actualizar” no cambia nada y borrarlo es definitivo. |
| `net_history` / `steam_cache.db` (2.8.5) | Cortes de internet: inicio, fin, duración y resultado de la comparación con Steam. Solo existen aquí, así que borrarlos es definitivo. |
| `store_pictures.db` (1.7.4) | Imágenes de toda la tienda de Steam, solo si las activaste |
| `family.json` (1.6.9) | Familia de Steam: miembros, juegos compartidos, últimas partidas |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Registro de cambios, cargado desde GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Catálogo de paquetes: todos los paquetes de Steam: nombre, precio y contenido, también fuera de la tienda. Actualizar pregunta precios y cambios y no elimina nada. |
| `price_history` / `steam_cache.db` (2.3.8) | Historiales de precios: lo que costaban los artículos y lo que valía tu inventario. Actualizar los marca como antiguos y la próxima vez se pregunta de nuevo a Steam; no se pierde nada. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Historial del inventario: Cuántos tenías de cada objeto y cuándo, con precios. Solo existe aquí: “Actualizar” no cambia nada y borrarlo es definitivo. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Mercado de Steam: cada artículo del mercado de Steam con precio y ofertas. Actualizar recorre el mercado de nuevo y no borra nada. |
| `market_history.db` (2.4.4) | Historiales de precios del mercado: Lo que costaba antes cada artículo del mercado de Steam, en un archivo propio (market_history.db). Actualizar sigue cargando lo que falta. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Tu lista de amigos y las tarjetas de las personas con las que comparaste. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Tu lista de amigos y las horas de tus amigos en sus juegos, tal como Steam las muestra a todos. Los nombres y las horas de tus amigos van entonces de esta PC al celular, siempre por la línea cifrada. El celular no guarda nada. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Cuántos logros tienen tus amigos en sus juegos, tal como Steam los muestra a todos. Los nombres de tus amigos y sus logros van entonces de esta PC al celular, siempre por la línea cifrada. Steam muestra ambas cosas a todo el mundo de todos modos, y el celular no guarda nada. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Tus grupos guardados para la noche de juegos: un nombre y los SteamID de los amigos que lo forman, y quién estaba marcado la última vez. Lo que dice la tienda de un juego se guarda unas horas. Se queda en esta PC. Los nombres de tus amigos y qué juegos tienen van entonces de esta PC al celular, siempre por la línea cifrada. Steam muestra ambas cosas a todos de todos modos, y el celular no guarda nada. |
| `purchases.json` (3.3.0) | Tus compras en Steam: día, nombre, precio y número de la transacción, y qué juego elegiste para un nombre. Ningún dato de pago. Se queda en esta PC. |
| `card_watch.json` (3.3.1) | Por cada cuenta de Steam: cuándo se miró por última vez, qué juegos tenían tarjetas y cuáles detuviste a mano. Se queda en esta PC. |
| `wish_prices.json` (3.3.3) | Por cada cuenta de Steam: tus precios deseados, los precios más bajos de los juegos de tu lista y qué ofertas ya se avisaron. Se queda en esta PC. |
| `steam_level.json` (3.3.5) | Para cada cuenta de Steam: tu nivel, tus XP día a día y cuántas insignias tienes. Se queda en esta PC. |
| `steam_check.json` (3.3.7) | Qué pasó con cada pregunta a Steam, cuánto tardó la respuesta, cuándo estuvo bien por última vez y para qué cuenta de Steam. Nunca lo que dicen las respuestas. Se queda en esta PC. |
| `shot_guard.json` (3.3.8) | Qué capturas se copiaron, con qué nombres, y la carpeta de cada juego. Ninguna imagen. Se queda en esta PC. |
| `room_guard.json` (3.4.0) | Qué unidades se avisaron como casi llenas, y cuándo. Se queda en esta PC. |
| `play_diary.json` (3.4.1) | A qué juegos jugaste tú, desde cuándo y hasta cuándo. Se queda en esta PC; los celulares vinculados pueden verlo si no lo desactivas. |
| `trophies.json` (3.4.3) | Tus logros desbloqueados con su nombre y su rareza, una lista por cuenta de Steam. Se queda en esta PC; los celulares emparejados pueden verla mientras no lo desactives. |
| `shame_pile.json` (3.4.4) | Los estados que fijaste a mano y la altura de la pila cada día, por cuenta de Steam. Se queda en esta PC; los celulares vinculados pueden ver la pila si no lo desactivas. |
| `gone_games.json` (3.4.7) | Lo último que dijo la tienda de Steam sobre cada uno de tus juegos, desde cuándo falta un juego y los últimos cambios, por cuenta de Steam. Se queda en esta PC; los celulares vinculados pueden ver la lista si no lo desactivas. |
| `addons.json` (3.4.9) | Los DLC de tus juegos, sus últimos precios conocidos, cuáles tienes y cuáles son nuevos, por cuenta de Steam. Se queda en esta PC; los celulares vinculados pueden ver las listas salvo que lo desactives. |
| `launch_options.json` (3.5.0) | Los parámetros de lanzamiento de Steam tal como el programa los leyó por última vez, lo que espera a escribirse y los cambios del último año, por cuenta de Steam. La carpeta `launch_backups` de al lado guarda copias del archivo de Steam de antes de cada escritura. Ambos pueden contener contraseñas si pusiste alguna en un parámetro. Se quedan en esta PC. |
| `players_now.json` (3.5.2) | Cuántas personas jugaban a cada uno de tus juegos: el último número, el mejor de cada día, el máximo visto y los avisos correspondientes. A Steam solo se le pregunta por el número de un juego, nunca con tu cuenta. |
| `cloud_saves.json` (3.5.3) | Cuáles de tus juegos tienen archivos en Steam Cloud, cuántos y de qué tamaño, y cuáles se copiaron y cuándo. Las copias están en la carpeta que elegiste. El programa consulta la propia página de Steam con tu inicio de sesión web, y nadie más se entera. |
| `jotter.json` (3.5.5) | Lo que escribiste sobre cada juego, tu valoración, si está fijado y cuándo lo cambiaste por última vez. De las notas borradas solo queda la hora, para que una copia antigua no las devuelva. Nada de esto va a Steam ni a ningún otro lugar. |
| `other_shops.json` (3.5.6) | Los juegos de las otras tiendas tal como se leyeron la última vez: nombre, tienda, si está instalado, tus horas allí y las coincidencias ya avisadas. Sin carpetas ni datos de acceso. Nada de esto va a Steam, a las tiendas ni a ningún otro lugar. |
| `companions.json` (3.5.8) | Los programas que añadiste: nombre, archivo, opciones de inicio, carpeta, juegos y qué pasa al final, además del historial de inicios y cierres. Se queda en esta PC; los celulares solo reciben nombres y estados. |
| `mod_watch.json` (3.5.9) | Tus mods del Workshop: número, nombre, juego, tamaño, último cambio, desde cuándo desapareció uno y cuáles tienen copia. Se queda en esta PC; a Steam solo se le envían los números de los mods. Las copias están en la carpeta que elegiste. |
| `languages/` (3.6.0) | Idiomas descargados más tarde. El programa los carga desde GitHub. También puedes poner ahí tus propios archivos de idioma; las actualizaciones no los tocan (3.6.5). |
| `downloads.json` (3.4.6) | Qué juegos descargó Steam, con tamaño, duración y velocidad, durante un año si no eliges otra cosa. Se queda en esta PC; los celulares vinculados pueden verlo si no lo desactivas. |
| `friend_status.json` (3.2.9) | Tu estado de Steam anterior a la sesión, por cada cuenta de Steam, para que vuelva incluso tras un bloqueo. Se queda en esta PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | Tus insignias, sus tarjetas y lo que cuestan en el mercado las que faltan. |
| `game_news` / `steam_cache.db` (3.2.4) | títulos y primeras palabras de los últimos artículos sobre tus juegos. Si se vacía, se llena solo de nuevo; las marcas de lectura y las estrellas se conservan. |
| `market_watch.json` (2.6.1) | Lista de seguimiento / Alarma de precio |
| `own_games.json` (1.7.2) | tus propios juegos de los últimos minutos, para que el siguiente programa no los tome por otro dispositivo |
| `eta_stats.json` | lo que aprendió la estimación de tiempo |
| `window_python.json` | dónde estaba la ventana la última vez (monitor, posición, tamaño, maximizada/pantalla completa) |
| `first_seen.json` | cuándo apareció un juego por primera vez (protección de reembolso) |
| `own_prices.json` | tus precios propios (objetivo precio por hora) |
| `own_times.json` (1.6.4) | tus propios tiempos para terminar un juego |
| `rank_hunter.json` (1.9.5) | tiempo de juego total medido y la última respuesta de Steam Ladder; tu puesto en cada consulta (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | memoria del vigilante y de la alarma de ofertas |
| `release_calendar.json` (2.8.1) | fechas del calendario de lanzamientos, avisos ya dados, juegos silenciados |
| `news_marks.json` (3.2.4) | Novedades de tus juegos: qué publicaciones leíste, juegos con estrella y juegos ocultos |
| `perfect_games.json` (3.2.0) | juegos al 100 % con su número de logros, y cuáles lo perdieron |
| `free_live.json` (1.8.4) | hallazgos en directo y paquetes gratuitos que aún no han salido (lista de cambios de Steam) |
| `phone_push.json` (1.8.8) | mensajes push pendientes, contador de hoy y hora de la alarma de desconexión |
| `morning_report.json` (1.9.6) | Imagen de tu biblioteca para el informe de buenos días y el último informe |
| `messenger.json`, `messenger_post.json` (2.5.8) | Mensajería: claves y chats de esta PC, cifrados, y cartas selladas que aún esperan a su destinatario |
| `rgb_restore.json` (2.0.9) | La iluminación anterior de la PC, para poder restaurarla; solo existe mientras el programa la controla |
| `steam_login_profile/phone_login.json` (2.0.3) | Inicio de sesión en Steam con el celular: Guardar este inicio de sesión cifrado y renovarlo solo |
| `keys_redeemed.json` | claves activadas, **enmascaradas** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificado del control desde el celular |
| `steam_idle.log` (+ partes) | archivo de registro |
| `self_destruct_….log` (2.6.6) | Modo autodestrucción: registros de fallos, uno por ejecución |
| `self_destruct_backup/` (2.6.6) | Modo autodestrucción: copias de ajustes, listas y bases de datos de antes de los tres últimos inicios |
| `accounts/` (1.5.9) | listas y ajustes de las cuentas que no están en uso, una carpeta por cuenta, secretos cifrados; `steam_backup/` contiene las copias de los ajustes de Steam. El paquete de traslado solo incluye los datos de acceso de la cuenta en uso |
| `version_backups/`, `version_back_*.json` (2.2.0) | Volver a una versión anterior: Copiar ajustes y listas antes de volver atrás |
| `screenshots/` (1.6.3) | copias de las capturas borradas (`shots_backup_dir` cambia la carpeta). Los nombres de los elementos de Workshop se piden a Steam sin tu cuenta y se guardan en caché |
| `control_….json` (1.5.5) | cómo encuentra la línea de comandos el programa en marcha (puerto y clave de un solo uso, solo legible por ti, se borra al cerrar) |
| `savegames/`, `collections_backup/` | copias de seguridad, también las automáticas (3.3.4) |
| `location.json` (por usuario) | qué carpeta de datos está activa |

## Archivos legibles y ordenados (1.1.7)

Todos los archivos JSON se guardan legibles, una entrada por línea, ordenadas de la A a la Z y de 0 a infinito (AppID por valor: 9, 10, 100). Una entrada nueva, por ejemplo un juego recién comprobado, se coloca en su lugar en lugar de al final. Las listas cuyo orden importa (reglas de colecciones, resultados de búsqueda, historiales) conservan su orden. El archivo de registro no se modifica.

## Guardado seguro y recuperación (1.0.2)

- Cada archivo se escribe primero en un archivo temporal con nombre único, se comprueba y solo entonces se reemplaza. Un cierre inesperado, un corte de luz o un disco lleno dejan intacta la versión anterior.
- Antes de cada guardado se conserva la última versión buena como `<archivo>.bak` (una copia por archivo). Si un archivo está dañado al iniciar, el programa lo restaura automáticamente desde `.bak`, guarda el dañado como `<archivo>.corrupt` y te avisa.
- Si el guardado falla (disco lleno, sin permisos de escritura), verás un mensaje claro: nunca se muestra como guardado.

## Qué va adónde

- El programa habla **solo** con Steam (tienda, comunidad, Web API) y – si lo usas – con IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder y GitHub (búsqueda de actualizaciones).
- Si eliges push para las actualizaciones (1.8.5), también con ntfy.sh: ve tu dirección IP y la versión del programa. No recibe nada más del programa.
- Sin telemetría, sin cuenta con nosotros, sin nube.
- Control desde el celular: celular ↔ PC directamente, cifrado.
- Control remoto fuera de casa (2.1.6, solo si lo configuras): los mensajes sellados pasan por tu propia cuenta de Cloudflare. Cloudflare ve direcciones de internet, hora y tamaño, pero no el contenido.
- Internet y direcciones IP (2.8.5): Pregunta a Cloudflare desde qué dirección llega esta PC, solo cuando alguien mira el resumen en la PC o el celular. No se envía nada más.
- Notificaciones – directamente desde la app del celular (2.3.7): Los avisos son opcionales. La app pregunta ella misma a tu PC por novedades. Solo si pones una clave push de Apple en tu propio buzón de Cloudflare, ese buzón guarda la dirección push de este iPhone y Apple entrega un aviso breve y general, sin nombres de juegos. La app aparte ntfy es otra vía, con sus propias normas.
- Mensajería (2.5.8): Cada mensaje se sella en el dispositivo de quien lo envía y solo se abre en el del destinatario (HPKE con X25519 y AES-256, firmado con Ed25519). Ni Cloudflare ni, entre dos celulares, la PC de en medio pueden leerlo. La PC ve quién escribe a quién, cuándo y más o menos cuánto. Cloudflare solo ve que pasa algo.
- Los ajustes del programa en el celular (2.9.8): **Todavía solo en la PC:** tablas, inicios de sesión, botones, el diseño y algunas cosas que podrían dejarte fuera. Las contraseñas y claves nunca viajan, el celular solo ve si hay una guardada. El resto llegará poco a poco.
- Mensajería (2.9.5): Con los mismos ajustes en todos, los dispositivos que participan se comunican sus ajustes, sellados como cualquier mensaje. Ninguno participa sin un sí en el propio dispositivo. Quien participa también puede cambiar ajustes de los demás, por ejemplo cuándo se borran los mensajes antiguos.
- Avisos a Discord, Telegram, Home Assistant o una dirección propia (2.6.0, solo si los configuras): el mensaje va directamente desde tu PC. Discord y Telegram pueden leerlo y ven tu dirección IP. Los nombres de juegos se pueden omitir.
- Juegos gratis en Epic, GOG y Prime Gaming (2.6.4, se puede desactivar): la aplicación lee páginas públicas de Epic, GOG y Amazon, sin iniciar sesión y sin cookies. Las tiendas ven tu dirección IP; Epic y GOG reciben además las dos letras de tu país.
- Steam Replay (2.6.8, se puede desactivar): al abrir el resumen del año, la app pide tu Replay a Steam con tu sesión de Steam o tu clave Web API. La petición va solo a Steam y no se guarda nada de la respuesta.
- Cargar una fuente (3.6.1): solo cuando presionas “Cargar” el programa pide el archivo a Google (fonts.gstatic.com, y fonts.google.com si se ha mudado). Google ve entonces tu dirección IP y qué fuente es. Sin ese clic no se pregunta a nadie.

## Secretos

- **Contraseña de Steam:** nunca hace falta, nunca se guarda.
- **Todos los demás secretos** (clave API, emparejamiento del celular, clave de IA, clave de IsThereAnyDeal/SteamGridDB, inicio de sesión de Steam recordado): en `config.json`, cifrados con AES-256-GCM (`sia1:…`). La clave maestra está en la bóveda del sistema (Windows DPAPI, llavero de macOS, Secret Service de Linux) o, sin ella, en un archivo de clave que solo tú puedes leer (`master_key.json`). El registro oculta claves, cookies y códigos automáticamente.
- **PC o cuenta nueva (1.3.6):** *Ajustes → Cifrado y traslado → Crear paquete de traslado*, elige una contraseña, copia la carpeta de datos y el paquete, y luego *Importar paquete de traslado* en la nueva PC.
- No compartas `config.json` ni capturas de los ajustes.

## Borrarlo todo

Desinstala el programa y borra `Documentos/Steam Idle Automation` y la carpeta de la clave maestra: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (y la entrada del llavero `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Mirar dentro de steam_cache.db (1.3.1)

`steam_cache.db` es un archivo SQLite normal que cualquier visor de SQLite puede abrir. El gratuito [DB Browser for SQLite](https://sqlitebrowser.org) funciona bien:

1. Instala DB Browser for SQLite y elige *Archivo → Abrir base de datos de solo lectura…*, luego `steam_cache.db` en tu carpeta de caché (*Ajustes → Carpeta de caché → Abrir*). Solo lectura es seguro mientras la app funciona.
2. Pestaña *Hoja de datos*, tabla `docs`: `doc` es la caché (por ejemplo `steam_catalog`), `key` la entrada (a menudo un AppID), `value` la entrada en JSON. Escribe en la fila de filtro sobre una columna para buscar, por ejemplo `steam_catalog` bajo `doc` y `620` bajo `key`.
3. La tabla `doc_info` muestra cuándo cambió por última vez cada caché, la tabla `meta` la versión del formato y la hora de la última actualización de cada caché.
4. La pestaña *Ejecutar SQL* responde preguntas, por ejemplo `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. ¿Prefieres un archivo sencillo? *Ajustes → Gestión de cachés → Exportar como JSON* escribe la caché elegida en `<carpeta de caché>\export\<caché>.json`. No edites la base de datos mientras la app funciona.
