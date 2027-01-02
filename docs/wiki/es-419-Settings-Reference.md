# Referencia de ajustes

Todos los ajustes se guardan en `config.json` en la carpeta de datos. El nombre en `code` es la clave del archivo.

En una pantalla ancha la página de Ajustes muestra sus grupos en hasta tres columnas: Python desde unos 2100 px de ancho de ventana (dos desde 1300 px). Las ventanas más estrechas mantienen una columna.

## General
| Clave | Predeterminada | Significado |
|---|---|---|
| `api_key` | vacío | clave de Steam Web API (opcional, 32 caracteres) |
| `steam_id` | auto | tu SteamID64 de 17 dígitos |
| `language` | auto | idioma del programa: vacío = idioma del sistema (si no, inglés), o uno de `en` `de` `fr` `es` `it` `pt-BR` `nl` `pl` `ru` `uk` `tr` `ja` `zh-CN` `zh-TW` `ko` `ar` `hi` `id` `vi` `th` `bn` `ur` `es-419` `pt-PT` `ms` `cs` `hu` `ro` `sv` `el` `bg` `da` `fi` `nb` `hr` `sk` `lt` `sl` `lv` `et` `ga`; se aplica tras reiniciar (1.4.0) |
| `language_autofetch` | sí | Descargar automáticamente los idiomas que faltan. El idioma elegido, uno anticuado tras una actualización y el de un teléfono que lo pida. Desactivado: solo cuando tú lo digas. (3.6.0) |
| `setup_show` | `first` | Mostrar el asistente de configuración: `first` (Solo la primera vez), `always` (En cada inicio), `never` (Nunca). Recorre paso a paso los ajustes más importantes. Nunca se abre solo al arrancar con la computadora ni tras una actualización. (2.9.1) |
| `steam_path` | auto | Carpeta de Steam |
| `steam_library` | `steamclient` | `steamclient` = el `steamclient64.dll` de Steam (recomendado); `game` = depuración: el `steam_api64.dll` de un juego, si no el de Steam. El antiguo `auto` pasa a `steamclient` |
| `check_updates` | sí | `update_mode` = `off`: Buscar versiones nuevas de todos modos y solo avisarme |
| `update_mode` | `load` | Actualizaciones automáticas: `off` = Desactivadas, `load` = Solo descargar y avisarme cuando la actualización esté lista (recomendado), `auto` = Instalar por sí solo, los juegos en marcha siguen (1.7.7) |
| `update_check_start` / `update_check_plan` | true / `every` | Buscar actualizaciones al iniciar el programa / Mientras está en marcha, buscar actualizaciones: `every` = Una y otra vez cada cierto tiempo (recomendado), `push` = En cuanto salga una versión (push) (1.7.7, 1.8.5) |
| `update_check_every` / `update_check_unit` | 6 / `hours` | Buscar cada (1–999) / Unidad: `minutes` = minutos, `hours` = horas, `days` = días, `weeks` = semanas, `months` = meses (30 días) (1.7.7) |
| `update_push_rest_hours` / `update_push_spread_seconds` | 24 / 30 | Push: por seguridad, buscar igualmente cada (horas) / Push: tras el mensaje, esperar un tiempo aleatorio de hasta (segundos) (1.8.5) |
| `update_install_when` / `update_quiet_minutes` | `unused` / 5 | Buen momento: `unused` = Cuando lleve un rato sin usar este programa (recomendado), `away` = Cuando no haya nadie en la PC (sin mouse ni teclado), `no_games` = Cuando no haya ningún juego en marcha aquí, `start` = Solo justo después de iniciar el programa, `now` = Enseguida, en cuanto se haya descargado / Esperar este tiempo sin uso (minutos) (1.7.7) |
| `update_hours_on` / `update_hours_from` / `update_hours_to` | false / 2 / 7 | Instalar solo a ciertas horas del día / Desde (hora, 0 a 23) / Hasta (hora, 0 a 23) (1.7.7) |
| `update_countdown_seconds` / `update_later_hours` / `update_tell_after` | 30 / 4 / true | Avisar con esta antelación (segundos, 0 = nunca) / “Más tarde” significa: de nuevo tras (horas) / Decirme después qué se instaló (1.7.7) |
| `qt_update_note` | `system` | Mostrar los avisos de actualización: `system` = Como notificación de Windows, `window` = En la ventana del programa, `both` = Ambos. Si Windows se guarda la notificación (desactivada, sesión de concentración), aparece en la ventana. (2.3.5) |
| `qt_title_update` / `qt_title_log` | true / true | Botón de actualización en la barra de título / Botón de novedades en la barra de título (2.3.5) |
| `qt_title_click` | `now` | Clic en “Actualizar a v…”: `now` = Actualiza enseguida, `window` = Muestra primero las novedades (2.3.5) |
| `qt_update_card` | true | Pequeña tarjeta mientras la ventana no está por una actualización. Avisa de que hay una actualización en curso. No aparece si la ventana estaba oculta o minimizada. (2.3.5) |
| `update_min_age_hours` / `update_min_gap_hours` | 0 / 0 | Instalar solo versiones publicadas hace al menos (horas) / Dejar al menos este tiempo entre dos actualizaciones automáticas (horas) (1.7.7) |
| `update_unfinished` | `previous` | Si la última versión aún se está creando: `previous` = Tomar la última versión terminada (recomendado), `wait` = Esperar a la última versión, `early` = Tomarla en cuanto esté el archivo para esta PC (1.7.1) |
| `update_pending_minutes` | 15 | Mientras se crea una versión, volver a mirar cada (minutos) (1.7.1) |
| `update_log_language` / `update_log_others` / `update_log_tests` | "" / false / false | Idioma del registro de cambios ("" = Igual que el programa) / Registro: mostrar también la aplicación móvil / Registro: mostrar también las líneas sobre pruebas nuevas (1.7.1) |
| `update_back_updates` | "stay" | Actualizaciones automáticas tras volver atrás: `stay` = Desactivadas, pero avisar de versiones nuevas / `quiet` = Desactivadas y sin buscar versiones nuevas / `keep` = Dejarlas como están (puede volver a subir enseguida) (2.2.0) |
| `update_back_backup` / `update_back_keep` | true / 5 | Copiar ajustes y listas antes de volver atrás / Cuántas de estas copias guardar, 1–50 (2.2.0) |
| `setup_live_update` / `setup_live_wait_minutes` | true / 10 | Un Setup iniciado por ti puede actualizar el programa mientras funciona: los juegos siguen y el programa se reinicia solo. Desactivado: el Setup pregunta y cierra primero el programa, como antes. Entonces los juegos se detienen. / Esperar al Setup como máximo (minutos), 1–60 (1.7.3) |
| `autostart` | desactivado | iniciar con la PC (una entrada de inicio de sesión por edición) |
| `autostart_resume` | sí | tras un reinicio, continuar los modos que estaban en marcha |
| `autostart_minimized` | sí | iniciar minimizado al arrancar con la PC |
| `autostart_delay` | 60 | segundos de espera tras iniciar sesión antes de continuar (0–900); también espera a Steam |
| `start_order` | `staged` | `staged` = primero ventana y resumen, el resto uno a uno, `together` = todo a la vez (2.0.4) |
| `start_wait_seconds` | `3` | `staged`: segundos de espera cuando ya está el resumen (0–120) |
| `start_pause_seconds` | `2` | `staged`: segundos entre dos partes (0–60) |
| `start_limit_seconds` | `90` | `staged`: seguir sin el resumen tras estos segundos (10–600) |
| `start_pages` | `quiet` | Páginas detrás del resumen: `quiet` = Prepararlas en un momento tranquilo tras el inicio (recomendado) · `needed` = Solo cuando las abro (ahorra memoria) · `together` = Todas antes de que aparezca la ventana (2.5.6) |
| `start_pages_seconds` | `1` | `quiet`: Reposo del mouse antes de la página siguiente (segundos) (0–30) (2.5.6) |
| `close_action` | preguntar | qué hace la X de la ventana: `ask` (preguntar), `tray` (seguir junto al reloj) o `quit` (salir) |
| `minimize_to_tray` | desactivado | el botón Minimizar también oculta la ventana junto al reloj |
| `tray_always` | sí | Mostrar siempre el ícono junto al reloj mientras el programa esté abierto (1.8.7) |
| `tray_keep_shown` | sí | Mantener el ícono activado en la configuración de la barra de tareas (2.7.0) |
| `remember_window` | sí | volver a abrir en el mismo monitor, lugar y tamaño, maximizada/pantalla completa como la última vez |
| `stop_all_buttons` | `both` | Botones en la ventana (1.9.7): `both` = Ambos (recomendado) / `stop` = Solo “Detener todo” / `quit` = Solo “Detener todo y salir” / `none` = Ninguno (siguen en el menú junto al reloj) |
| `stop_all_hold` | `manual` | Inicios automáticos después: `manual` = Descansan hasta que inicie algo (recomendado) / `minutes` = Descansan un tiempo fijo / `none` = Permitidos enseguida (un horario puede reiniciar) |
| `stop_all_hold_minutes` | 60 | Minutos de descanso |
| `stop_all_parts` | `playtime, achievements, free, cards, tools, events, pictures, scans` | Qué detiene “Detener todo”: `playtime` = Tiempo de juego / `achievements` = Logros / `free` = Free Packages / `cards` = Tarjetas / `tools` = Mercado, claves y limpieza de licencias / `events` = Asistente de eventos / `pictures` = Carga de imágenes de la tienda / `scans` = Búsquedas (catálogo, lista gratis, precios, deseados) |
| `stop_all_ask` | `never` | Preguntar antes de detener: `never` = Nunca, basta un clic (recomendado) / `running` = Solo si hay algo en marcha / `always` = Siempre |
| `stop_quit_ask` | `never` | Preguntar antes de detener y salir: `never` = Nunca, basta un clic (recomendado) / `running` = Solo si hay algo en marcha / `always` = Siempre |
| `stop_quit_wait_seconds` | 15 | Segundos para que los juegos se cierren bien |
| `stop_quit_resume` | sí | El próximo inicio automático continúa lo que estaba en marcha |
| `stop_quit_server` | sí | Cerrar también un modo servidor en segundo plano |
| `ui_window` | `qt` | Python (1.5.8 a 2.2.7): qué ventana se abría. Sin efecto desde 2.2.8, solo existe la ventana Qt |
| `qt_design`, `qt_theme`, `qt_accent`, `qt_glow*` | `fluent`, `auto`, `#66c0f4`, `window` | Python (1.5.8): diseño, colores propios y luz giratoria (lugar, estilo, colores, velocidad, ancho …) |
| `rgb_sync` (2.0.9) | desactivado | Python: Sincronizar la iluminación de la PC con la aplicación. Experimental: aún no se ha probado con dispositivos RGB reales. Te funcione o no, cuéntanoslo en un reporte (issue) de GitHub. |
| `rgb_source` | `auto` | Conexión: `auto` = Automático: OpenRGB y, si no, Windows, `openrgb` = Solo OpenRGB, `windows` = Solo la iluminación dinámica de Windows |
| `rgb_host` / `rgb_port` | `127.0.0.1` / 6742 | Dirección del servidor OpenRGB / Puerto del servidor OpenRGB |
| `rgb_effect` | `app` | Efecto: `app` = Como en la ventana, `loop`, `comet`, `pulse`, `static` |
| `rgb_colors` | `app` | Colores: `app` = Como en la ventana, `design`, `accent`, `rainbow` |
| `rgb_spread` | `device` | Cómo se reparte la luz: `device` = Cada dispositivo muestra una vuelta completa, `chain` = Una luz recorre todos los dispositivos, `same` = Todas las lámparas del mismo color |
| `rgb_when` | `always` | Cuándo se ilumina la PC: `always` = Siempre, `window` = Solo mientras esta ventana está delante, `games` = Solo mientras hay juegos en marcha |
| `rgb_brightness` | 100 | Brillo (por ciento), 5–100 |
| `rgb_seconds` / `rgb_fps` | 0 / 30 | Segundos por vuelta (0 = como en la ventana) / Imágenes por segundo (30 recomendado) |
| `rgb_reverse` / `rgb_restore` | no / sí | Girar al revés / Restaurar después la iluminación anterior |
| `rgb_skip` | [] | Dispositivos que participan: ✗ |
| `qt_smooth_scroll`, `qt_scroll_*`, `qt_row_height`, `qt_font_scale` | true, `row`, 30, 100 | Python (1.5.8): desplazamiento suave, parada en filas completas, filas por paso de rueda, altura de fila, tamaño del texto |
| `qt_font` | `""` | Fuentes – Fuente del texto (3.6.1) |
| `qt_font_title` | `""` | Fuentes – Fuente de los títulos (3.6.1) |
| `qt_font_list` | `""` | Fuentes – Fuente de las listas (3.6.1) |
| `qt_font_mono` | `""` | Fuentes – Fuente del código y las cifras (3.6.1) |
| `font_folders` | `[]` | Fuentes – Carpetas propias (3.6.1) |
| `font_web` | sí | Fuentes – Mostrar fuentes libres para cargar (3.6.1) |
| `font_shuffle` | `false` | Fuentes – Cambiar la fuente al azar (3.6.6) |
| `font_shuffle_every` | `1` | Fuentes – Cambiar cada (3.6.6) |
| `font_shuffle_unit` | `"days"` | Fuentes – Unidad (3.6.6) |
| `font_shuffle_from` | `"program"` | Fuentes – Entre qué fuentes (3.6.6) |
| `font_shuffle_parts` | `"one"` | Fuentes – Qué cambia (3.6.6) |
| `font_shuffle_kinds` | `sans, serif, display, hand, mono, other` | Fuentes – Qué tipos (3.6.6) |
| `font_shuffle_start` | `false` | Fuentes – También en cada inicio del programa (3.6.6) |
| `font_shuffle_fair` | `true` | Fuentes – Ninguna dos veces hasta que hayan salido todas (3.6.6) |
| `font_shuffle_tell` | `true` | Fuentes – Decir brevemente qué fuente es ahora (3.6.6) |
| `font_favourites` | `[]` | Fuentes – Favoritas (3.6.6) |
| `font_sample` | `""` | Fuentes – Tu texto de prueba (3.6.6) |
| `font_sample_size` | `22` | Fuentes – Tu texto de prueba (px) (3.6.6) |
| `font_sample_list` | `false` | Fuentes – También en la lista (3.6.6) |
| `qt_list_zoom`, `qt_ui_zoom`, `qt_nav_open` | 115, 100, true | Python (1.7.9): zoom de las listas y de toda la ventana en por ciento, menú con sus nombres |
| `qt_zoom_snap` | `true` | Los pasos de zoom encajan en filas completas (recomendado) (3.0.5) |
| `qt_zoom_rows` | `1` | Filas más o menos por paso de zoom (1 recomendado), 1–5 (3.0.5) |
| `review_top` | 8 | Resumen del año: Juegos en la lista de tareas (3–12) (Python, 1.9.8) |
| `review_ach_runs` | sí | Resumen del año: Contar las sesiones que solo desbloquean logros (Python, 1.9.8) |
| `review_names` | sí | Resumen del año: Mostrar los nombres de los juegos (también en las imágenes guardadas) (Python, 1.9.8) |
| `review_humor` | sí | Resumen del año: Carta con un guiño (Python, 1.9.8) |
| `review_animate` | sí | Resumen del año: Páginas y sello con movimiento (Python, 1.9.8) |
| `review_remind` | sí | Resumen del año: Recordarlo en torno a Año Nuevo (Python, 1.9.8) |
| `review_steam` | sí | Resumen del año: Página con los números de Steam Replay. Pide tu Replay a Steam cuando abres el resumen del año. No se guarda nada. (2.6.8) |
| `review_steam_compare` | sí | Resumen del año: Mostrar al lado los números de la app (2.6.8) |
| `review_steam_months` | sí | Resumen del año: Horas por mes, contadas por Steam (2.6.8) |
| `review_steam_top` | 5 | Resumen del año: Juegos más jugados, contados por Steam (0–10) (2.6.8) |
| `review_steam_open` | `browser` | Resumen del año: Abrir la página de Steam: `browser` = en el navegador, `steam` = en Steam (2.6.8) |
| `qt_scroll_style` / `qt_row_cache` | `direct` / sí | Python: Sensación del deslizamiento: `direct` = Empieza al instante, termina suave (recomendado), `soft` = Empieza y termina suave / Mantener listas las filas dibujadas (desplazamiento más fluido, recomendado) (1.7.2) |
| `row_numbers` | sí | Python: Numerar las filas de las listas de juegos (solo orientación al desplazarse, no ordena nada) (1.7.6) |
| `test_appid` | 480 | juego del botón de prueba |
| `account_confirm` / `account_show_login` / `account_allow_unsaved` | sí / no / no | Preguntar antes de cambiar / Mostrar los nombres de inicio de sesión / Permitir también cuentas sin sesión recordada (Steam pedirá la contraseña) |
| `account_after` | `none` (`same`, `last`) | Cuentas de Steam – Después del cambio: `none` = No iniciar nada, `same` = Continuar lo que estaba en marcha, `last` = Iniciar lo último que se ejecutó en esa cuenta |
| `account_parts` | `lists, free, targets, library` | Separado para cada cuenta: `lists` = Juegos terminados, `free` = Historial de Free Packages, `targets` = Ajustes de tiempo de juego y logros, `library` = Exclusiones y filtros de la biblioteca |
| `account_start_steam` / `account_silent` / `account_go_online` | sí / sí / sí | Volver a iniciar Steam después / Iniciar Steam minimizado / Desactivar el modo sin conexión de Steam para la cuenta |
| `account_force_close` / `account_shutdown_seconds` / `account_login_seconds` / `account_backup_keep` | no / 60 / 120 / 10 | Forzar el cierre de Steam si no se cierra (las partidas en la nube pueden quedar incompletas) / Segundos de espera hasta que Steam se cierre / Segundos de espera para el inicio de sesión / Copias que se conservan (0 = todas) |
| `shots_show` | `all` | Capturas: `all` = Todas las imágenes, `local` = Solo las no subidas, `uploaded` = Solo las subidas, `unlisted` = Solo las que faltan en la lista de Steam |
| `shots_sort` | `newest` | Capturas – Orden: `newest` = Más recientes primero, `oldest` = Más antiguas primero, `largest` = Más grandes primero, `smallest` = Más pequeñas primero |
| `shots_double` / `workshop_double` | `open` / `web` | Doble clic: `open` = Abrir, `folder` = Abrir carpeta, `steam` = Gestor de capturas de Steam / `web` = Página de Workshop, `steam` = Abrir en Steam, `folder` = Abrir carpeta |
| `shots_thumb_size` / `shots_autoscan` / `shots_all_accounts` | `160` / sí / no | Ancho de la vista previa en píxeles / Leer al abrir la página / Mostrar todas las cuentas de Steam de esta PC |
| `shots_export_kind` / `shots_export_readable` / `shots_export_folders` | `zip` / sí / sí | Exportación: `zip` = Un archivo ZIP, `folder` = Una carpeta / Nombrar los archivos según juego y fecha / Una carpeta por juego |
| `shots_add_date` / `shots_add_quality` / `shots_add_max_side` | `file` / `90` / `0` | Añadir imágenes: `file` = Usar la fecha del archivo, `now` = Usar la fecha de hoy / Calidad JPG en porcentaje / Lado más largo en píxeles (0 = el máximo que permite Steam) |
| `shots_backup_dir` / `shots_backup_keep` | "" / `20` | Carpeta de copias / Copias que conservar (0 = todas) |
| `workshop_show` / `workshop_titles` | `all` / sí | Workshop: `all` = Todos los elementos, `outdated` = Solo con actualización pendiente, `problems` = Solo con algún problema, `orphan` = Solo juegos no instalados / Preguntar a Steam por nombres y últimas versiones |
| `event_mode` | `remind` (`off`, `auto`) | Eventos de Steam – Qué puede hacer la aplicación: `off` = Nada, `remind` = Solo recordármelo (no cambia nada en Steam), `auto` = Recorrer la lista y recoger los objetos gratuitos por sí sola |
| `event_queue_type` | `new` (`soon`, `releases`) | Eventos de Steam – Qué lista: `new` = Nuevo para ti, `soon` = Próximamente, `releases` = Todos los lanzamientos |
| `event_queue` / `event_queue_always` / `event_sticker` / `event_desktop` / `event_phone` | sí / no / sí / sí / sí | Eventos de Steam – Recorrer la lista de descubrimientos cuando las rebajas den algo por ello / También sin rebajas (no da nada) / Recoger la calcomanía gratuita del día, si las rebajas la tienen / Mensaje en esta PC / Mensaje en el teléfono |
| `event_check_hours` / `event_start_hour` / `event_queues_max` / `event_item_seconds` / `event_days_before` / `event_last_days` | 6 / 0 / 3 / 5 / 1 / 2 | Eventos de Steam – Horas entre dos comprobaciones [1–48] / No antes de esta hora del día (0–23) [0–23] / Máximo de listas al día [1–10] / Pausa por juego en segundos [1–60] / Anunciar con estos días de antelación (0 = solo al empezar) [0–14] / Avisar estos días antes del final (0 = nunca) [0–14] |
| `event_notify` | `sale, open, ending, awards, nextfest` | Eventos de Steam – Avisarme de: `sale` = Inicio de unas grandes rebajas, `open` = Objetos pendientes de hoy, `ending` = Fin de unas rebajas con objetos pendientes, `awards` = Steam Awards, `nextfest` = Next Fest con demos gratuitas, `fest` = Festivales temáticos |
| `gw_on` / `gw_on_time` / `gw_upcoming` / `gw_desktop` / `gw_phone` | sí / sí / sí / sí / sí | Juegos gratis de otras tiendas – Buscar juegos gratis de otras tiendas / Volver a mirar poco después de que empiece un juego anunciado / Mostrar también los juegos anunciados / Mensaje en esta PC / Mensaje en el teléfono |
| `gw_stores` | `epic, gog, prime` | Juegos gratis de otras tiendas – Tiendas: `epic` = Epic Games, `gog` = GOG, `prime` = Prime Gaming |
| `gw_tell` | `new` | Juegos gratis de otras tiendas – Avisarme de: `new` = nuevos juegos gratis, `ending` = ofertas que acaban pronto, `next` = juegos anunciados |
| `gw_hours` / `gw_end_hours` | 6 / 6 | Juegos gratis de otras tiendas – Mirar cada (horas) [1–168] / "Acaba pronto" desde (horas antes del final) [1–72] |
| `gw_prime_days` | 34 | Juegos gratis de otras tiendas – Mantener los juegos de Prime en la lista (días) [7–120]. Amazon solo indica el día en que empieza un juego, nunca el final. Tras estos días el juego sale de la lista; puede que aún esté disponible. |
| `gw_extras` / `gw_hide_done` | no / no | Juegos gratis de otras tiendas – Mostrar también contenido adicional gratis (DLC) / Ocultar los juegos que ya tengo |
| `gw_country` | – | Juegos gratis de otras tiendas – País de la tienda. Dos letras, decide la moneda (DE = euro). |
| `cal_on` / `cal_on_time` / `cal_desktop` / `cal_phone` | sí / sí / sí / sí | Calendario de lanzamientos – Vigilar las fechas de lanzamiento de los deseados / Volver a mirar poco después de la hora prevista / Mensaje en esta PC / Mensaje en el teléfono |
| `cal_tell` | `soon, out, moved, dated` | Calendario de lanzamientos – Avisarme de: `soon` = Sale pronto, `out` = Ya ha salido, `moved` = Fecha cambiada, `dated` = Fecha anunciada |
| `cal_days_before` / `cal_days_first` / `cal_from_hour` | 1 / 0 / 9 | Calendario de lanzamientos – Recordar tantos días antes [1–60] / Recordatorio adicional, días antes (0 = ninguno) [0–180] / Recordatorios no antes de las (hora) [0–23] |
| `cal_extras` / `cal_early` / `cal_rough` / `cal_undated` | sí / sí / sí / sí | Calendario de lanzamientos – También DLC, bandas sonoras y software / También los lanzamientos en acceso anticipado / También juegos con solo mes, trimestre o año / También juegos sin ninguna fecha |
| `cal_hours` / `cal_past_days` | 12 / 30 | Calendario de lanzamientos – Mirar cada (horas) [1–168] / Seguir mostrando los juegos ya publicados (días) [0–365] |
| `cal_view` | `month` | Calendario de lanzamientos – El calendario se abre como: `month` = Mes, `list` = Lista |
| `cal_week` | `auto` | Calendario de lanzamientos – La semana empieza el: `auto` = Como en el sistema, `monday` = Lunes, `sunday` = Domingo |
| `gn_on` | sí | Novedades de tus juegos – Reunir las novedades de mis juegos (3.2.4) |
| `gn_games` | `all` | Novedades de tus juegos – Mirar en: `all` = todos los juegos de la biblioteca / `played` = juegos a los que jugué / `recent` = juegos de las últimas dos semanas (3.2.4) |
| `gn_notify` | `star` | Novedades de tus juegos – Avisarme de novedades de: `off` = ningún juego / `star` = juegos con estrella / `recent` = juegos de las últimas dos semanas y con estrella / `played` = todos los juegos a los que jugué / `all` = todos los juegos (3.2.4) |
| `gn_tell` | `patch, news` | Novedades de tus juegos – Avisarme de: `patch` = Notas del parche / `news` = Novedades / `press` = Prensa (3.2.4) |
| `gn_hours_recent` | 6 | Novedades de tus juegos – Juegos con estrella y de las últimas dos semanas: cada (horas) [1–168] (3.2.4) |
| `gn_hours_played` | 24 | Novedades de tus juegos – Otros juegos a los que jugué: cada (horas) [1–720] (3.2.4) |
| `gn_hours_rest` | 168 | Novedades de tus juegos – Todo lo demás: cada (horas) [6–2160] (3.2.4) |
| `gn_most_hour` | 240 | Novedades de tus juegos – Preguntas a Steam por hora como máximo [10–1200] (3.2.4) |
| `gn_pause` | 2 | Novedades de tus juegos – Pausa entre dos preguntas (segundos) [1–60] (3.2.4) |
| `gn_each` | 5 | Novedades de tus juegos – Artículos más recientes por juego [1–20] (3.2.4) |
| `gn_keep_days` | 90 | Novedades de tus juegos – Los artículos salen de la lista tras (días) [7–730] (3.2.4) |
| `gn_bundle` | 60 | Novedades de tus juegos – Reunir novedades en un mensaje (minutos, 0 = al momento) [0–1440] (3.2.4) |
| `gn_press` | desactivado | Novedades de tus juegos – También artículos de prensa (3.2.4) |
| `gn_guess` | sí | Novedades de tus juegos – Títulos como “Update 1.2” cuentan como notas del parche, también sin la marca de Steam (3.2.4) |
| `gn_translate` | sí | Novedades de tus juegos – Mostrar el texto traducido cuando lo hay (3.2.4) |
| `gn_open_reads` | sí | Novedades de tus juegos – Abrir un artículo lo marca como leído (3.2.4) |
| `gn_unread` | desactivado | Novedades de tus juegos – Empezar solo con los no leídos (3.2.4) |
| `gn_view` | `all` | Novedades de tus juegos – Mostrar primero: `all` = Todo / `patch` = Notas del parche / `news` = Novedades / `press` = Prensa (3.2.4) |
| `gn_desktop` | sí | Novedades de tus juegos – Mensaje en esta PC (3.2.4) |
| `gn_phone` | sí | Novedades de tus juegos – Mensaje en el teléfono (3.2.4) |
| `tripwire` / `tripwire_stall` / `tripwire_diff` | sí / sí / sí | Alarma – Vigilar el tiempo de juego (recomendado) / Avisar cuando Steam no sume tiempo de juego / Avisar cuando la aplicación y Steam muestren horas distintas |
| `tripwire_minutes` | 120 | Alarma – Minutos sin tiempo nuevo antes de avisar (30–1440, recomendado 120) |
| `tripwire_diff_hours` | 3 | Alarma – Diferencia permitida en horas (0.5–100, recomendado 3) |
| `tripwire_check_minutes` | 10 | Alarma – Preguntar a Steam cada … minutos (5–120, recomendado 10) |
| `tripwire_confirm` | 3 | Alarma – Comprobaciones seguidas antes de avisar (1–20, recomendado 3) |
| `tripwire_repeat_hours` | 24 | Alarma – Recordar el mismo problema tras … horas (0 = nunca, recomendado 24) |
| `tripwire_learn` / `tripwire_recovered` / `tripwire_desktop` / `tripwire_phone` | sí / sí / sí / sí | Alarma – Aprender cuánto suele tardar Steam y esperar más si hace falta (recomendado) / Avisar también cuando vuelva a estar bien / Mensaje en esta PC / Mensaje en el teléfono |
| `tripwire_restart` | sí | Alarma – Cerrar y reiniciar un juego que Steam ya no cuenta (2.8.6) |
| `tripwire_catch_up` | sí | Alarma – Recuperar el tiempo que falta en Steam (2.8.6) |
| `tripwire_tries` | 2 | Alarma – Intentos por juego antes de rendirse (2.8.6) |
| `tripwire_done_minutes` | 30 | Alarma – Juegos terminados: diferencia permitida en minutos (2.8.6) |
| `tripwire_ignore` | vacío | Alarma – No comprobar nunca estos juegos (AppID separados por comas) |
| `dice_state` | `any` | ¿A qué juego hoy? – Qué juegos (2.8.0): `any` = todos, `new` = nunca jugados de verdad, `started` = empezados, `forgotten` = olvidados |
| `dice_players` | `any` | ¿A qué juego hoy? – Quién juega: `any` = da igual, `solo` = en solitario, `coop` = juntos (cooperativo), `couch` = en el mismo sofá, `multi` = multijugador |
| `dice_installed` / `dice_genres` | `any` / `[]` | ¿A qué juego hoy? – Instalados: `any`, `yes`, `no` / Género |
| `dice_time` / `dice_time_from` / `dice_reviews` | 0 / 0 / 0 | ¿A qué juego hoy? – Terminado en … horas como máximo [0–500] / Terminado en … horas como mínimo [0–500] / Al menos … % de reseñas positivas [0–100]; 0 = da igual |
| `dice_count` | 1 | ¿A qué juego hoy? – Juegos por tirada [1–6] |
| `dice_weight` | `equal` | ¿A qué juego hoy? – Sale más a menudo: `equal` = todos por igual, `new` = poco jugados, `reviews` = bien valorados, `short` = rápidos de terminar, `forgotten` = abandonados hace tiempo |
| `dice_new_hours` / `dice_rest_days` / `dice_repeat` | 1 / 180 / 20 | ¿A qué juego hoy? – “Nunca jugado de verdad” hasta … horas [0–100] / “Olvidado” tras … días sin jugar [1–3650] / No repetir las últimas … sugerencias [0–500] |
| `dice_real` / `dice_free` / `dice_family` | sí / sí / sí | ¿A qué juego hoy? – Contar solo el juego real: restar el tiempo acumulado por esta app / También juegos gratuitos / También juegos de la familia de Steam |
| `dice_apps` / `dice_tools` / `dice_demos` / `dice_other` / `dice_unknown` / `dice_animate` | no / no / no / no / no / sí | ¿A qué juego hoy? – También programas / También herramientas / También demos / También bandas sonoras y otros extras / También juegos sin datos / Hacer rodar el dado |
| `chase_pace` / `chase_pace_hours` | `nonstop` / 12 | Calculadora de alcance – Mis horas al día (3.0.8): `nonstop` = las 24 horas, `weeks` = como en las últimas dos semanas, `own` = número propio [1–24] |
| `chase_lead` | 1 | Calculadora de alcance – Horas de ventaja que cuentan como superado |
| `chase_still` / `chase_same` / `chase_nonstop` | sí / sí / sí | Calculadora de alcance – Mostrar estos casos: Si se detiene / Si sigue igual / Si juega las 24 horas |
| `chase_sort` | `hours` | Calculadora de alcance – Orden: `hours` = más horas primero, `soon` = antes superado primero |
| `chase_refresh_hours` | 12 | Calculadora de alcance – Volver a leer los perfiles públicos tras … horas (0 = solo con el botón) |
| `chase_game` / `chase_rivals` | 0 / `{}` | Calculadora de alcance – Buscar un juego (AppID) / Jugador |
| `dice_conds` / `dice_match` | `[]` / `all` | ¿A qué juego hoy? – Condiciones propias / Un juego encaja si cumple: `all` = todas las condiciones, `any` = al menos una condición |
| `dice_never` / `dice_last` | `[]` / `[]` | ¿A qué juego hoy? – Nunca sugeridos (AppIDs) / No repetir las últimas … sugerencias (AppIDs) |
| `awake_on` | sí | Suspensión de la PC – Mantener la PC activa mientras algo esté en marcha (2.7.9) |
| `awake_parts` | `playtime, achievements, free, cards` | Suspensión de la PC – Mantener activa para: `playtime` = Tiempo de juego, `achievements` = Logros, `free` = Paquetes gratuitos, `cards` = Farmeo de tarjetas |
| `awake_display` / `awake_paused` / `awake_standby` / `awake_battery` | no / sí / no / no | Suspensión de la PC – Mantener también la pantalla encendida / También mientras algo solo espera (tu juego, horario, internet, Steam) / También mientras solo espera juegos nuevos / También con batería |
| `awake_battery_min` | 30 | Suspensión de la PC – Con batería, solo hasta (%) [5–100] |
| `inv_on` | desactivado | Invisible para los amigos – Ocultarme de los amigos mientras los juegos corren (3.2.9) |
| `inv_status` | `invisible` | Invisible para los amigos – Estado mientras tanto: `invisible` = Invisible, el chat sigue activo (recomendado) / `offline` = Desconectado, sin chat (3.2.9) |
| `inv_after` | `before` | Invisible para los amigos – Estado después: `before` = Como antes (recomendado) / `online` = En línea / `away` = Ausente / `busy` = Ocupado / `nothing` = Seguir oculto (3.2.9) |
| `inv_parts` | `playtime, achievements, cards` | Invisible para los amigos – Ocultarme durante: `playtime` = Tiempo de juego / `achievements` = Logros / `cards` = Farmeo de tarjetas (3.2.9) |
| `inv_paused` | sí | Invisible para los amigos – Seguir oculto durante las pausas (3.2.9) |
| `inv_own` | desactivado | Invisible para los amigos – Mostrarme cuando juego yo mismo (3.2.9) |
| `inv_delay` | 60 | Invisible para los amigos – Volver tras el último juego (segundos) [0–3600] (3.2.9) |
| `inv_respect` | sí | Invisible para los amigos – No tocar mi estado si lo cambié entretanto (3.2.9) |
| `inv_strict` | desactivado | Invisible para los amigos – Iniciar juegos solo cuando esté oculto (3.2.9) |
| `inv_window` | desactivado | Invisible para los amigos – Solo a ciertas horas (3.2.9) |
| `inv_from` | 8 | Invisible para los amigos – Desde (hora) [0–23] (3.2.9) |
| `inv_to` | 18 | Invisible para los amigos – Hasta (hora) [0–23] (3.2.9) |
| `inv_tell` | `trouble` | Invisible para los amigos – Aviso en PC y celular: `trouble` = Solo si algo falla / `all` = Cada vez / `none` = Nunca (3.2.9) |
| `after_action` | `none` | Suspensión de la PC – Cuando todo termine: `none` = Seguir encendida, `sleep` = Suspender, `hibernate` = Hibernar, `shutdown` = Apagar |
| `after_parts` | `playtime, achievements, free, cards` | Suspensión de la PC – Esto debe haber terminado |
| `after_idle_minutes` / `after_countdown` / `after_snooze` | 10 / 120 / 30 | Suspensión de la PC – Nadie al mouse ni al teclado desde hace (minutos, 0 = ignorar) [0–240] / Cuenta atrás para cancelar (segundos) [30–3600] / “Más tarde” espera (minutos) [5–480] |
| `after_schedule` / `after_respect` / `after_repeat` | no / sí / no | Suspensión de la PC – El fin del horario cuenta como terminado / Esperar mientras otro programa mantenga activa la PC (película, descarga) / Cada vez (si no, solo una vez y luego sigue encendida) |
| `after_window` / `after_from` / `after_to` | no / 22 / 7 | Suspensión de la PC – Solo a ciertas horas / Desde (hora) / Hasta (hora) |
| `after_desktop` / `after_phone` | sí / sí | Suspensión de la PC – Mensaje en esta PC / Mensaje en el teléfono |
| `cost_on` | sí | Coste de la electricidad – Mostrar el coste de la electricidad (3.0.9) |
| `cost_watts` | 60 | Coste de la electricidad – Consumo de la PC durante el idle (vatios) [1–3000] (3.0.9) |
| `cost_price` / `cost_currency` | 0.373 / `EUR` | Coste de la electricidad – Precio por kWh [0–10000] / Moneda (3.0.9) |
| `cost_anyway` | `never` | Coste de la electricidad – ¿Estaría la PC encendida de todos modos?: `never` = No, solo funciona para el idle, `hours` = Sí, a ciertas horas, `always` = Sí, siempre (3.0.9) |
| `cost_from` / `cost_to` | 8 / 23 | Coste de la electricidad – Encendido de todos modos desde (hora) / Encendido de todos modos hasta (hora) (3.0.9) |
| `cost_days` | `0, 1, 2, 3, 4, 5, 6` | Coste de la electricidad – En estos días: `0` = Lun, `1` = Mar, `2` = Mié, `3` = Jue, `4` = Vie, `5` = Sáb, `6` = Dom (3.0.9) |
| `cost_extra_watts` | 5 | Coste de la electricidad – Consumo extra del idle cuando la PC ya está encendida (vatios) [0–1000] (3.0.9) |
| `cost_parts` | `playtime, achievements` | Coste de la electricidad – Qué cuenta: `playtime` = Tiempo de juego, `achievements` = Logros (3.0.9) |
| `cost_main` | `month` | Coste de la electricidad – Número grande: `today` = Hoy, `week` = Últimos 7 días, `month` = Este mes, `year` = Este año, `all` = Todo lo registrado (3.0.9) |
| `cost_night` | desactivado | Coste de la electricidad – Segundo precio a ciertas horas (tarifa nocturna) (3.0.9) |
| `cost_night_price` / `cost_night_from` / `cost_night_to` | 0.3 / 22 / 6 | Coste de la electricidad – Segundo precio por kWh [0–10000] / Segundo precio desde (hora) / Segundo precio hasta (hora) (3.0.9) |
| `net_watch` | sí | Corte de internet – Detectar cuando no hay internet (recomendado) (2.5.1) |
| `net_check_minutes` | 1 | Corte de internet – Comprobar internet cada … minutos (1–60, recomendado 1) (2.5.1) |
| `net_compare` | sí | Corte de internet – Comparar después con Steam (recomendado) (2.5.1) |
| `net_compare_minutes` | 120 | Corte de internet – Minutos que tiene Steam para informar (30–720, recomendado 120) (2.5.1) |
| `net_catch_up` | sí | Corte de internet – Recuperar tiempo de juego y logros que falten (recomendado) (2.5.1) |
| `net_min_minutes` | 2 | Corte de internet – Avisar solo de cortes desde … minutos (0–120, recomendado 2) (2.5.1) |
| `net_note_back` | sí | Corte de internet – Avisar cuando vuelva internet (recomendado) (2.5.1) |
| `net_note_result` | sí | Corte de internet – Avisar del resultado de la comparación (recomendado) (2.5.1) |
| `net_board` | sí | Corte de internet – Mostrar una vez el resultado en la app del celular (recomendado) (2.5.1) |
| `net_desktop` | sí | Corte de internet – Mensaje en esta PC (2.5.1) |
| `net_phone` | sí | Corte de internet – Mensaje en el teléfono (2.5.1) |
| `net_keep` | sí | Corte de internet – Guardar un historial de los cortes de internet. Cada corte se anota en la base de datos de caché de esta PC con su inicio, fin y duración, y con el resultado de la comparación con Steam. PC y celular lo muestran en “Internet y direcciones IP”. (2.8.5) |
| `net_keep_days` | 365 | Corte de internet – Conservar los cortes (días). 0 = siempre. Se conservan como máximo los 5000 cortes más recientes. (2.8.5) |
| `net_keep_short` | sí | Corte de internet – Anotar también los cortes breves sin aviso (2.8.5) |
| `net_public_ip` | sí | Corte de internet – Averiguar la dirección en internet. Pregunta a Cloudflare desde qué dirección llega esta PC, solo cuando alguien mira el resumen en la PC o el celular. No se envía nada más. (2.8.5) |

## Biblioteca
| Clave | Predeterminada | Significado |
|---|---|---|
| `include_games` / `include_free` / `include_apps` / `include_tools` / `include_extra` | sí | qué cuenta como biblioteca |
| `include_demos` | no | Demos. Desactivado: ninguna demo recibe tiempo de juego, se inicie como se inicie. Es Steam quien dice qué es una demo, no el nombre. (4.0.6) |
| `include_unclear` | no | Títulos que Steam no clasifica. Steam no dice si son demos. Mientras esto esté desactivado, no reciben tiempo de juego. (4.0.6) |
| `extra_appids` | vacío | AppIDs añadidos a mano |
| `excluded` | juegos con antitrampas | nunca se inician |
| `hidden_games` | `[]` | Juegos ocultos (AppIDs) (3.2.2) |
| `hide_places` | `library, tools, files, phone` | Ocultar en: `library` = Tiempo de juego y logros, `tools` = Estadísticas, informes y herramientas, `files` = Partidas guardadas, capturas y Workshop, `phone` = Apps del celular, voz e IA (3.2.2) |
| `hide_running` | desactivado | Mostrar un juego oculto mientras se ejecuta (3.2.2) |
| `hide_alone` | desactivado | No acumular horas ni desbloquear logros en los juegos ocultos (3.2.2) |
| `hide_sums` | sí | Contar los juegos ocultos en los totales y el progreso (3.2.2) |
| `hide_note` | sí | Mostrar bajo la lista cuántos juegos están ocultos (3.2.2) |
| `auto_refresh_minutes` | 3 | recargar biblioteca durante la ejecución, 0 = no |
| `watch_for_new_games` | sí | espera en vez de finalizar |
| `pic_library` / `pic_steam_lookup` / `pic_sgdb` | sí / sí / sí | Imágenes de los juegos – Mostrar imágenes en la lista de la biblioteca / Buscar en Steam la imagen de juegos recientes / Completar lo que falta con SteamGridDB (1.6.8) |
| `sgdb_key` | vacío | Clave de SteamGridDB. Gratis: inicia sesión allí con Steam y copia la clave de la página de API. Se guarda cifrada. |
| `pic_sgdb_style` | `any` | Estilo de las imágenes de SteamGridDB: `any` = Mejor valoradas, cualquier estilo, `alternate` = Otra ilustración, `blurred` = Fondo desenfocado, `white_logo` = Logo blanco, `material` = Plano y sencillo, `no_logo` = Sin logo |
| `pic_sgdb_humor` / `pic_sgdb_nsfw` | no / no | Permitir imágenes de broma / Permitir imágenes marcadas para adultos |
| `pic_retry_days` | 14 | Volver a buscar imágenes que faltan tras (días), 1–365 |
| `qt_pic_preload` / `qt_pic_prefetch` / `qt_pic_memory_mb` | sí / sí / 256 | Python: Cargar todas las imágenes guardadas en la memoria tras el inicio (recomendado) / Traer de Steam en segundo plano las imágenes que faltan de toda la biblioteca (recomendado) / Memoria para imágenes (MB, 256 recomendado), 8–8192 (1.7.2, 1.7.4) |
| `pic_store_lists` | sí | Mostrar imágenes también en la búsqueda de la tienda y en Free Packages (1.7.4) |
| `spic_on` / `spic_paused` | no / no | Imágenes de toda la tienda de Steam / Pausado por ti (1.7.4) |
| `spic_scope` | `store` | Qué imágenes: `store` = Toda la tienda (primero biblioteca y lista de deseados), `library` = Solo mi biblioteca, `wishlist` = Solo mi lista de deseados (1.7.4) |
| `spic_size` | `normal` | Tamaño de las imágenes: `small` = Pequeño, 231 x 87 (unos 12 KB cada una), `normal` = Normal, 460 x 215 (unos 42 KB cada una, recomendado), `large` = Grande, 920 x 430 (unos 95 KB cada una) (1.7.4) |
| `spic_games` / `spic_dlc` / `spic_demos` / `spic_software` / `spic_other` / `spic_soon` | sí / sí / sí / sí / sí / sí | Imágenes de juegos / Imágenes de DLC / Imágenes de demos / Imágenes de software / Todo lo demás (bandas sonoras, videos, mods, hardware) / También lo que aún no ha salido (1.7.4) |
| `spic_min_reviews` | 0 | Solo juegos con al menos tantas reseñas (0 = todos) (1.7.4) |
| `spic_folder` | "" | Dónde se guardan estas imágenes (1.7.4) |
| `spic_cap_gb` / `spic_min_free_gb` | 0 / 5 | Espacio máximo para estas imágenes (GB, 0 = sin límite) / Dejar siempre libre en la unidad (GB) (1.7.4) |
| `spic_parallel` / `spic_per_second` / `spic_mbit` | 6 / 20 / 0 | Imágenes a la vez (6 recomendado) / Imágenes por segundo como máximo (20 recomendado, cuida los servidores de Steam) / Límite de velocidad (Mbit/s, 0 = ninguno) (1.7.4) |
| `spic_when` | `always` | Cuándo cargar: `always` = Siempre, en segundo plano (recomendado), `idle` = Solo cuando la aplicación no hace otra cosa, `window` = Solo a ciertas horas (1.7.4) |
| `spic_from_hour` / `spic_to_hour` | 22 / 7 | Desde (hora, 0–23) / Hasta (hora, 0–23) (1.7.4) |
| `spic_pause_playing` / `spic_refresh_days` | sí / 90 | Pausar mientras juego (recomendado) / Buscar imágenes cambiadas tras (días, 0 = nunca) (1.7.4) |
| `family_enabled` / `include_family` / `family_show_all` / `family_owner_column` / `family_playtime` | sí / sí / sí / sí / sí | Familia de Steam (juegos prestados) (1.6.9) – Leer la familia de Steam / Familia (prestados) / Mostrar también juegos prestables que nunca he jugado / Mostrar la columna “Propietario” en la biblioteca / Leer quién jugó a qué y cuándo |
| `family_idle` / `family_achievements` | no / no | Hacer correr juegos prestados (tiempo de juego) / Desbloquear logros en juegos prestados |
| `family_quiet_days` | 14 | Dejar en paz un juego si otros lo jugaron en los últimos … días (0 = desactivado) [0–365] |
| `family_min_copies` | 1 | Solo juegos que la familia posee al menos … veces [1–6] |
| `family_max_parallel` | 0 | Juegos prestados a la vez (0 = sin límite propio) [0–32] |
| `family_guard_own_days` | 0 | Dejar también en paz mis juegos compartidos si otros los jugaron en los últimos … días (0 = desactivado) [0–365] |
| `family_skip_members` | vacío | Nunca hacer correr juegos de estas personas (Nombres o SteamID64, separados por comas) |
| `family_refresh_hours` | 24 | Volver a preguntar a Steam tras … horas [1–720] |

## Tiempo de juego
| Clave | Predeterminada | Significado |
|---|---|---|
| `skip_above_hours` | 100 | tiempo objetivo, 0 = sin objetivo |
| `hours_per_game` | 12 | límite por sesión, 0 = ninguno |
| `max_parallel` | 30 | juegos a la vez (1–32) |
| `slot_share` | desactivado | Usar las ranuras de logros libres para tiempo de juego |
| `slot_share_total` | 32 | Ranuras para ambos modos juntos (1–32) |
| `slot_share_pick` | `most_left` | Qué juego deja lugar: `most_left` = El más alejado de su objetivo / `least_left` = El más cercano a su objetivo / `newest` = El último iniciado / `longest_run` = El que lleva más tiempo en marcha |
| `slot_share_same_game` | sí | Si el juego en espera ya está en marcha, usa su propia ranura |
| `playlist_active` | `""` | Qué se ejecuta (2.0.8): `""` = Toda la biblioteca / `@paid` = Solo juegos de pago / `@free` = Solo juegos gratuitos / `@free_first` = Primero los gratuitos, luego los de pago / `@paid_first` = Primero los de pago, luego los gratuitos / `@touch` = Jugar unos minutos a cada juego (3.0.3) / `id` = Listas de juegos |
| `playlists` | `[]` | Listas de juegos: `name`, `games` (≤ 32), `goal` = `endless` (hasta que lo detengas) / `total` (hasta que cada juego tenga X h) / `each` (X h por juego y parar) / `app` (objetivo de los ajustes), `hours`, `parallel` (Juegos a la vez (0 = automático)), `order` = `list` (como en esta lista) / `app` (como se eligió sobre la biblioteca), `excluded` (Ejecutar también juegos de la lista de exclusión) |
| `playlist_paid` | `goal: app` | Solo juegos de pago: `goal`, `hours`, `parallel`, `unsold` (También juegos que Steam ya no vende (precio desconocido)) |
| `playlist_split` | `goal: app` | Primero los gratuitos, luego los de pago / Primero los de pago, luego los gratuitos / Solo juegos gratuitos: `goal`, `hours`, `parallel`, `fill` (La tabla de abajo puede usar los puestos que deje libres la de arriba), `unknown` (Juegos sin precio), `family` (Juegos prestados por la familia) = `free` / `paid` / `skip` (3.0.3) |
| `touch_minutes` | `5` | Jugar unos minutos a cada juego: Minutos por juego, 1–600 (3.0.3) |
| `touch_games` | `all` | Qué juegos: `all` = Todos los juegos juntos / `free_first` / `paid_first` / `free` / `paid` (3.0.3) |
| `touch_extra_minutes` | `1` | Minutos extra, 0–30. Steam cuenta minutos enteros y con algo de retraso. Con una pequeña reserva se alcanza seguro el objetivo. (3.0.3) |
| `touch_parallel` | `0` | Jugar unos minutos a cada juego: Juegos a la vez (0 = automático), 0–32 (3.0.3) |
| `run_save_restart` | `all` | Al guardar mientras hay juegos en marcha: `all` = Detener todos los juegos y empezar de nuevo / `needed` = Reiniciar solo los juegos cuyo tiempo cambia. Para los ajustes con botón Guardar. El tiempo transcurrido cuenta en ambos casos. (3.1.6) |
| `plan_active` | `""` | Qué plan se ejecuta: `id` (3.1.7) |
| `plans` | `[]` | Un plan se compone de bloques que van uno tras otro. Cada bloque dice qué juegos, cuánto tiempo y en qué orden. `name`, `blocks`: `games` = `all` / `paid` / `free` / `list:id`; `goal` = `hours` / `random` / `each` / `price` / `combo` / `beat` / `touch` / `list` / `endless`; `hours`, `cap`, `low`, `high`, `share`, `minutes`, `parallel`, `order`, `wait`, `remember` (3.1.7) |
| `list_start_tab` | `all` | Primera lista de una vista: `all` = Todos / `open` = Pendientes / `done` = Terminados / `skipped` = Omitidos (3.0.3) |
| `list_start_when` | `switch` | Cuándo se selecciona: `switch` = Cada vez que cambies de vista / `start` = Solo al iniciar el programa; después cada vista recuerda su lista (3.0.3) |
| `list_start_playtime` | `""` | Primera lista de una vista – Tiempo de juego: `""` = Como en todas las vistas (3.0.3) |
| `list_start_achievements` | `""` | Primera lista de una vista – Logros: `""` = Como en todas las vistas / `checked` = Comprobados (3.0.3) |
| `list_start_free` | `""` | Primera lista de una vista – Paquetes gratis: `""` = Como en todas las vistas (3.0.3) |
| `slot_share_resume` | `first` | Los juegos en pausa continúan: `first` = primero, antes que los demás / `queue` = en el orden normal |
| `slot_share_batch` | 1 | Dejar lugar cuando esperen tantos juegos |
| `slot_share_wait_minutes` | 60 | … o tras tantos minutos de espera (0 = nunca) |
| `slot_share_keep_minutes` | 5 | No pausar juegos que terminan en (minutos) |
| `slot_share_min_run_minutes` | 0 | Dejar cada juego en marcha al menos (minutos) |
| `slot_share_return_seconds` | 30 | Devolver la ranura tras (segundos) |
| `slot_share_slow_minutes` | 30 | El desbloqueo cuenta como lento desde (minutos por juego) |
| `slot_share_slow_max` | 0 | Desbloqueos lentos a la vez (0 = sin límite propio) |
| `playtime_order` | `least_left` | orden |
| `target_mode` | `hours` | `hours`, `price`, `combo`, `beat` |
| `price_source` / `price_goal` / `price_max_hours` / `price_country` / `itad_key` | `regular` / 0.00 / 0 / `DE` / vacío | objetivo precio por hora |
| `paid_on` | desactivado | Precios pagados – Leer el historial de compras automáticamente (3.3.0) |
| `paid_days` | 1 | Precios pagados – Leer de nuevo tras días [1–30] (3.3.0) |
| `paid_else` | `regular` | Precios pagados – Juegos sin compra conocida: `regular` = Usar el precio normal de Steam / `current` = Usar el precio de Steam de hoy / `none` = Dejarlos fuera (3.3.0) |
| `paid_split` | `price` | Precios pagados – Varios juegos en una compra: `price` = Repartir según los precios normales / `even` = Repartir por igual (3.3.0) |
| `paid_dlc` | desactivado | Precios pagados – Sumar DLC y bandas sonoras al precio del juego (3.3.0) |
| `paid_gifts` | sí | Precios pagados – Contar los regalos a otros como gasto (3.3.0) |
| `paid_ingame` | sí | Precios pagados – Contar las compras dentro de juegos como gasto (3.3.0) |
| `paid_guard` | sí | Precios pagados – La protección de reembolso cuenta desde el día real de compra (3.3.0) |
| `paid_tell` | `deadline, cheaper` | Precios pagados – Avisarme de: `deadline` = El plazo de reembolso termina pronto / `cheaper` = Un juego que aún puedo devolver bajó de precio (3.3.0) |
| `paid_tell_days` | 2 | Precios pagados – Avisar días antes del plazo [1–13] (3.3.0) |
| `paid_cheaper` | 20 | Precios pagados – Avisar desde este % más barato [1–90] (3.3.0) |
| `paid_desktop` | sí | Precios pagados – Mensaje en esta PC (3.3.0) |
| `paid_phone` | sí | Precios pagados – Mensaje en el teléfono (3.3.0) |
| `beat_kind` / `beat_next_best` / `beat_factor` / `beat_extra_hours` / `beat_min_hours` / `beat_max_hours` / `beat_min_reports` / `beat_missing` | `main` / `true` / 100 / 0 / 0 / 0 / 1 / `skip` | tiempo para terminar el juego como objetivo (1.6.4) |
| `igdb_client_id` / `igdb_client_secret` / `beat_column` / `beat_cache_days` | – / – / `true` / 30 | acceso a IGDB, columna de la biblioteca, días hasta volver a preguntar a IGDB (1.6.4) |
| `refund_guard` / `refund_guard_days` / `refund_guard_hours` | sí / 14 / 2.0 | protección de reembolso |
| `licence_check` / `licence_retry_days` | sí / 7 | Omitir los juegos sin licencia / Volver a preguntar a Steam tras (días) [1–365] (1.7.5) |
| `dlc_check` | sí | Omitir logros de DLC que no están en la cuenta (2.4.5) |
| `dlc_archived` | sí | Omitir también los logros archivados (2.4.5) |
| `dlc_button` | sí | Mostrar “DLC que faltan” sobre la lista (2.4.5) |
| `dlc_prices` | sí | Consultar cuánto cuestan los DLC que faltan (2.4.5) |
| `dlc_retry_days` | 7 | Volver a comprobar estos juegos tras (días) (2.4.5) |
| `dlc_click_minutes` | 10 | Volver a comprobar tras abrir un DLC en Steam (minutos) (2.4.5) |
| `dlc_price_hours` | 24 | Conservar los precios de los DLC que faltan (horas) (2.4.5) |
| `achs_on` | sí | Página “Conjuntos” en la ventana de logros (2.5.9) |
| `achs_run` | sí | El modo automático respeta los objetivos (2.5.9) |
| `achs_goal` | 100 | Objetivo por conjunto (%) (2.5.9) |
| `achs_goal_dlc` | 100 | Objetivo por conjunto de DLC (%) (2.5.9) |
| `achs_pick` | common | Cuáles van primero por debajo del 100 %: `common` = Primero los más comunes (recomendado), `rare` = Primero los más raros, `order` = En el orden del juego, `random` = Al azar (2.5.9) |
| `achs_sort` | steam | Orden de los conjuntos: `steam` = Como en Steam, `name` = Por nombre, `least` = Primero los menos avanzados, `most` = Primero los más avanzados, `size` = Primero el más grande (2.5.9) |
| `achs_show` | todos | Conjuntos mostrados al abrir: `all` = Todos los conjuntos, `open` = Pendientes, `done` = En su objetivo, `closed` = Inalcanzables (2.5.9) |
| `achs_single` | sí | También en juegos con un solo conjunto (2.5.9) |
| `achs_column` | sí | Columna “Conjunto” en la lista de logros (2.5.9) |
| `achs_english` | desactivado | Nombres de los conjuntos en inglés (2.5.9) |
| `pause_when_playing` / `pause_ignore` | sí / vacío | pausa mientras juegas |
| `limit_watch` | sí | Avisarme cuando inicio un juego yo mismo y todas las ranuras de Steam están ocupadas (1.9.9) |
| `limit_watch_action` | `room` | Qué ocurre entonces: `tell` = Solo avisarme / `room` = Avisarme, y un juego en idle deja lugar |
| `limit_watch_pick` | `most_left` | Qué juego deja lugar: `most_left` = El más alejado de su objetivo / `least_left` = El más cercano a su objetivo / `newest` = El último iniciado / `longest_run` = El que lleva más tiempo en marcha |
| `limit_watch_total` | 32 | Lleno a partir de más de estos juegos (1–32) |
| `limit_watch_seconds` | 5 | Comprobar cada (segundos) |
| `limit_watch_after_seconds` | 0 | Solo cuando mi juego lleve en marcha (segundos) |
| `limit_watch_repeat_minutes` | 0 | Recordar cada (minutos, 0 = una vez por juego) |
| `limit_watch_desktop` | sí | Notificación en esta PC |
| `limit_watch_phone` | sí | Aviso en la app del celular |
| `limit_watch_room_default` | sí | El cambio único a `room` (2.1.7) está hecho |
| `other_device_enabled` / `other_device_action` / `other_device_modes` | sí / `pause` (`notify`) / `playtime, achievements, cards` | Jugar en otro dispositivo |
| `other_device_check_seconds` / `other_device_resume_minutes` / `other_device_error_minutes` | 60 / 2 / 15 | Segundos entre dos comprobaciones / Minutos de espera al terminar el juego / Continuar tras estos minutos sin respuesta (0 = seguir esperando) |
| `other_device_devices` / `other_device_profile` / `other_device_nonsteam` / `other_device_skip_devices` | sí / sí / no / vacío | Consultar mis dispositivos de Steam conectados (inicio de sesión) / Consultar el perfil de Steam (clave Web API) / Contar también juegos ajenos a Steam (solo lista de dispositivos) / Dispositivos que no cuentan |
| `rank_card` | sí | Mostrar el cazador de puestos en la página de estadísticas (1.9.5) |
| `rank_cards_first` | sí | Mostrar las tarjetas de números encima del cazador de puestos (3.0.1) |
| `rank_view` | `all` | Cuenta atrás y metas para: `all` = Todo / `paid` = Solo juegos de pago / `known` = Cuenta para Steam (2.4.9) |
| `rank_table` | sí | Mostrar la tabla “todo / solo juegos de pago” (2.4.9) |
| `rank_goal_mode` | `list` | Metas: `list` = de una lista / `step` = cada cierto número de horas |
| `rank_goals` | `10000; 20000; 50000; 100000; 250000; 500000; 1000000` | Lista de metas. Separadas por punto y coma, 50k también vale. Con un nombre es un rival: Amigo = 40k. Los rivales cuentan en ambos modos. |
| `rank_step_hours` | 2000 | Una meta cada … horas |
| `rank_step_rows` | 5 | Cuántas mostrar |
| `rank_far_goal` | 100000 | Segundo objetivo al lado, en horas (0–100000000). Un objetivo lejano con su propia cuenta atrás, junto a la de la próxima etapa. 0 lo desactiva; al alcanzarlo, desaparece. |
| `rank_stripes` | `rows` | Sombrear alternamente la lista de puestos y metas: `rows` = una de cada dos filas / `columns` = una de cada dos columnas / `both` = filas y columnas / `off` = nada (3.0.1) |
| `rank_clock` | `seconds` | Cuenta atrás: `seconds` = al segundo / `minutes` = al minuto / `days` = en días |
| `rank_titles` | sí | Mostrar mi título |
| `rank_decimals` | 3 | Decimales del tiempo de juego total (0–20). Para el número grande de la página de estadísticas y de la app móvil; las tarjetas pequeñas siguen siendo breves. Steam solo cuenta minutos y el programa cuenta en directo todo lo más fino. Su reloj termina en los nanosegundos: ps, fs y as son puro espectáculo. |
| `rank_split` | sí | A partir de 4 decimales, dividir en horas, minutos, segundos, milisegundos, etc. |
| `rank_live_rate` | 10 | Actualizaciones por segundo si está dividido (1–30) |
| `rank_days` | `total` | Convertir debajo el tiempo de juego total en días: `total` = Días con un decimal (730.4 días) / `split` = Días, horas, minutos y segundos / `off` = Desactivado |
| `rank_pace` | `auto` | Ritmo: `auto` = automático / `measured` = medido por la aplicación / `two_weeks` = últimas dos semanas según Steam / `plan` = mejor caso (todas las ranuras día y noche) |
| `rank_window_days` | 7 | Medir los últimos … días |
| `rank_min_hours` | 12 | Confiar en la medición tras … horas |
| `rank_history_days` | 0 | Guardar el historial medido durante … días. 0 = para siempre. El historial es un número por hora y después uno por día. |
| `rank_count_free` | sí | Contar los juegos gratuitos |
| `rank_count_apps` | sí | Contar los programas |
| `rank_count_tools` | sí | Contar las herramientas (4.0.6) |
| `rank_count_family` | desactivado | Contar los juegos prestados de la familia |
| `rank_paid_unsold` | desactivado | Contar como de pago los juegos que ya no se venden (2.4.9) |
| `rank_ladder` | desactivado | Preguntar mi puesto a Steam Ladder. Envía tu ID de Steam y tu clave a steamladder.com, nada más. Todo lo anterior funciona sin ello. (2.1.2) |
| `ladder_key` | `""` | Clave de Steam Ladder. Viene de tu cuenta en steamladder.com. Se guarda cifrada. |
| `rank_ladder_area` | `country` | Mostrar rivales de: `country` = mi país / `region` = mi región (3.0.0) / `world` = todo el mundo |
| `rank_ladder_minutes` | 10 | Volver a cargar los números de Steam Ladder cada … minutos. 0 = solo con el botón. (3.0.0) |
| `rank_ladder_rows` | 5 | Cuántos rivales mostrar |
| `rank_ladder_patron` | desactivado | Soy patrocinador de Steam Ladder en Patreon. Steam Ladder actualiza entonces tu perfil por sí solo cada hora. La aplicación ya no lo provoca, solo carga los números. (4.0.7) |
| `rank_ladder_refresh` | sí | Pedir a Steam Ladder que vuelva a leer mi perfil antes de consultar. Sin esto, tu puesto puede basarse en horas antiguas. Como máximo cada 4 horas. (2.9.2) |
| `rank_ladder_refresh_hours` | 4 | Hacer que se vuelvan a leer mis horas cada … horas. A horas fijas, contadas desde la medianoche. 4 = a las 0, 4, 8, 12, 16 y 20 h. Si Steam Ladder se niega, la aplicación lo intenta cada minuto. (3.0.0) |
| `rank_places` | sí | Mostrar los próximos puestos, también muy por debajo del top 100 (2.9.2) |
| `rank_place_rows` | 5 | Cuántos próximos puestos mostrar (2.9.2) |
| `rank_place_step` | 0 | Pasos entre los puestos. 1 = cada puesto. 0 = automático: números redondos adecuados a tu puesto. (2.9.2) |
| `rank_place_since` | `day` | Comparar mi puesto con: `day` = el día anterior, `week` = hace una semana, `month` = hace un mes, `start` = la primera consulta (2.9.2) |
| `party_on` | sí | Celebrar cuando el tiempo de juego total alcance una meta (3.0.7) |
| `party_goals` | `20000` | Metas para celebrar. Sepáralas con ; y ponles nombre si quieres: 20k; Mitad = 50000 (3.0.7) |
| `party_source` | `own` | Celebrar: `own` = solo estas metas / `countdown` = las metas de la cuenta atrás / `both` = ambas (3.0.7) |
| `party_view` | `all` | El total que cuenta: `all` = Todo / `paid` = Solo juegos de pago / `known` = Cuenta para Steam (3.0.7) |
| `party_late_days` | 7 | Recuperar una fiesta hasta … días después. Para metas alcanzadas antes de que la app pudiera celebrarlas. 0 = nunca. (3.0.7) |
| `party_show` | `note` | En la PC: `note` = un pequeño aviso con un botón / `open` = la imagen al momento, si la ventana está delante / `off` = nada, solo una línea en las estadísticas (3.0.7) |
| `party_animate` | sí | Dejar caer un poco de confeti (3.0.7) |
| `party_wait_play` | sí | Esperar mientras juego (3.0.7) |
| `party_quiet` | sí | Esperar durante las horas de silencio (3.0.7) |
| `party_quiet_from` | 22 | Silencio desde (hora) (3.0.7) |
| `party_quiet_to` | 8 | Silencio hasta (hora) (3.0.7) |
| `party_phone` | sí | Avisar también a la app del celular (3.0.7) |
| `party_humor` | sí | Una frase irónica debajo del número (3.0.7) |
| `party_pic_form` | `wide` | Formato: `wide` = ancho (1920 × 1080) / `square` = cuadrado (1080 × 1080) / `story` = vertical (1080 × 1920) (3.0.7) |
| `party_pic_look` | `auto` | Colores: `auto` = como la ventana / `dark` = oscuro / `light` = claro (3.0.7) |
| `party_pic_name` | – | Nombre en la imagen. Déjalo vacío para una imagen sin nombre. (3.0.7) |
| `party_pic_date` | sí | Fecha en la imagen (3.0.7) |
| `party_pic_days` | sí | Días sin parar en la imagen (3.0.7) |
| `party_pic_games` | sí | Número de juegos en la imagen (3.0.7) |

## Logros
| Clave | Predeterminada | Significado |
|---|---|---|
| `achievements_max_parallel` | 1 | juegos a la vez |
| `achievements_max` | 0 | máximo por juego, 0 = todos |
| `achievements_delay_seconds` / `achievements_delay_max_seconds` | 0 / 0 | pausa entre logros |
| `achievements_natural` | desactivado | los comunes primero |
| `ach_pace_mode` | `manual` | Orden y pausas: `manual` = Manual (pausa propia en segundos) / `global` = Según los porcentajes mundiales de desbloqueo / `friend` = Como el perfil público de un amigo |
| `ach_pace_basis` | `game` | Tiempo indicado como `game` = horas por juego / `achievement` = minutos promedio por logro |
| `ach_pace_hours` | 10 | Horas para todos los logros de un juego |
| `ach_pace_minutes` | 15 | Minutos por logro (promedio) |
| `ach_pace_even_share` | 25 | Parte del tiempo repartida por igual (%) |
| `ach_pace_jitter` | 30 | Variación aleatoria de cada pausa (± %) |
| `ach_pace_min_gap_seconds` | 20 | Pausa más corta (segundos) |
| `ach_pace_max_gap_minutes` | 180 | Pausa más larga (minutos, 0 = sin límite) |
| `ach_pace_first_delay_minutes` | 5 | Espera antes del primer logro (minutos) |
| `ach_pace_friend` | – | Amigo (SteamID64, enlace del perfil o nombre personalizado) |
| `ach_pace_friend_speed` | 1 | Velocidad (2 = el doble de rápido que el amigo) |
| `ach_pace_missing` | `global` | Logros que el amigo no tiene: `global` = desbloquear después según el porcentaje mundial / `blend` = desbloquear en medio, donde encaje el porcentaje mundial / `skip` = dejarlos bloqueados |
| `ach_pace_fallback` | `global` | Si el perfil no muestra nada de un juego: `global` = usar los porcentajes mundiales / `skip` = no tocar el juego |
| `ach_pace_more` | – | Más perfiles (separados por comas) (2.5.4) |
| `ach_pace_pick` | `first` | Con varios perfiles: `first` = usar el primero que encaje / `most` = usar el que tenga más logros (2.5.4) |
| `ach_pace_take` | `both` | Tomar del perfil: `both` = orden y pausas / `order` = solo el orden (2.5.4) |
| `ach_pace_stretch` | `speed` | Duración de un juego: `speed` = como en el perfil, cambiada por la velocidad / `total` = estirar o encoger al tiempo indicado abajo (2.5.4) |
| `ach_pace_min_cover` | 20 | Logros con hora que debe tener el perfil (%, 0 = da igual) (2.5.4) |
| `ach_pace_max_bulk` | 50 | Descartar un perfil si llegaron más de golpe (%, 100 = nunca) (2.5.4) |
| `ach_pace_keep_days` | 30 | Guardar plantillas (días, 0 = preguntar a Steam cada vez) (2.5.4) |
| `ach_pace_night` | desactivado | No desbloquear nada de noche (2.5.4) |
| `ach_pace_night_from` | 23 | Silencio desde (hora) (2.5.4) |
| `ach_pace_night_to` | 7 | Silencio hasta (hora) (2.5.4) |
| `ach_pace_night_spread` | 45 | Seguir al azar hasta … minutos después de la noche (2.5.4) |
| `ach_pace_games` | – | Perfil propio para este juego (2.5.4) |
| `ach_fast_*` | `effort`, 0, 0, 0 … | 100 % más rápidos: orden (`effort`, `rarest`, `open`, `progress`, `hours`), máximo de logros pendientes, porcentaje mínimo, progreso mínimo, juegos que se omiten, peso de los raros |
| `ach_rates_days`, `ach_scan_parallel`, `ach_scan_delay_ms` | 30, 4, 200 | Cuánto tiempo valen los porcentajes mundiales, juegos leídos a la vez, pausa entre dos consultas |
| `ach_guide_*` | `steam` | Búsqueda de guías: página (`steam`, `google`, `duckduckgo`, `bing`, `youtube`, `custom`), dirección propia, palabras extra, frase exacta, orden en Steam |
| `ach_chart_*` | 90, `day`, `auto` | Gráfico: periodo en días (0 = todo), barra por `day`/`week`/`month`/`year`, origen, escala logarítmica, total acumulado |
| `ach_count_library` | sí | contar todos los logros de la biblioteca |
| `ach_count_steam` | sí | contar como el perfil de Steam (1.0.9) |
| `ach_table_on` | sí | Mostrar la tabla “biblioteca, paquetes gratis, todo Steam” en la pestaña Logros (2.2.1) |
| `ach_table_games` | sí | Columna con el número de juegos (2.2.1) |
| `ach_table_have` | sí | Columna con lo que ya tienes (2.2.1) |
| `ach_table_gone` | desactivado | Contar también los juegos que ya no se venden (2.2.1) |
| `ach_table_only_games` | desactivado | “Todos los juegos de Steam”: solo juegos de verdad, sin demos ni software (2.2.1) |
| `perfect_on` | `true` | Vigilar los juegos al 100 % (3.2.0) |
| `perfect_hours` | `12` | Mirar cada (horas) (1–168) (3.2.0) |
| `perfect_tell` | `["new", "gone"]` | Avisarme de: `new` Se añadieron logros nuevos / `gone` Se reiniciaron logros / `back` Un juego vuelve a estar al 100 % (3.2.0) |
| `perfect_min` | `1` | Avisar a partir de tantos logros nuevos (1–100) (3.2.0) |
| `perfect_again` | `"run"` | Cuándo desbloquea los nuevos el modo de logros: `run` La próxima vez que funcione / `wait` Solo después de unos días / `hand` Solo cuando yo lo diga (3.2.0) |
| `perfect_wait_days` | `7` | Esperar tantos días (1–90) (3.2.0) |
| `perfect_family` | `false` | También juegos prestados de la familia de Steam (3.2.0) |
| `perfect_keep_days` | `365` | Mantener en la lista los juegos recuperados (días) (0–3650) (3.2.0) |
| `perfect_desktop` | `true` | Mensaje en esta PC (3.2.0) |
| `perfect_phone` | `true` | Mensaje en el teléfono (3.2.0) |
| `catalog_cache` | desactivado | guardar respuestas para cada aplicación de Steam, no solo tu biblioteca (1.1.9) |
| `cache_dir` | vacío | carpeta propia para todas las cachés; vacío = `<carpeta de datos>\cache` (1.1.9) |
| `log_dir` | vacío | carpeta propia para los registros; vacío = carpeta de datos (1.8.3) |
| `move_compare` | `content` | cómo se compara una copia movida: `content` (contenido) o `size` (tamaño) (1.8.3) |
| `move_originals` | `delete` | originales tras mover: `delete` (borrar) o `keep` (conservar) (1.8.3) |
| `connect_settings` | `old` | qué ajustes cuentan al conectar una carpeta antigua: `old` (los de la carpeta) o `new` (los de esta PC) (2.1.5) |
| `achievements_order` | `progress` | orden |

## Paquetes gratuitos
| Clave | Predeterminada | Significado |
|---|---|---|
| `free_include_games` / `_demos` / `_dlc` / `_software` / `_soundtracks` / `_mods` | sí/no/sí/sí/no/no | tipos |
| `free_only_achievements` / `free_only_trading_cards` | sí / no | características |
| `free_skip_owned` / `free_owned_from_steam` / `free_precheck` / `free_skip_ignored` | sí | comprobaciones previas |
| `free_only_wishlist` / `free_only_promos` | desactivado | acotar |
| `free_reload_search` / `free_reload_details` / `free_reload_auto_skips` / `free_reload_manual_skips` | sí / sí / sí / no | Diálogo 🔄 Recargar: qué se borra (se recuerda la última elección) |
| `free_window_limit` / `free_window_minutes` / `free_cooldown_minutes` | 30 / 90 / 91 | límite de activaciones de Steam |
| `free_random_checks` | 2 | paquetes al azar que deciden después de un rechazo, 0 = hasta que uno funcione |
| `free_request_delay` | 1.5 | segundos entre peticiones |
| `free_include_playtests` / `free_playtest_request` | no / no | playtests como tipo; solicitar acceso a los cerrados |
| `free_min_rating` / `free_min_reviews` / `free_keep_unrated` / `free_rating_from_base` | 0 / 0 / no / sí | valoración mínima en %, número mínimo de reseñas, conservar títulos sin reseñas, usar la valoración del juego base |
| `free_tags_include` / `free_tags_exclude` / `free_tags_mode` | – / – / any | ID de etiquetas de Steam deseadas / no deseadas; `any` (una) o `all` (todas) |
| `free_languages` / `free_languages_mode` / `free_language_audio` / `free_keep_unknown` | – / any / no / sí | números de idioma de Steam; `any` o `all`, solo con voces completas, conservar títulos sin datos |
| `free_pause_when_playing` / `free_pause_resume_minutes` | sí / 0 | pausar el canje mientras juegas; minutos extra tras cerrar el juego |
| `free_watch_hours` / `free_watch_claim` | 0 / sí | vigilante |
| `free_live` / `free_live_minutes` | sí / 5 | leer la lista de cambios de Steam; minutos entre dos lecturas (1–1440) |
| `free_live_first` / `free_live_tell` | all / all | qué pasa al principio / de qué se avisa: `all`, `timed` (solo con fecha de fin), `off` |
| `free_live_claim` | desactivado | añadir los hallazgos al momento, aunque Free Packages no esté en marcha |
| `free_live_unreleased` / `free_live_recheck_hours` / `free_live_keep_days` | sí / 6 / 30 | recordar los paquetes que aún no han salido; revisarlos cada … horas; olvidar un hallazgo tras … días |
| `free_live_catalog` | sí | escribir los juegos modificados en el catálogo de Steam (necesita `catalog_cache`) |
| `free_dlc` | sí | Buscar DLC gratis de cada juego (2.4.6) |
| `free_dlc_own` | sí | También los juegos que ya tienes (2.4.6) |
| `free_dlc_first` | nueva | Al principio de la cola: `new` = DLC de juegos recién añadidos, `all` = Todos los DLC gratis, `off` = Ninguno, mantener el orden de la lista (2.4.6) |
| `free_dlc_claim` | nueva | Añadir sin “Iniciar”: `new` = Justo después de añadir su juego, `all` = Todos, `off` = Nunca, solo mientras Free Packages funciona (2.4.6) |
| `free_dlc_always` | sí | Aunque los DLC estén desactivados arriba (2.4.6) |
| `free_dlc_steam` | desactivado | Abrir en Steam los DLC que solo Steam puede añadir (2.4.6) |
| `free_dlc_tell` | sí | Avisarme cuando se encuentren (2.4.6) |
| `free_dlc_days` | 14 | Volver a mirar un juego tras (días) (2.4.6) |
| `free_dlc_pause_ms` | 1000 | Pausa entre dos consultas (ms) (2.4.6) |
| `pipeline_loop` | sí | bucle continuo: siguientes paquetes tras la espera (los demás pasos de la pipeline se eliminaron en 1.0.5) |

## Herramientas
| Clave | Predeterminada | Significado |
|---|---|---|
| `cards_parallel` / `cards_check_minutes` | 4 / 20 | tarjetas |
| `cards_order` | fewest_drops | Orden: `fewest_drops` primero los que tienen menos tarjetas pendientes, `most_drops` primero los que tienen más tarjetas pendientes, `least_played` primero los menos jugados, `most_played` primero los más jugados, `name` por nombre, `appid` por AppID, `random` aleatorio (1.6.1) |
| `cards_warmup_hours` / `cards_warmup_parallel` | 0 / 20 | Calentamiento: ejecutar primero juntos los juegos con menos de estas horas (0 = desactivado) / Juegos a la vez durante el calentamiento (1.6.1) |
| `cards_mode` | `sweep` | Tarjetas – Cómo: `sweep` = De una pasada (recomendado) / `all` = Todos a la vez / `own` = Mis propios valores (3.0.4) |
| `cards_sweep_hours` | 3.0 | Tarjetas – Horas que un juego necesita antes (3.0.4) |
| `cards_quick_minutes` | 5 | Tarjetas – Buscar tarjetas nuevas cada (minutos) (3.0.4) |
| `cards_skip_hours` | 6.0 | Tarjetas – Horas sin tarjeta hasta que pasen los demás (3.0.4) |
| `cards_hold_others` | sí | Tarjetas – Pausar Tiempo de juego y Logros mientras tanto (3.0.4) |
| `cards_tell` | `card` | Tarjetas – Aviso al celular: `card` = con cada tarjeta / `game` = con cada juego terminado / `end` = solo al terminar todo / `off` = nunca (3.0.4) |
| `cw_on` | desactivado | Vigilancia de tarjetas – Buscar tarjetas pendientes automáticamente (3.3.1) |
| `cw_hours` | 12 | Vigilancia de tarjetas – Mirar cada (horas) [1–168] (3.3.1) |
| `cw_do` | `start` | Vigilancia de tarjetas – Cuando haya tarjetas pendientes: `start` = Conseguirlas / `tell` = Solo avisarme (3.3.1) |
| `cw_which` | `all` | Vigilancia de tarjetas – Qué tarjetas cuentan: `all` = Todas las tarjetas pendientes / `new` = Solo las añadidas desde la última consulta (3.3.1) |
| `cw_only` | desactivado | Vigilancia de tarjetas – Recorrer solo los juegos con tarjetas nuevas (3.3.1) |
| `cw_min` | 1 | Vigilancia de tarjetas – Empezar solo a partir de tantas tarjetas [1–100] (3.3.1) |
| `cw_busy` | `now` | Vigilancia de tarjetas – Si hay tiempo de juego o logros en marcha: `now` = Empezar las tarjetas igualmente / `wait` = Esperar a que terminen (3.3.1) |
| `cw_refund` | sí | Vigilancia de tarjetas – No tocar los juegos que aún se pueden devolver (3.3.1) |
| `cw_desktop` | sí | Vigilancia de tarjetas – Mensaje en esta PC (3.3.1) |
| `cw_phone` | sí | Vigilancia de tarjetas – Mensaje en el teléfono (3.3.1) |
| `market_sell_enabled` | desactivado | Permitir vender (siempre con vista previa y pregunta) (1.6.1) |
| `market_strategy` | lowest | Regla de precio: `lowest` igual que la oferta más barata, `undercut` justo por debajo de la oferta más barata, `median` mediana de las ventas recientes, `higher` el mayor entre oferta y mediana (1.6.1) |
| `market_undercut` | 1 | Rebajar en (centavos) (1.6.1) |
| `market_adjust_percent` | 0 | Subir o bajar el precio (%) (1.6.1) |
| `market_min_price` | 0.05 | Precio mínimo que paga el comprador (1.6.1) |
| `market_review_above` | 2 | Por encima de este precio, solo de uno en uno (0 = desactivado) (1.6.1) |
| `market_keep_copies` | 1 | Copias de cada artículo que se quedan (1.6.1) |
| `market_keep_foil` | sí | No vender nunca tarjetas reflectantes (1.6.1) |
| `market_kinds` | card | “Sugerir” elige: `card` Tarjeta, `foil` Tarjeta reflectante, `booster` Paquete de refuerzo, `background` Fondo, `emoticon` Emoticono, `gems` Gemas, `other` Otro (1.6.1) |
| `market_exclude` | "" | No vender nunca artículos de estos juegos (AppID) (1.6.1) |
| `market_daily_items` | 50 | Unidades al día como máximo (0 = sin límite) (1.6.1) |
| `market_daily_value` | 0 | Importe al día como máximo (0 = sin límite) (1.6.1) |
| `market_price_pause` | 4 | Pausa entre precios (segundos) (1.6.1) |
| `market_sell_pause` | 10 | Pausa entre ventas (segundos) (1.6.1) |
| `market_sell_block` | 0 | Descanso más largo tras este número de artículos (0 = nunca) (3.2.5) |
| `market_sell_rest` | 5 | Duración de ese descanso (minutos) (3.2.5) |
| `market_sell_waiting` | 0 | Esperar mientras haya tantas ofertas sin confirmar (0 = no comprobar) (3.2.5) |
| `market_sell_order` | `list` | Orden de la venta: `list` = como en la lista, `dear` = lo más caro primero, `cheap` = lo más barato primero, `game` = juego por juego (3.2.5) |
| `market_backoff_minutes` | 5 | Espera tras “demasiadas solicitudes” (minutos) (1.6.1) |
| `market_price_hours` | 12 | Usar un precio durante (horas) (1.6.1) |
| `market_currency` | 3 | Moneda mientras no se conozca la cartera (1.6.1) |
| `market_destroy_enabled` | desactivado | Permitir gemas, insignias y sobres (no se puede deshacer) (1.6.1) |
| `market_orders_with_prices` | desactivado | “Obtener precios” también pide la mejor orden de compra (1.8.9) |
| `market_order_min_percent` | 70 | Vender a una orden de compra solo desde esta parte de la oferta más barata (%, 0 = siempre) (1.8.9) |
| `market_order_levels` | 1 | Cuántos niveles de precio de las órdenes de compra se usan (1.8.9) |
| `market_reprice_raise` | sí | Los precios nuevos también pueden ser más altos (1.8.9) |
| `market_reprice_max_drop` | 50 | No bajar nunca un precio más de (%) (1.8.9) |
| `market_reprice_min_change` | 1 | Ignorar cambios de precio menores (centavos) (1.8.9) |
| `market_reprice_min_days` | 0 | Solo anuncios con al menos estos días (1.8.9) |
| `market_booster_keep` | 0 | Sobres de cada juego que quedan cerrados (1.8.9) |
| `market_booster_gems_keep` | 0 | Gemas que se conservan (1.8.9) |
| `market_booster_untradable` | desactivado | Usar también gemas que dan un sobre no intercambiable (1.8.9) |
| `market_booster_max` | 10 | Máximo de sobres creados de una vez (0 = sin límite) (1.8.9) |
| `market_trade_bot` | sí | Mostrar las tarjetas que faltan en el bot de intercambio (SteamCardExchange) (1.9.1) |
| `market_trade_filter` | todos | La lista de insignias muestra: `all` todas las insignias, `some` solo con tarjetas en el bot, `complete` solo si el bot tiene todas las tarjetas que faltan (1.9.1) |
| `market_trade_max_missing` | 0 | Con este filtro: tarjetas que faltan como máximo (0 = da igual) (1.9.1) |
| `market_trade_max_credits` | 0 | Con este filtro: créditos por tarjeta como máximo (0 = da igual) (1.9.1) |
| `market_trade_auto` | desactivado | Consultar el bot cada vez que se cargan las insignias (1.9.1) |
| `market_trade_details` | sí | “Tarjetas que faltan” también lee la página del juego en el bot (1.9.1) |
| `market_trade_hours` | 6 | Usar las existencias del bot durante (horas) (1.9.1) |
| `inventory_filter` | {} | Filtros (1.9.3) |
| `inventory_protect` | [] | Proteger / desproteger (1.9.3) |
| `inventory_kinds` | card, foil, booster, background, emoticon, other | “Vender todo” incluye (1.9.3) |
| `inventory_keep_copies` | 0 | Copias de cada artículo que se quedan (1.9.3) |
| `inventory_keep_foil` | desactivado | No vender nunca tarjetas reflectantes (1.9.3) |
| `inventory_min_price` | 0.03 | Precio mínimo que paga el comprador (1.9.3) |
| `inventory_review_above` | 2.0 | Por encima de este precio, solo de uno en uno (0 = desactivado) (1.9.3) |
| `inventory_daily_items` | 0 | Unidades al día como máximo (0 = sin límite) (1.9.3) |
| `inventory_daily_value` | 0.0 | Importe al día como máximo (0 = sin límite) (1.9.3) |
| `inventory_fresh_hours` | 6 | Antes de vender, volver a pedir precios de más de (horas) (1.9.3) |
| `inventory_autoload` | sí | Cargar el inventario al abrir esta página (1.9.3) |
| `inventory_autoprice` | desactivado | Pedir los precios justo después de cargar (1.9.3) |
| `inventory_skip_games` | "" | No cargar los inventarios de estos juegos (AppID) (1.9.3) |
| `inventory_load_pause` | 3.0 | Pausa entre dos inventarios (segundos) (1.9.3) |
| `inventory_double` | market | Doble clic (1.9.3) |
| `inventory_columns` | name, game, kind, count, net, total, state | Columnas (1.9.3) |
| `inventory_old_prices` | sí | Seguir mostrando precios antiguos (en gris) hasta que haya nuevos (2.3.8) |
| `inventory_worth` | sí | Anotar una vez al día cuánto vale el inventario (2.3.8) |
| `inventory_history_auto` | desactivado | Cargar el historial junto con los precios (una pregunta más por artículo) (2.3.8) |
| `inventory_update_days` | 1 | Mis artículos (contenido y precios) (2.4.4) |
| `inventory_history_hours` | 168 | Volver a pedir un historial después de (horas) (2.3.8) |
| `inventory_history_days` | 0 | Días de historial por artículo (0 = todo) (2.3.8) |
| `inventory_log_keep` | desactivado | Cuánto tiempo guardarlo (2.4.0) |
| `inventory_log_own_days` | 60 | Número de días propio (las entradas más antiguas se borran) (2.4.0) |
| `inventory_log_counts` | sí | Anotar cuando cambia la cantidad (2.4.0) |
| `inventory_log_prices` | sí | Anotar cuando cambia el precio (2.4.0) |
| `inventory_log_step` | change | Con qué detalle seguir los precios (2.4.0) |
| `inventory_log_auto_hours` | 24 | Leer el inventario solo cada … horas (0 = solo al presionar Cargar) (2.4.0) |
| `inventory_log_auto_prices` | desactivado | Preguntar entonces también los precios (una pregunta por objeto) (2.4.0) |
| `inventory_log_items` | {} | Guardar este objeto (2.4.0) |
| `wishlist_check_hours` / `wishlist_min_discount` / `wishlist_max_price` / `wishlist_country` | 0 / 50 / 0 / auto | alarma de ofertas |
| `wp_scope` | `all` | Lista de deseos y alarma de ofertas – Avisarme de: `all` = todos los juegos de la lista / `own` = solo juegos con su propio precio deseado (3.3.3) |
| `wp_low` | `off` | Lista de deseos y alarma de ofertas – Todos los juegos: también al precio más bajo: `off` = no / `match` = cuando se alcanza / `new` = solo cuando se supera a la baja (3.3.3) |
| `wp_ends` | 0 | Lista de deseos y alarma de ofertas – Recordar … horas antes de que acabe una oferta (0 = no) [0–168] (3.3.3) |
| `wp_desktop` | sí | Lista de deseos y alarma de ofertas – Mensaje en esta PC (3.3.3) |
| `wp_phone` | sí | Lista de deseos y alarma de ofertas – Mensaje en el teléfono (3.3.3) |
| `savegame_dir` / `savegame_keep` | carpeta de datos / 10 | partidas guardadas |
| `asv_on` | desactivado | Copiar partidas guardadas automáticamente – Copiar después de jugar (3.3.4) |
| `asv_keep` | 5 | Copiar partidas guardadas automáticamente – Copias automáticas por juego (0 = todas) [0–999] (3.3.4) |
| `asv_scope` | `all` | Copiar partidas guardadas automáticamente – Qué juegos: `all` = Todos los que juego / `only` = Solo los de la lista / `except` = Todos menos los de la lista (3.3.4) |
| `asv_games` | `[]` | Copiar partidas guardadas automáticamente – Lista de juegos (AppID) (3.3.4) |
| `asv_wait` | 20 | Copiar partidas guardadas automáticamente – Segundos de espera tras cerrar el juego [5–600] (3.3.4) |
| `asv_start` | desactivado | Copiar partidas guardadas automáticamente – Copiar también al iniciar un juego (3.3.4) |
| `asv_every` | 0 | Copiar partidas guardadas automáticamente – También mientras juegas, cada … minutos (0 = no) [0–240] (3.3.4) |
| `asv_min` | 0 | Copiar partidas guardadas automáticamente – Solo tras al menos … minutos de juego [0–120] (3.3.4) |
| `asv_days` | 0 | Copiar partidas guardadas automáticamente – Borrar las copias automáticas tras … días (0 = nunca) [0–3650] (3.3.4) |
| `asv_max_mb` | 500 | Copiar partidas guardadas automáticamente – Omitir juegos con partidas guardadas de más de … MB [1–100000] (3.3.4) |
| `asv_total_mb` | 0 | Copiar partidas guardadas automáticamente – Espacio para todas las copias automáticas en MB (0 = sin límite) [0–10000000] (3.3.4) |
| `asv_tell` | `trouble` | Copiar partidas guardadas automáticamente – Avisos sobre las copias automáticas: `trouble` = Solo si algo falló / `all` = Después de cada copia / `none` = Nunca (3.3.4) |
| `asv_desktop` | sí | Copiar partidas guardadas automáticamente – Mensaje en esta PC (3.3.4) |
| `asv_phone` | sí | Copiar partidas guardadas automáticamente – Mensaje en el teléfono (3.3.4) |
| `lv_on` | desactivado | Nivel de Steam – Mirar mi nivel con regularidad (3.3.5) |
| `lv_hours` | 12 | Nivel de Steam – Mirar cada (horas) [1–168] (3.3.5) |
| `lv_goal` | `next` | Nivel de Steam – Objetivo: `next` = El siguiente nivel / `ten` = La próxima decena (nuevo expositor) / `own` = Un nivel propio (3.3.5) |
| `lv_own` | 100 | Nivel de Steam – Mi objetivo: nivel [1–5000] (3.3.5) |
| `lv_badge` | 5 | Nivel de Steam – Crear insignias hasta este nivel [1–5] (3.3.5) |
| `lv_foil` | desactivado | Nivel de Steam – También insignias brillantes (caras) (3.3.5) |
| `lv_skip_drops` | sí | Nivel de Steam – Omitir juegos que aún dan tarjetas gratis (3.3.5) |
| `lv_step` | 0 | Nivel de Steam – Máximo por un nivel de insignia (0 = sin límite) [0–1000] (3.3.5) |
| `lv_budget` | 0 | Nivel de Steam – Máximo en total (0 = sin límite) [0–100000] (3.3.5) |
| `lv_sets` | 10 | Nivel de Steam – Calcular tantos sets de una vez [1–200] (3.3.5) |
| `lv_tell` | `up` | Nivel de Steam – Avisarme: `up` = Con cada nivel nuevo / `goal` = Solo al alcanzar mi propio objetivo / `none` = Nunca (3.3.5) |
| `lv_desktop` | sí | Nivel de Steam – Mensaje en esta PC (3.3.5) |
| `lv_phone` | sí | Nivel de Steam – Mensaje en el teléfono (3.3.5) |
| `sc_on` | desactivado | Revisión de Steam – Revisar Steam con regularidad (3.3.7) |
| `sc_tell` | `changed` | Revisión de Steam – Avisarme de: `changed` = Solo si Steam ha cambiado algo / `all` = También si caduca la sesión, falla la clave o hay una avería / `none` = Nunca (3.3.7) |
| `sc_hours` | 24 | Revisión de Steam – Mirar cada (horas) [1–336] (3.3.7) |
| `sc_sure` | 2 | Revisión de Steam – Avisar solo tras tantas revisiones seguidas [1–5] (3.3.7) |
| `sc_well` | sí | Revisión de Steam – Avisar también cuando vuelva a funcionar (3.3.7) |
| `sc_pause` | 1 | Revisión de Steam – Pausa entre dos preguntas (segundos) [0.5–30] (3.3.7) |
| `sc_slow` | 10 | Revisión de Steam – Una respuesta es lenta desde (segundos, 0 = nunca) [0–60] (3.3.7) |
| `sc_probes` | `all` | Revisión de Steam – Qué preguntar a Steam: `price` = Precios de la tienda / `dlcs` = DLC de un juego (3.4.9) / `details` = Datos de un juego / `page` = Página de tienda de un juego / `search` = Búsqueda de juegos gratis / `tags` = Nombres de las etiquetas / `rare` = Rareza de los logros / `sets` = Lista de logros con sus conjuntos / `news` = Noticias de un juego / `players` = Cuántos juegan a un juego (3.5.2) / `mods` = Versiones de mods de Workshop (3.5.9) / `servers` = Lista de servidores de Steam / `market` = Precios del mercado / `library` = Tus juegos y sus horas / `counts` = Tus logros por juego / `trophies` = Lo raros que son tus logros (3.4.3) / `level` = Tu nivel y tus insignias / `profile` = Tu perfil / `wishes` = Tu lista de deseados / `friends` = Tu lista de amigos / `owned` = Lo que tiene tu cuenta / `licences` = Tus licencias / `history` = Tu historial de compras / `cloud` = Archivos en Steam Cloud (3.5.3) / `badges` = Tu página de insignias y cartas / `inventory` = Tu inventario / `wallet` = Moneda y comisiones de tu cartera / `listings` = Tus ofertas en el mercado / `boosters` = Página para crear sobres / `family` = Tu familia de Steam / `devices` = Dispositivos con sesión en Steam (3.3.7) |
| `sc_desktop` | sí | Revisión de Steam – Mensaje en esta PC (3.3.7) |
| `sc_phone` | sí | Revisión de Steam – Mensaje en el teléfono (3.3.7) |
| `ssg_on` | desactivado | Copiar capturas automáticamente – Copiar las capturas nuevas sin pedirlo (3.3.8) |
| `ssg_dir` | `""` | Copiar capturas automáticamente – Carpeta para las copias. Vacío = “Steam-Screenshots” en tus imágenes. Si eliges una carpeta que sincroniza tu nube, por ejemplo Proton Drive u OneDrive, las imágenes llegan allí solas. (3.3.8) |
| `ssg_layout` | `game` | Copiar capturas automáticamente – Cómo se ordenan las copias: `game` = Una carpeta por juego / `game_year` = Juego y, dentro, año / `year_game` = Año y, dentro, juego / `month` = Una carpeta por mes / `flat` = Todo en una carpeta (3.3.8) |
| `ssg_scope` | `all` | Copiar capturas automáticamente – Qué juegos: `all` = Todos los que juego / `only` = Solo los de la lista / `except` = Todos menos los de la lista (3.3.8) |
| `ssg_games` | `[]` | Copiar capturas automáticamente – Lista de juegos (AppID) (3.3.8) |
| `ssg_play` | sí | Copiar capturas automáticamente – Mirar cuando termino un juego (3.3.8) |
| `ssg_wait` | 10 | Copiar capturas automáticamente – Segundos de espera tras cerrar el juego [5–600] (3.3.8) |
| `ssg_every` | 60 | Copiar capturas automáticamente – Mirar también cada … minutos (0 = no) [0–1440] (3.3.8) |
| `ssg_start` | sí | Copiar capturas automáticamente – Mirar también al iniciar el programa (3.3.8) |
| `ssg_past` | sí | Copiar capturas automáticamente – Copiar también las imágenes antiguas (3.3.8) |
| `ssg_readable` | sí | Copiar capturas automáticamente – Nombrar los archivos según juego y fecha (3.3.8) |
| `ssg_hidden` | desactivado | Copiar capturas automáticamente – Copiar también las imágenes de juegos ocultos (3.3.8) |
| `ssg_accounts` | desactivado | Copiar capturas automáticamente – Las imágenes de todas las cuentas de Steam de esta PC (3.3.8) |
| `ssg_free_mb` | 1000 | Copiar capturas automáticamente – Dejar al menos … MB libres en la unidad (0 = no comprobar) [0–1000000] (3.3.8) |
| `ssg_tell` | `trouble` | Copiar capturas automáticamente – Avisos sobre capturas copiadas: `trouble` = Solo si algo falló / `all` = Siempre que se haya copiado algo / `none` = Nunca (3.3.8) |
| `ssg_desktop` | sí | Copiar capturas automáticamente – Mensaje en esta PC (3.3.8) |
| `ssg_phone` | sí | Copiar capturas automáticamente – Mensaje en el teléfono (3.3.8) |
| `room_on` | desactivado | Hacer espacio en unidades llenas – Vigilar las unidades y avisarme cuando una esté casi llena (3.4.0) |
| `room_mode` | `gb` | Hacer espacio en unidades llenas – Una unidad está casi llena: `gb` = por debajo de unos GB / `percent` = por debajo de una parte de la unidad (3.4.0) |
| `room_gb` | 50 | Hacer espacio en unidades llenas – Avisar con menos de … GB libres [1–100000] (3.4.0) |
| `room_percent` | 10 | Hacer espacio en unidades llenas – Avisar con menos del … % libre [1–90] (3.4.0) |
| `room_goal` | 100 | Hacer espacio en unidades llenas – GB que deben quedar libres al final [1–100000]. El programa solo marca los juegos necesarios para ello. En unidades pequeñas pide como mucho el 90 %. (3.4.0) |
| `room_order` | `mix` | Hacer espacio en unidades llenas – Proponer primero: `mix` = Grandes y sin jugar hace mucho / `old` = Más tiempo sin jugar / `size` = Los más grandes / `hours` = Los que tienen menos horas propias (3.4.0) |
| `room_real` | sí | Hacer espacio en unidades llenas – Descontar antes mi idle. Solo se pueden descontar las sesiones que anotó este programa. Sin esto, un juego en idle ayer cuenta como jugado ayer. (3.4.0) |
| `room_rest` | 90 | Hacer espacio en unidades llenas – Se quedan los juegos jugados de verdad en los últimos … días (0 = da igual) [0–3650] (3.4.0) |
| `room_fresh` | 14 | Hacer espacio en unidades llenas – Los no probados se quedan … días tras instalarse o actualizarse [0–365] (3.4.0) |
| `room_hours` | 0 | Hacer espacio en unidades llenas – Se quedan los juegos con … horas propias o más (0 = da igual) [0–100000] (3.4.0) |
| `room_min_mb` | 1000 | Hacer espacio en unidades llenas – No proponer juegos de menos de … MB [0–1000000] (3.4.0) |
| `room_leftovers` | sí | Hacer espacio en unidades llenas – Contar primero lo que Steam olvidó. Caché de sombreadores, archivos de Workshop y descargas de juegos que ya no están instalados. En la pestaña de restos van a la papelera, y así se van menos juegos. (3.4.0) |
| `room_never` | `[]` | Hacer espacio en unidades llenas – No proponer nunca estos juegos. AppID separados por comas. La lista de la ventana y la app del celular tienen un botón para ello. (3.4.0) |
| `room_skip` | `""` | Hacer espacio en unidades llenas – Dejar en paz estas unidades. Por ejemplo D: o /media/games; varias, separadas por punto y coma. (3.4.0) |
| `room_every` | 60 | Hacer espacio en unidades llenas – Mirar cada … minutos [5–1440] (3.4.0) |
| `room_again` | 7 | Hacer espacio en unidades llenas – Recordar de nuevo tras … días (0 = solo una vez) [0–365] (3.4.0) |
| `room_desktop` | sí | Hacer espacio en unidades llenas – Mensaje en esta PC (3.4.0) |
| `room_phone` | sí | Hacer espacio en unidades llenas – Mensaje en el teléfono (3.4.0) |
| `diary_on` | sí | Diario de juego – Llevar el diario (3.4.1) |
| `diary_min` | 3 | Diario de juego – Las sesiones más cortas no cuentan (minutos) [0–120] (3.4.1) |
| `diary_gap` | 10 | Diario de juego – Una pausa de hasta … minutos sigue siendo la misma sesión [0–240]. Para un reinicio o un cierre inesperado. La pausa en sí no se cuenta. (3.4.1) |
| `diary_break` | 0 | Diario de juego – Recordarme una pausa tras … minutos (0 = nunca) [0–1440] (3.4.1) |
| `diary_limit` | 0 | Diario de juego – Avisarme cuando haya jugado … minutos en un día (0 = nunca) [0–1440] (3.4.1) |
| `diary_report` | `none` | Diario de juego – Enviar un resumen: `none` = Nunca / `week` = Cada semana, el lunes / `month` = Cada mes, el día uno (3.4.1) |
| `diary_max` | 24 | Diario de juego – Las sesiones más largas no cuentan (horas) [0–168]. Alguien olvidó cerrar el juego. 0 = todas las sesiones cuentan. (3.4.1) |
| `diary_day` | 0 | Diario de juego – Un día empieza a las … [0–12]. Con 5, una noche jugando hasta las cuatro pertenece a la víspera. (3.4.1) |
| `diary_never` | `[]` | Diario de juego – Fuera del diario. AppID separados por comas: por ejemplo, programas de Steam que están abiertos todo el día. (3.4.1) |
| `diary_keep` | 0 | Diario de juego – Olvidar las sesiones después de … días [0–36500]. 0 = guardarlas para siempre. Lo olvidado no se puede recuperar. (3.4.1) |
| `diary_break_again` | 30 | Diario de juego – … y otra vez cada … minutos (0 = solo una vez) [0–1440] (3.4.1) |
| `diary_hour` | 9 | Diario de juego – Resumen no antes de las … [0–23] (3.4.1) |
| `diary_desktop` | sí | Diario de juego – Mensaje en esta PC (3.4.1) |
| `diary_phone` | sí | Diario de juego – Mensaje en el teléfono (3.4.1) |
| `trophy_own` | desactivado | Vitrina de trofeos – Solo juegos sin ayuda de este programa. Deja fuera los juegos en los que el modo de logros funcionó alguna vez o que terminó, hasta donde recuerda el programa. (3.4.3) |
| `trophy_on` | desactivado | Vitrina de trofeos – Buscar nuevos automáticamente (3.4.3) |
| `trophy_hours` | 24 | Vitrina de trofeos – Mirar cada … horas [1–336] (3.4.3) |
| `trophy_tell` | `none` | Vitrina de trofeos – Avisar cuando llegue uno raro: `none` = Nunca / `own` = Solo juegos sin ayuda de este programa / `all` = Todos los juegos (3.4.3) |
| `trophy_rare` | 5 | Vitrina de trofeos – Raro para un aviso: hasta un … % de los jugadores [0.1–50] (3.4.3) |
| `trophy_secret` | sí | Vitrina de trofeos – Mostrar el texto de los logros ocultos (3.4.3) |
| `trophy_zero` | sí | Vitrina de trofeos – Contar los logros con 0.0 %. Steam también pone 0.0 % cuando un logro es muy nuevo o sus cifras fallan. (3.4.3) |
| `trophy_per_game` | 0 | Vitrina de trofeos – Como máximo … por juego en la lista [0–50]. 0 = los 50 más raros de cada juego. Las sumas siempre los cuentan todos. (3.4.3) |
| `trophy_most` | 0 | Vitrina de trofeos – Dejar fuera juegos con más de … logros [0–10000]. 0 = sin límite. Algunos juegos regalan miles por nada. (3.4.3) |
| `trophy_skip` | `[]` | Vitrina de trofeos – Dejar fuera estos juegos. AppID separados por comas. No cuentan ni en la lista ni en las sumas. (3.4.3) |
| `trophy_days` | 30 | Vitrina de trofeos – Volver a leer los porcentajes tras … días [1–365]. Entretanto solo se pregunta por juegos con logros nuevos. En una biblioteca grande eso ahorra mucha espera. (3.4.3) |
| `trophy_batch` | 50 | Vitrina de trofeos – Juegos por consulta a Steam [5–100] (3.4.3) |
| `trophy_pause` | 1 | Vitrina de trofeos – Pausa entre dos consultas, segundos [0.5–30] (3.4.3) |
| `trophy_desktop` | sí | Vitrina de trofeos – Mensaje en esta PC (3.4.3) |
| `trophy_phone` | sí | Vitrina de trofeos – Mensaje en el teléfono (3.4.3) |
| `pile_on` | sí | Pila de la vergüenza – Vigilar la pila. Mira unas cuantas veces al día y anota una vez al día lo alta que es la pila, para el gráfico y los mensajes. No se pregunta nada a Steam. (3.4.4) |
| `pile_touch` | 15 | Pila de la vergüenza – Menos de … minutos jugados de verdad = sin tocar [0–600] (3.4.4) |
| `pile_rest` | 60 | Pila de la vergüenza – Abandonado a medias tras … días sin jugar [1–3650] (3.4.4) |
| `pile_time` | `main` | Pila de la vergüenza – Qué duración cuenta: `main` = Historia (recomendado) / `extra` = Historia con extras / `full` = Todo (100 %). Si falta, se usa la más cercana. Tus propias duraciones siempre ganan. (3.4.4) |
| `pile_done` | 100 | Pila de la vergüenza – Acabado a partir del … % de la duración [10–500]. Steam no dice si has visto los créditos, así que tienen que bastar las horas. Si un juego está mal, ponlo a mano en la lista. (3.4.4) |
| `pile_full` | sí | Pila de la vergüenza – Todos los logros = dominado. Solo si los has desbloqueado tú. No cuentan los juegos en los que este programa desbloqueó logros, ni los que nunca has jugado. (3.4.4) |
| `pile_guess` | 0 | Pila de la vergüenza – Juegos sin duración conocida: suponer … horas (0 = dejar abierto) [0–1000]. Vale para el tiempo restante y para “acabado”. Esas duraciones llevan un ~. (3.4.4) |
| `pile_igdb` | sí | Pila de la vergüenza – Preguntar a IGDB por las duraciones que faltan. Solo con tu propia clave gratuita de IGDB, la misma que para las duraciones de la biblioteca. Sin ella solo cuentan las guardadas y las tuyas. (3.4.4) |
| `pile_going` | sí | Pila de la vergüenza – Lo que estoy jugando ahora también está en la pila (3.4.4) |
| `pile_free` | desactivado | Pila de la vergüenza – Contar los juegos gratuitos (3.4.4) |
| `pile_family` | desactivado | Pila de la vergüenza – Contar los juegos prestados de la familia de Steam (3.4.4) |
| `pile_never` | `[]` | Pila de la vergüenza – Fuera de la pila. AppID separados por comas: por ejemplo, benchmarks y herramientas. (3.4.4) |
| `pile_order` | `near` | Pila de la vergüenza – Qué acabar a continuación: `near` = Primero el más avanzado / `short` = Primero el que antes se acaba / `old` = Primero el que más espera / `long` = Primero el más largo (3.4.4) |
| `pile_next_max` | 0 | Pila de la vergüenza – Proponer solo juegos con … horas restantes como máximo (0 = todos) [0–10000] (3.4.4) |
| `pile_pace` | 0 | Pila de la vergüenza – Juego … horas por semana (0 = calcularlo) [0–168]. Se calcula con tu diario de juego, o con las dos últimas semanas de Steam mientras el diario sea reciente. El idle no es jugar. (3.4.4) |
| `pile_pace_days` | 30 | Pila de la vergüenza – Calcularlo con los últimos … días [7–365] (3.4.4) |
| `pile_cheer` | desactivado | Pila de la vergüenza – Avisarme cuando haya acabado un juego (3.4.4) |
| `pile_report` | `none` | Pila de la vergüenza – Enviar un resumen: `none` = Nunca / `week` = Cada semana, el lunes / `month` = Cada mes, el día uno (3.4.4) |
| `pile_hour` | 9 | Pila de la vergüenza – Resumen no antes de las … [0–23] (3.4.4) |
| `pile_desktop` | sí | Pila de la vergüenza – Mensaje en esta PC (3.4.4) |
| `pile_phone` | sí | Pila de la vergüenza – Mensaje en el teléfono (3.4.4) |
| `gone_on` | sí | Ya no se vende – Vigilar la tienda automáticamente. Solo así se sabe qué día desaparece un juego. Cuesta una consulta a Steam por cada 200 juegos, sin clave ni inicio de sesión. (3.4.7) |
| `gone_tell` | `none` | Ya no se vende – Enviar un mensaje: `none` = Nunca / `gone` = Cuando desaparece un juego / `both` = Cuando uno desaparece o vuelve (3.4.7) |
| `gone_order` | `newest` | Ya no se vende – Orden de la lista: `newest` = Primero lo último que desapareció / `name` = Por nombre / `hours` = Primero los más jugados (3.4.7) |
| `gone_wishes` | desactivado | Ya no se vende – Vigilar también mi lista de deseados. Lo que desaparece ahí ya no lo puedes comprar en Steam. Esos juegos llevan un corazón en la lista. (3.4.7) |
| `gone_elsewhere` | sí | Ya no se vende – Comprobar si aún se vende en otro país. Pregunta por los juegos que faltan en la tienda de EE. UU. (en EE. UU., la británica). Lo que se vende allí aparece como "no en tu país". Tu país es el que está ajustado para la lista de deseados. (3.4.7) |
| `gone_apps` / `gone_tools` | no / no | Ya no se vende – También programas / También herramientas (4.0.6) |
| `gone_demos` | no | Ya no se vende – También demos y versiones de prueba. Nunca se vendieron por separado. Si la página ya no existe, solo el nombre dice qué era, por ejemplo "Playtest" o "Demo". (4.0.6) |
| `gone_family` | desactivado | Ya no se vende – Contar los juegos prestados de la familia de Steam (3.4.7) |
| `gone_sure` | 12 | Ya no se vende – Mirar otra vez tras … horas antes de contarlo [0–72]. La tienda de Steam tiene un mal día de vez en cuando. 0 = cuenta la primera mirada. (3.4.7) |
| `gone_hours` | 24 | Ya no se vende – Mirar cada … horas [6–336] (3.4.7) |
| `gone_batch` | 200 | Ya no se vende – Juegos por consulta a Steam [20–200] (3.4.7) |
| `gone_pause` | 2 | Ya no se vende – Pausa entre dos consultas, segundos [0.5–30] (3.4.7) |
| `gone_skip` | `[]` | Ya no se vende – Dejar fuera estos juegos. AppID separados por comas. No cuentan ni en la lista ni en las sumas. (3.4.7) |
| `gone_desktop` | sí | Ya no se vende – Mensaje en esta PC (3.4.7) |
| `gone_phone` | sí | Ya no se vende – Mensaje en el teléfono (3.4.7) |
| `addon_on` | sí | DLC de tus juegos – Mantener los precios al día por sí solo. Una consulta a Steam por cada 200 juegos y cada 200 DLC, sin clave ni inicio de sesión. (3.4.9) |
| `addon_tell` | `none` | DLC de tus juegos – Enviar un mensaje: `none` = Nunca / `sale` = Cuando un DLC que falta está en oferta / `new` = Cuando hay un DLC nuevo / `both` = Ambos (3.4.9) |
| `addon_cut` | 50 | DLC de tus juegos – Desde este descuento en % [1–100] (3.4.9) |
| `addon_max` | 0 | DLC de tus juegos – Solo hasta este precio (0 = cualquiera) [0–1000]. En la moneda de tu tienda. Solo cuenta para los avisos, la lista siempre lo muestra todo. (3.4.9) |
| `addon_order` | `cut` | DLC de tus juegos – Orden de la lista: `cut` = Mayor descuento primero / `price` = Más barato primero / `name` = Por nombre / `game` = Por juego / `newest` = Lanzamiento más reciente primero (3.4.9) |
| `addon_games_order` | `near` | DLC de tus juegos – Orden de los juegos: `near` = Primero donde menos falta / `cost` = Primero el más barato de completar / `name` = Por nombre / `hours` = Primero los más jugados (3.4.9) |
| `addon_music` | sí | DLC de tus juegos – Contar las bandas sonoras (3.4.9) |
| `addon_soon` | desactivado | DLC de tus juegos – Mostrar también los DLC anunciados (3.4.9) |
| `addon_off` | desactivado | DLC de tus juegos – Mostrar también los DLC que no se venden. Nunca cuentan como faltantes, porque así nadie podría completar un juego. (3.4.9) |
| `addon_family` | desactivado | DLC de tus juegos – Contar los juegos prestados de la familia de Steam (3.4.9) |
| `addon_played` | 0 | DLC de tus juegos – Solo juegos con al menos … horas [0–10000] (3.4.9) |
| `addon_hours` | 24 | DLC de tus juegos – Mirar cada … horas [6–336] (3.4.9) |
| `addon_days` | 7 | DLC de tus juegos – Buscar DLC nuevos cada … días [1–90] (3.4.9) |
| `addon_batch` | 200 | DLC de tus juegos – Juegos por consulta a Steam [20–200] (3.4.9) |
| `addon_pause` | 2 | DLC de tus juegos – Pausa entre dos consultas, segundos [0.5–30] (3.4.9) |
| `addon_skip` | `[]` | DLC de tus juegos – Dejar fuera estos juegos. AppID de juegos o de DLC sueltos, separados por comas. No cuentan ni en la lista ni en las sumas. (3.4.9) |
| `addon_desktop` | sí | DLC de tus juegos – Mensaje en esta PC (3.4.9) |
| `addon_phone` | sí | DLC de tus juegos – Mensaje en el teléfono (3.4.9) |
| `lo_on` | sí | Parámetros de lanzamiento – Mirar por su cuenta. Lee ese único archivo de esta PC. No se pregunta nada a Steam. (3.5.0) |
| `lo_auto` | sí | Parámetros de lanzamiento – Escribir los cambios en cuanto Steam esté cerrado. Desactivado: esperan hasta que presiones “Escribir ahora”. Steam nunca se cierra para esto. (3.5.0) |
| `lo_notice` | sí | Parámetros de lanzamiento – Anotar lo que se cambia fuera de este programa. Sin esto no se puede recuperar nada de lo que Steam haya olvidado. (3.5.0) |
| `lo_order` | `name` | Parámetros de lanzamiento – Orden de la lista: `name` = Por nombre / `hours` = Primero los más jugados / `changed` = Los últimos cambios primero (3.5.0) |
| `lo_minutes` | 60 | Parámetros de lanzamiento – Mirar cada … minutos [5–1440] (3.5.0) |
| `lo_wait` | 10 | Parámetros de lanzamiento – Esperar … segundos tras cerrarse Steam [0–120] (3.5.0) |
| `lo_hints` | sí | Parámetros de lanzamiento – Avisar de lo que parece un descuido. Unas comillas sin cerrar, una palabra repetida, falta %command%. Solo son pistas: lo que entiende un juego solo lo sabe él. (3.5.0) |
| `lo_tools` | desactivado | Parámetros de lanzamiento – También lo que no está en tu biblioteca. Los juegos reembolsados y las herramientas suelen dejar sus parámetros. Steam solo da aquí su número. (3.5.0) |
| `lo_keep` | 365 | Parámetros de lanzamiento – Guardar los cambios … días (0 = siempre) [0–3650] (3.5.0) |
| `lo_backups` | 10 | Parámetros de lanzamiento – Copias del archivo de Steam [1–50]. Se hace una antes de cada escritura. Si hay más, se va la más antigua. (3.5.0) |
| `lo_desktop` | sí | Parámetros de lanzamiento – Mensaje en esta PC (3.5.0) |
| `lo_templates` | `["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"]` | Parámetros de lanzamiento – Guardar como plantilla (3.5.0) |
| `players_on` | sí | Número de jugadores – Mirar automáticamente. Steam responde sobre un solo juego por pregunta. Por eso una biblioteca grande se consulta en pequeñas tandas a lo largo del día, sin clave ni inicio de sesión. (3.5.2) |
| `players_hours` | 24 | Número de jugadores – Mirar cada … horas [3–336] (3.5.2) |
| `players_tell` | `none` | Número de jugadores – Enviar un mensaje: `none` = Nunca / `wake` = Cuando un juego despierta / `fall` = Cuando un juego se duerme / `both` = Ambas cosas (3.5.2) |
| `players_order` | `most` | Número de jugadores – Orden de la lista: `most` = Más jugadores primero / `least` = Menos jugadores primero / `change` = Mayor diferencia primero / `name` = Por nombre / `hours` = Primero los más jugados (3.5.2) |
| `players_tiny` | 20 | Número de jugadores – Casi nadie: menos de … jugadores [2–1000] (3.5.2) |
| `players_big` | 10000 | Número de jugadores – Lleno: desde … jugadores [100–1000000] (3.5.2) |
| `players_rise` | 200 | Número de jugadores – Despierta: al menos un … % más de lo habitual [20–5000] (3.5.2) |
| `players_fall` | 70 | Número de jugadores – Se duerme: al menos un … % menos de lo habitual [20–95] (3.5.2) |
| `players_least` | 50 | Número de jugadores – … y en al menos tantos jugadores [1–100000]. Si no, pasar de un jugador a cuatro sería una avalancha del 300 %. (3.5.2) |
| `players_days` | 14 | Número de jugadores – Lo habitual es la mediana de los últimos … días [3–60]. El programa necesita tres días propios antes de poder decir qué es lo habitual en un juego. (3.5.2) |
| `players_sure` | 3 | Número de jugadores – Solo cuenta si sigue así tras … horas [0–72]. A las cuatro de la mañana todos los juegos están tranquilos. 0 = cuenta la primera mirada. (3.5.2) |
| `players_played` | desactivado | Número de jugadores – Solo juegos a los que jugué (3.5.2) |
| `players_apps` / `players_tools` / `players_demos` | no / no / no | Número de jugadores – También programas / También herramientas / También demos (4.0.6) |
| `players_family` | sí | Número de jugadores – Contar los juegos prestados de la familia de Steam (3.5.2) |
| `players_skip` | `[]` | Número de jugadores – Dejar fuera estos juegos. AppID separados por comas. No cuentan ni en la lista ni en las sumas. (3.5.2) |
| `players_batch` | 200 | Número de jugadores – Juegos por consulta [20–2000]. Una consulta automática pregunta por esa cantidad de juegos y los siguientes van 15 minutos después. El botón pregunta por todos. (3.5.2) |
| `players_pause` | 1.5 | Número de jugadores – Pausa entre dos consultas, segundos [0.5–30] (3.5.2) |
| `players_keep` | 60 | Número de jugadores – Guardar las cifras diarias durante … días [7–365] (3.5.2) |
| `players_desktop` | sí | Número de jugadores – Mensaje en esta PC (3.5.2) |
| `players_phone` | sí | Número de jugadores – Mensaje en el teléfono (3.5.2) |
| `cl_on` | sí | Partidas en Steam Cloud – Mantener la lista al día. Necesita el inicio de sesión web de los paquetes gratuitos y una sola consulta a Steam cada vez. (3.5.3) |
| `cl_days` | 3 | Partidas en Steam Cloud – Mirar cada … días [1–90] (3.5.3) |
| `cl_copy` | desactivado | Partidas en Steam Cloud – Copiar sin pedirlo los archivos nuevos y cambiados. La primera vez puede tardar: cada juego cuesta una consulta y cada archivo una descarga. (3.5.3) |
| `cl_dir` | `""` | Partidas en Steam Cloud – Carpeta para las copias. Vacío = “Steam-Cloud” en tus documentos. Cada juego recibe su propia carpeta. (3.5.3) |
| `cl_scope` | `all` | Partidas en Steam Cloud – Qué juegos: `all` = Todos los que tienen archivos en la nube / `only` = Solo los de la lista / `except` = Todos menos los de la lista / `absent` = Solo juegos no instalados en esta PC (3.5.3) |
| `cl_games` | `[]` | Partidas en Steam Cloud – Lista de juegos (AppID). Números separados por comas, por ejemplo 620, 440. La AppID está en la dirección de la página de la tienda. (3.5.3) |
| `cl_hidden` | desactivado | Partidas en Steam Cloud – Copiar también los archivos de juegos ocultos. Su nombre quedaría entonces a la vista de todos en una carpeta. (3.5.3) |
| `cl_keep` | 3 | Partidas en Steam Cloud – Versiones antiguas que guardar por archivo [0–50]. Están en la carpeta “_old” del juego. 0 = la versión nueva sustituye a la antigua. (3.5.3) |
| `cl_recheck` | 14 | Partidas en Steam Cloud – Volver a mirar cada juego tras … días [1–365]. La lista de Steam solo muestra la cantidad y el tamaño redondeado. Así se encuentra también un archivo que cambió sin crecer. (3.5.3) |
| `cl_file_mb` | 500 | Partidas en Steam Cloud – Omitir archivos de más de … MB [1–10000] (3.5.3) |
| `cl_free_mb` | 1000 | Partidas en Steam Cloud – Dejar al menos … MB libres en la unidad (0 = no comprobar) [0–1000000] (3.5.3) |
| `cl_pause` | 1 | Partidas en Steam Cloud – Pausa entre dos consultas, segundos [0.5–30] (3.5.3) |
| `cl_order` | `size` | Partidas en Steam Cloud – Orden de la lista: `size` = Los más grandes primero / `name` = Por nombre / `files` = Más archivos primero / `copied` = Copiados más recientes primero (3.5.3) |
| `cl_tell` | `trouble` | Partidas en Steam Cloud – Avisos sobre archivos copiados: `trouble` = Solo si algo falló / `all` = Siempre que se haya copiado algo / `none` = Nunca (3.5.3) |
| `cl_desktop` | sí | Partidas en Steam Cloud – Mensaje en esta PC (3.5.3) |
| `cl_phone` | sí | Partidas en Steam Cloud – Mensaje en el teléfono (3.5.3) |
| `jot_tell` | `none` | Notas de juegos – Recordarme: `none` = Nunca / `start` = Al empezar un juego / `stop` = Al terminar un juego / `both` = Ambas cosas. Al empezar un juego aparece su nota y al terminar se te pregunta dónde lo dejaste. Los juegos que este programa mantiene abiertos no cuentan. (3.5.5) |
| `jot_scale` | `stars` | Notas de juegos – Puntuación en: `stars` = Cinco estrellas, con medias / `ten` = 1 a 10 / `hundred` = 1 a 100 (3.5.5) |
| `jot_order` | `changed` | Notas de juegos – Orden de la lista: `changed` = Últimos cambios primero / `name` = Por nombre / `rating` = Mejor puntuación primero / `hours` = Primero los más jugados (3.5.5) |
| `jot_pinned` | desactivado | Notas de juegos – Recordar solo los juegos fijados (3.5.5) |
| `jot_known` | desactivado | Notas de juegos – Al terminar, preguntar solo si el juego ya tiene una nota (3.5.5) |
| `jot_after` | 10 | Notas de juegos – Preguntar solo tras tantos minutos de juego [0–600] (3.5.5) |
| `jot_again` | 60 | Notas de juegos – Mostrar la misma nota de nuevo tras … minutos como pronto [0–1440] (3.5.5) |
| `jot_show` | 300 | Notas de juegos – Caracteres de la nota en un aviso [20–1000] (3.5.5) |
| `jot_never` | `[]` | Notas de juegos – No recordar nunca estos juegos (AppID separados por comas) (3.5.5) |
| `jot_desktop` | sí | Notas de juegos – Mensaje en esta PC (3.5.5) |
| `jot_phone` | desactivado | Notas de juegos – Mensaje en el teléfono. El aviso nombra el juego y dice que hay una nota. Lo que escribiste no aparece. (3.5.5) |
| `shops_on` | desactivado | Juegos de otras tiendas – Leer las listas automáticamente. Solo hace falta para los mensajes. Sin esto, los archivos se leen al abrir la página. (3.5.6) |
| `shops_hours` | 24 | Juegos de otras tiendas – Mirar cada … horas [1–336] (3.5.6) |
| `shops_tell` | `none` | Juegos de otras tiendas – Enviar un mensaje: `none` = Nunca / `double` = Cuando tengo un juego por duplicado / `wish` = Cuando ya tengo un deseado en otra tienda / `both` = Ambas cosas (3.5.6) |
| `shops_order` | `name` | Juegos de otras tiendas – Orden de la lista: `name` = Por nombre / `shop` = Por tienda / `hours` = Primero los más jugados (3.5.6) |
| `shops_epic` | sí | Juegos de otras tiendas – Epic Games Launcher. Conoce tus juegos instalados y normalmente también el resto de tu biblioteca de Epic. (3.5.6) |
| `shops_galaxy` | sí | Juegos de otras tiendas – GOG Galaxy (3.5.6) |
| `shops_linked` | sí | Juegos de otras tiendas – También lo vinculado a GOG Galaxy. Si has vinculado Epic, Xbox, Ubisoft u otras en Galaxy, sus juegos también aparecen. Steam queda fuera. (3.5.6) |
| `shops_heroic` | sí | Juegos de otras tiendas – Heroic Games Launcher. Conoce Epic, GOG y Amazon, también en Linux y Mac. (3.5.6) |
| `shops_amazon` | sí | Juegos de otras tiendas – Amazon Games (3.5.6) |
| `shops_loose` | sí | Juegos de otras tiendas – Ignorar la edición al comparar. "Ultimate Edition" o "GOTY" tras el nombre no cuenta. Esas coincidencias llevan "probablemente". Las remasterizaciones siguen siendo juegos aparte. (3.5.6) |
| `shops_family` | desactivado | Juegos de otras tiendas – Contar los juegos prestados de la familia de Steam (3.5.6) |
| `shops_wishes` | sí | Juegos de otras tiendas – Comparar con mi lista de deseados de Steam. Usa la lista de deseados tal como este programa la leyó por última vez; no se pregunta a Steam. (3.5.6) |
| `shops_apart` | `[]` | Juegos de otras tiendas – No comparar nunca estos juegos. Nombres separados por comas, para juegos que se llaman igual por casualidad. Un clic derecho en la lista hace lo mismo. (3.5.6) |
| `shops_desktop` | sí | Juegos de otras tiendas – Mensaje en esta PC (3.5.6) |
| `shops_phone` | sí | Juegos de otras tiendas – Mensaje en el teléfono (3.5.6) |
| `comp_on` | sí | Programas para tus juegos – Iniciar y cerrar los programas automáticamente. Desactivado: ya no se inicia nada. Lo que está abierto aún se cierra tras el juego. (3.5.8) |
| `comp_linger` | 15 | Programas para tus juegos – Esperar tras el juego (segundos) [0–600]. Si un juego falla o se reinicia en ese tiempo, los programas siguen abiertos. (3.5.8) |
| `comp_grace` | 10 | Programas para tus juegos – Tiempo para cerrarse (segundos) [1–120]. Después cuenta como no cerrado. A la fuerza solo donde lo hayas elegido para el programa. (3.5.8) |
| `comp_keep` | 100 | Programas para tus juegos – Entradas en el historial (0 = ninguna) [0–1000] (3.5.8) |
| `comp_tell` | `trouble` | Programas para tus juegos – Enviar un mensaje: `none` = Nunca / `trouble` = Solo si algo falla / `all` = En cada inicio y cierre (3.5.8) |
| `comp_never` | `[]` | Programas para tus juegos – Juegos que nunca inician un programa (AppID separados por comas) (3.5.8) |
| `comp_desktop` | sí | Programas para tus juegos – Mensaje en esta PC (3.5.8) |
| `comp_phone` | desactivado | Programas para tus juegos – Mensaje en el teléfono (3.5.8) |
| `mods_on` | sí | Mods de Workshop – Vigilar mis mods. Una consulta a Steam por cada 100 mods, sin clave ni inicio de sesión. (3.5.9) |
| `mods_hours` | 12 | Mods de Workshop – Mirar cada … horas [1–336] (3.5.9) |
| `mods_fresh` | 14 | Mods de Workshop – Cuenta como recién actualizado durante … días [1–365] (3.5.9) |
| `mods_sure` | 6 | Mods de Workshop – Avisar de un mod desaparecido solo tras … horas [0–72]. Para entonces, una segunda mirada tiene que decir lo mismo. Algunos autores solo ocultan un mod un momento mientras trabajan en él. (3.5.9) |
| `mods_skip` | `[]` | Mods de Workshop – Dejar fuera los mods de estos juegos. Números separados por comas, por ejemplo 620, 440. La AppID está en la dirección de la página de la tienda. (3.5.9) |
| `mods_copy` | desactivado | Mods de Workshop – Copiar sin pedirlo los mods nuevos y cambiados. Necesita otra vez tanto espacio como los propios mods. La lista muestra cuánto es. (3.5.9) |
| `mods_dir` | `` | Mods de Workshop – Carpeta para las copias. Vacío = “Steam-Workshop” en tus documentos. Dentro, una carpeta por juego y, en ella, una por mod. (3.5.9) |
| `mods_scope` | `all` | Mods de Workshop – De qué juegos copiar los mods: `all` = Todos los juegos con mods / `only` = Solo los de la lista / `except` = Todos menos los de la lista (3.5.9) |
| `mods_games` | `[]` | Mods de Workshop – Lista de juegos (AppID). Números separados por comas, por ejemplo 620, 440. La AppID está en la dirección de la página de la tienda. (3.5.9) |
| `mods_gone_only` | desactivado | Mods de Workshop – Copiar solo los mods desaparecidos. Ahorra mucho espacio, pero Steam puede ser más rápido y borrar los archivos antes de que el programa lo note. (3.5.9) |
| `mods_hidden` | desactivado | Mods de Workshop – Copiar también los mods de juegos ocultos. Su nombre quedaría entonces a la vista de todos en una carpeta. (3.5.9) |
| `mods_keep` | 1 | Mods de Workshop – Versiones antiguas que guardar por mod [0–20]. Están en la carpeta “_old” del juego: el camino de vuelta cuando una actualización rompe tu partida. 0 = la versión nueva sustituye a la antigua. (3.5.9) |
| `mods_item_mb` | 5000 | Mods de Workshop – Omitir los mods de más de … MB [1–200000] (3.5.9) |
| `mods_free_mb` | 5000 | Mods de Workshop – Dejar al menos … MB libres en la unidad (0 = no comprobar) [0–1000000] (3.5.9) |
| `mods_order` | `state` | Mods de Workshop – Orden de la lista: `state` = Primero lo que necesita atención / `changed` = Lo último cambiado primero / `name` = Por nombre / `game` = Por juego / `size` = Los más grandes primero (3.5.9) |
| `mods_tell` | `none` | Mods de Workshop – Avisos sobre mods: `none` = Nunca / `gone` = Solo cuando uno ha desaparecido / `update` = Solo sobre actualizaciones / `both` = Sobre ambas cosas (3.5.9) |
| `mods_desktop` | sí | Mods de Workshop – Mensaje en esta PC (3.5.9) |
| `mods_phone` | sí | Mods de Workshop – Mensaje en el teléfono (3.5.9) |
| `dl_on` | sí | Descargas de Steam – Vigilar las descargas de Steam. Lee lo que Steam escribe de todos modos en esta PC y lleva una lista de lo terminado. No se pregunta nada a Steam por internet. (3.4.6) |
| `dl_yield` | desactivado | Descargas de Steam – El idle se aparta para las descargas. Solo cuando Steam retiene una descarga porque hay idle. El tiempo de juego, los logros y las tarjetas se pausan hasta que todo esté descargado y luego siguen solos. Si permites en Steam las descargas mientras juegas, no hace falta. (3.4.6) |
| `dl_power` | `wait` | Descargas de Steam – Descargas y suspensión de la PC: `off` = No tienen nada que ver / `wait` = La PC sigue despierta hasta que todo esté descargado (recomendado) / `alone` = … y las descargas por sí solas también pueden apagarla después. Lo que pasa al final lo decides en “Suspensión de la PC”; mientras no elijas nada ahí, la PC solo sigue despierta. Las descargas que pausaste o que Steam programó para más tarde no cuentan. (3.4.6) |
| `dl_tell` | `none` | Descargas de Steam – Avisar cuando algo termine: `none` = Nunca / `each` = Cada juego / `all` = Una vez, cuando esté todo (3.4.6) |
| `dl_held` | desactivado | Descargas de Steam – Avisar cuando Steam retenga una descarga (3.4.6) |
| `dl_unit` | `bytes` | Descargas de Steam – Mostrar la velocidad en: `bytes` = MB/s / `bits` = Mbit/s (3.4.6) |
| `dl_held_after` | 10 | Descargas de Steam – Actuar tras … minutos retenida [1–1440] (3.4.6) |
| `dl_yield_max` | 120 | Descargas de Steam – Apartarse como máximo … minutos [5–1440]. Después el idle sigue y solo se aparta otra vez para otra descarga. Si aun así no se descarga nada, sigue a los 15 minutos. (3.4.6) |
| `dl_yield_from` | 0 | Descargas de Steam – Apartarse solo desde las … h [0–23] (3.4.6) |
| `dl_yield_to` | 0 | Descargas de Steam – … hasta las … h [0–23]. Dos veces la misma hora significa todo el día. (3.4.6) |
| `dl_every` | 15 | Descargas de Steam – Mientras haya algo pendiente: mirar cada … segundos [5–600] (3.4.6) |
| `dl_calm` | 60 | Descargas de Steam – Si no: mirar cada … segundos [10–3600] (3.4.6) |
| `dl_min_mb` | 0 | Descargas de Steam – Avisar solo a partir de … MB [0–1000000] (3.4.6) |
| `dl_tools` | desactivado | Descargas de Steam – Contar las herramientas de Steam (Proton, redistribuibles) (3.4.6) |
| `dl_never` | `[]` | Descargas de Steam – Ignorar estos juegos. AppID separados por comas. Ni se muestran ni se avisan, y el idle no se aparta para ellos. (3.4.6) |
| `dl_keep` | 365 | Descargas de Steam – Conservar la lista … días (0 = para siempre) [0–3650] (3.4.6) |
| `dl_desktop` | sí | Descargas de Steam – Mensaje en esta PC (3.4.6) |
| `dl_phone` | sí | Descargas de Steam – Mensaje en el teléfono (3.4.6) |
| `savegame_ludusavi`, `savegame_ludusavi_scope`, `_save` / `_config` / `_untagged` / `_other_os` / `_proton` / `_registry` / `_cloud`, `_max_files` / `_max_mb`, `_extra_roots`, `_url` | true, library, true/true/true/false/true/true/true, 20000/4096, [], "" | partidas guardadas (Ludusavi, 1.3.9) |
| `savegame_nonsteam` | true | Buscar también sus partidas (recomendado) (2.5.5) |
| `savegame_nonsteam_shortcuts` | true | Juegos que añadiste tú a Steam (2.5.5) |
| `savegame_nonsteam_hidden` | true | También los ocultos en Steam (2.5.5) |
| `savegame_nonsteam_unknown` | true | Mostrarlos aunque no se conozca dónde guardan (2.5.5) |
| `savegame_nonsteam_match` | carpeta | Encontrar en la base de datos (2.5.5) |
| `savegame_nonsteam_steam_places` | false | Comprobar también los lugares propios de la versión de Steam (2.5.5) |
| `savegame_nonsteam_folders` | [] | Carpetas con otros juegos (separadas por ;) (2.5.5) |
| `savegame_own_games` | [] | Juegos propios (2.5.5) |
| `savegame_registry_machine` | true | También claves de todos los usuarios de la PC (restaurarlas requiere permisos de administrador) (2.5.5) |
| `savegame_registry_mode` | merge | Al restaurar (2.5.5) |
| `savegame_registry_max_kb` | 10240 | Freno de seguridad: máximo de KB por juego (2.5.5) |
| `save_editor_backup` / `_backup_keep` / `_full_backup`, `_confirm`, `_keep_types`, `_check_changed`, `_decompress`, `_hex_fallback`, `_max_mb`, `_sqlite_rows`, `_case` / `_regex` / `_keys` / `_values` / `_whole`, `_hex_width`, `_endian`, `_json_indent`, `_encoding`, `_registry`, `_list_all`, `_format_map` | true / 20 / false, true, true, true, true, true, 64, 5000, false/false/true/true/false, 16, little, auto, auto, true, false, "" | editor de partidas (1.4.1) |
| `savetab_show`, `_autoscan`, `_extra`, `_backups`, `_sort`, `_double` | all, true, true, true, name, edit | 💾 Partidas (1.4.7) |
| `cheats_prefer`, `_only_library`, `_confirm`, `_verify`, `_clamp`, `_check_running`, `_group_digits`, `_mod_updates`, `_own_file` | true, false, true, true, true, true, true, true, "" | Partidas guardadas en texto claro, menú de trucos y mods (1.5.7) |
| `collections_rules` / `collections_prefix` | `tag`, `playtime` / `SIA · ` | ordenar colecciones |
| `collections_auto_rules` | [] | reglas automáticas propias para colecciones (1.5.3) |
| `collections_min_size` | 2 | colección más pequeña de las reglas integradas (1.5.3) |
| `store_search_facts_limit` | 200 | juegos consultados por clic en “Cargar tiempos y ProtonDB” en la búsqueda de la tienda (1.9.0) |
| `proton_cache_days` | 30 | días hasta volver a preguntar a ProtonDB por un juego (1.9.0) |
| `proton_pause_ms` | 300 | pausa entre dos preguntas a ProtonDB en milisegundos (1.9.0) |
| `bundles_auto` | sí | Actualizar automáticamente cuando la lista sea antigua (2.1.1) |
| `bundles_cache_hours` | 24 | Antigua tras (horas) (2.1.1) |
| `bundles_full_days` | 14 | Recorrer todos los números de nuevo tras (días) (2.1.1) |
| `bundles_pause_ms` | 500 | Pausa entre dos preguntas (ms) (2.1.1) |
| `bundles_limit` | 5000 | Filas mostradas como máximo (0 = todas, recomendado 5000) (2.1.1) |
| `bundles_double` | store | Doble clic (2.1.1) |
| `cart_max_items` | 50 | Como máximo por clic (2.1.1) |
| `cart_batch` | 10 | Enviados juntos (2.1.1) |
| `cart_pause_ms` | 1000 | Pausa entre dos envíos (ms) (2.1.1) |
| `cart_confirm` | sí | Mostrar antes la lista con los precios de hoy (2.1.1) |
| `cart_warn_total` | 50 | Preguntar otra vez a partir de (€, 0 = nunca) (2.1.1) |
| `cart_unmark` | sí | Quitar las marcas después (2.1.1) |
| `cart_open` | browser | Después (2.1.1) |
| `pkgs_on` | desactivado | Guardar en caché todo el catálogo de paquetes (2.1.9) |
| `pkgs_scope` | hidden | Cantidad (2.1.9) |
| `pkgs_stream` | sí | Actualizar los paquetes modificados con la lista de cambios de Steam (2.1.9) |
| `pkgs_minutes` | 5 | Mirar la lista de cambios cada (minutos) (2.1.9) |
| `pkgs_full_days` | 30 | Recorrerlo todo de nuevo después de (días) (2.1.9) |
| `pkgs_recent` | 100000 | Números más recientes en la pasada corta (2.1.9) |
| `pkgs_pause_ms` | 500 | Pausa entre dos preguntas (ms) (2.1.9) |
| `pkgs_single` | desactivado | Mostrar también los paquetes de un solo juego en la búsqueda de paquetes (2.1.9) |
| `mkt_on` | desactivado | Guardar todo el mercado de Steam en la caché (2.3.8) |
| `mkt_scope` | todos | Qué cargar (2.3.8) |
| `mkt_auto` | sí | Actualizar automáticamente (2.3.8) |
| `mkt_days` | 7 | Actualizar cada (días) (2.3.8) |
| `mkt_pause` | 5 | Pausa entre dos preguntas (segundos) (2.3.8) |
| `mkt_rest_minutes` | 5 | Pausa tras “demasiadas solicitudes” (minutos, se duplica cada vez) (2.3.8) |
| `mkt_only` | "" | Solo estos juegos (AppID) (2.3.8) |
| `mkt_skip` | "" | Omitir estos juegos (AppID) (2.3.8) |
| `mkt_points` | 60 | Precios anteriores que guardar por artículo (2.3.8) |
| `mkt_results` | 1000 | Máximo de resultados mostrados (2.3.8) |
| `mkt_convert` | sí | Convertir los precios a mi moneda (2.3.8) |
| `mh_on` | desactivado | Cargar el historial de precios de todos los artículos (2.4.4) |
| `mh_scope` | todos | Qué cargar (2.4.4) |
| `mh_own_first` | sí | Mis propios artículos antes que todo lo demás (2.4.4) |
| `mh_order` | offers | Qué va primero (2.4.4) |
| `mh_days` | 0 | Volver a pedir un historial a Steam (2.4.4) |
| `mh_keep_days` | 0 | Cuánto historial conservar (2.4.4) |
| `mh_min_offers` | 0 | Solo artículos con al menos estas ofertas (2.4.4) |
| `mh_min_price` | 0.0 | Solo artículos a partir de este precio (dólares) (2.4.4) |
| `mh_only` | "" | Solo estos juegos (AppID) (2.4.4) |
| `mh_skip` | "" | Omitir estos juegos (AppID) (2.4.4) |
| `mh_pause` | 8 | Pausa entre dos preguntas (segundos) (2.4.4) |
| `mh_adapt` | sí | Ir más despacio por sí solo tras “demasiadas solicitudes” (2.4.4) |
| `mh_rest_minutes` | 5 | Pausa tras “demasiadas solicitudes” (minutos, se duplica cada vez) (2.4.4) |
| `mh_cap_gb` | 10 | Tamaño máximo de este archivo (GB) (2.4.4) |
| `mh_min_free_gb` | 5 | Dejar siempre libre en la unidad (GB) (2.4.4) |
| `swap_need` | missing | Cambiar tarjetas – Recibes (2.6.5) |
| `swap_fair` | missing | Cambiar tarjetas – La otra persona recibe (2.6.5) |
| `swap_keep` | 1 | Cambiar tarjetas – Cuántas de cada tarjeta te quedas (2.6.5) |
| `swap_max` | 20 | Cambiar tarjetas – Máximo de cambios por oferta (0 = todos) (2.6.5) |
| `swap_foil` | sí | Cambiar tarjetas – Cambiar también tarjetas brillantes (solo brillante por brillante) (2.6.5) |
| `swap_skip_full` | sí | Cambiar tarjetas – Omitir insignias que ya están al nivel máximo (2.6.5) |
| `swap_keep_theirs` | 1 | Cambiar tarjetas – Cuántas de cada tarjeta se queda la otra persona (2.6.5) |
| `swap_max_loss` | 0.0 | Cambiar tarjetas – Tu tarjeta puede valer como máximo esto más (0 = da igual) (2.6.5) |
| `swap_skip_games` | – | Cambiar tarjetas – Omitir estos juegos (AppID) (2.6.5) |
| `swap_remember_days` | 3 | Cambiar tarjetas – Reservar las tarjetas de una oferta abierta tantos días (0 = no) (2.6.5) |
| `swap_most` | 50 | Cambiar tarjetas – Máximo de personas por búsqueda (0 = todas) (2.6.5) |
| `swap_pause` | 8 | Cambiar tarjetas – Pausa entre dos preguntas (segundos) (2.6.5) |
| `swap_login` | desactivado | Cambiar tarjetas – Leer con tu sesión (muestra también inventarios solo para amigos) (2.6.5) |
| `swap_fill` | sí | Cambiar tarjetas – Nombrar las tarjetas en el enlace a la página de intercambio (2.6.5) |
| `swap_only` | desactivado | Cambiar tarjetas – Mostrar solo personas con cambios posibles (2.6.5) |
| `swap_hours` | 12 | Cambiar tarjetas – Las tarjetas de amigos valen como actuales tantas horas (2.6.5) |
| `swap_people` | [] | Cambiar tarjetas – Añadir persona (2.6.5) |
| `swap_hidden` | [] | Cambiar tarjetas – No preguntar nunca a esta persona (2.6.5) |
| `buy_goal` | `set` | Comprar las tarjetas que faltan – Objetivo: `set` = completar cada colección una vez / `level` = hasta el nivel de insignia elegido (4.0.1) |
| `buy_level` | 5 | Comprar las tarjetas que faltan – Reunir tarjetas hasta este nivel de insignia [1–5] (3.2.7) |
| `buy_foil` | desactivado | Comprar las tarjetas que faltan – También insignias brillantes (caras) (3.2.7) |
| `buy_min_have` | 1 | Comprar las tarjetas que faltan – Solo colecciones con al menos esta cantidad de tarjetas distintas (0 = también las no empezadas) [0–20] (3.2.7) |
| `buy_min_share` | 0 | Comprar las tarjetas que faltan – Solo colecciones completas al menos en este porcentaje [0–100] (3.2.7) |
| `buy_min_hours` | 0 | Comprar las tarjetas que faltan – Solo juegos con al menos estas horas [0–100000] (3.2.7) |
| `buy_max_sets` | 10 | Comprar las tarjetas que faltan – Colecciones de una vez (0 = todas) [0–500] (3.2.7) |
| `buy_order` | `fewest` | Comprar las tarjetas que faltan – Qué colecciones van primero: `fewest` = menos tarjetas por conseguir / `cheap` = las más baratas / `played` = primero los más jugados / `name` = por nombre (3.2.7) |
| `buy_max_card` | 0 | Comprar las tarjetas que faltan – Omitir colecciones con una tarjeta más cara que (0 = sin límite) [0–1000] (3.2.7) |
| `buy_max_set` | 0 | Comprar las tarjetas que faltan – Omitir colecciones que cuesten en total más de (0 = sin límite) [0–10000] (3.2.7) |
| `buy_budget` | 0 | Comprar las tarjetas que faltan – No superar este importe de una vez (0 = sin límite) [0–100000] (3.2.7) |
| `buy_skip_drops` | desactivado | Comprar las tarjetas que faltan – Omitir juegos que aún dan tarjetas gratis (3.2.7) |
| `buy_skip_games` | – | Comprar las tarjetas que faltan – Omitir estos juegos (AppID) (3.2.7) |
| `buy_again_days` | 1 | Comprar las tarjetas que faltan – No volver a proponer una colección abierta en Steam durante estos días [0–60] (3.2.7) |
| `buy_per_page` | 15 | Comprar las tarjetas que faltan – Tarjetas distintas en una página de Steam [1–100] (3.2.7) |
| `buy_open` | sí | Comprar las tarjetas que faltan – Leer lo que esté anticuado al abrir la página (3.2.7) |
| `buy_pause` | 3 | Comprar las tarjetas que faltan – Pausa entre dos preguntas (segundos) [1–60] (3.2.7) |
| `buy_hours` | 6 | Comprar las tarjetas que faltan – Tarjetas y precios se consideran actuales durante estas horas [1–720] (3.2.7) |
| `buy_all` | sí | Comprar las tarjetas que faltan – Leer poco a poco en segundo plano los precios de todas las colecciones que encajan (3.9.8) |
| `buy_all_pause` | 8 | Comprar las tarjetas que faltan – Pausa entre dos preguntas en segundo plano (segundos) [3–120] (3.9.8) |
| `buy_all_days` | 7 | Comprar las tarjetas que faltan – Volver a leer los precios en segundo plano después de estos días [1–90] (3.9.8) |
| `fc_by` | `total` | Comparar con amigos – Los puestos cuentan: `total` = todas las horas / `recent` = las dos últimas semanas (3.1.2) |
| `fc_view` | `friends` | Comparar con amigos – Mostrar primero: `friends` = Amigos / `together` = Un amigo / `games` = Juego por juego (3.1.2) |
| `fc_open` | sí | Comparar con amigos – Leer lo que esté anticuado al abrir la página (3.1.2) |
| `fc_free` | sí | Comparar con amigos – Contar los juegos gratuitos jugados (3.1.2) |
| `fc_private` | sí | Comparar con amigos – Mostrar también amigos sin horas visibles (3.1.2) |
| `fc_played` | desactivado | Comparar con amigos – Solo juegos que ambos jugaron (3.1.2) |
| `fc_min_hours` | 0 | Comparar con amigos – Juegos: solo a partir de estas horas (0 = todos) [0–10000] (3.1.2) |
| `fc_skip_games` | – | Comparar con amigos – Omitir estos juegos (AppID) (3.1.2) |
| `fc_most` | 0 | Comparar con amigos – Como máximo estos amigos de una vez (0 = todos) [0–2000] (3.1.2) |
| `fc_pause` | 1 | Comparar con amigos – Pausa entre dos preguntas (segundos) [0–60] (3.1.2) |
| `fc_hours` | 24 | Comparar con amigos – Las horas de los amigos valen como actuales durante estas horas [1–720] (3.1.2) |
| `fc_hidden` | [] | Comparar con amigos – No preguntar nunca a esta persona (3.1.2) |
| `ng_kind` | `any` | Noche de juegos – Qué permite: `any` = Todos los juegos multijugador / `online` = En línea / `coop` = Juntos (cooperativo) / `versus` = Unos contra otros / `couch` = En un mismo sofá / `lan` = En red local (3.6.7) |
| `ng_show` | `any` | Noche de juegos – Quién lo tiene: `any` = Todo lo que se puede / `all` = Todos lo tienen / `share` = Basta una copia / `buy` = A alguien le falta (3.6.7) |
| `ng_sort` | `played` | Noche de juegos – Orden: `played` = Más horas juntos / `fresh` = Lo menos jugado primero / `liked` = Mejores reseñas primero / `name` = Por nombre / `price` = Lo más barato primero (3.6.7) |
| `ng_played` | `any` | Noche de juegos – Jugado hasta ahora: `any` = Nuevos y conocidos / `new` = Nuevo para todos / `known` = Todos lo conocen (3.6.7) |
| `ng_missing` | 1 | Noche de juegos – Sugerir la compra si el juego falta como mucho a tantas personas (0 = nunca) [0–10] (3.6.7) |
| `ng_price` | 0 | Noche de juegos – Sugerir la compra hasta este precio por persona (0 = da igual) [0–500] (3.6.7) |
| `ng_reviews` | 0 | Noche de juegos – Reseñas: al menos este porcentaje de positivas (0 = da igual) [0–100] (3.6.7) |
| `ng_share` | sí | Noche de juegos – Contar juegos con Remote Play Together, donde basta una copia (3.6.7) |
| `ng_free` | sí | Noche de juegos – Mostrar juegos gratis que alguien aún tiene que añadir (3.6.7) |
| `ng_most` | 2000 | Noche de juegos – Preguntar a la tienda por este número de juegos como máximo [100–20000] (3.6.7) |
| `ng_open` | sí | Noche de juegos – Leer lo que falta en cuanto cambia el grupo (3.6.7) |
| `ng_names` | sí | Noche de juegos – Decir en el texto copiado a quién le falta un juego (3.6.7) |
| `ng_skip` | – | Noche de juegos – Omitir estos juegos (AppID) (3.6.7) |
| `ng_hours` | 24 | Noche de juegos – Los datos de la tienda valen durante tantas horas [1–168] (3.6.7) |
| `fa_by` | `unlocked` | Comparar logros – Los puestos cuentan: `unlocked` = logros desbloqueados / `perfect` = juegos al 100 % / `average` = progreso medio (3.2.6) |
| `fa_view` | `friends` | Comparar logros – Mostrar primero: `friends` = Amigos / `together` = Un amigo / `games` = Juego por juego (3.2.6) |
| `fa_show` | `all` | Comparar logros – De un amigo, mostrar: `all` = todos los juegos / `theirs` = tu amigo tiene más / `mine` = tú tienes más (3.2.6) |
| `fa_open` | sí | Comparar logros – Leer lo que esté anticuado al abrir la página (3.2.6) |
| `fa_secret` | desactivado | Comparar logros – Mostrar el texto de los logros ocultos (3.2.6) |
| `fa_started` | desactivado | Comparar logros – Solo juegos que ambos empezaron (3.2.6) |
| `fa_min_total` | 0 | Comparar logros – Juegos: solo a partir de estos logros (0 = todos) [0–5000] (3.2.6) |
| `fa_unplayed` | desactivado | Comparar logros – Preguntar también por juegos sin tiempo de juego (más consultas a Steam) (3.2.6) |
| `fa_most` | 0 | Comparar logros – Como máximo estos amigos de una vez (0 = todos) [0–2000] (3.2.6) |
| `fa_pause` | 1 | Comparar logros – Pausa entre dos preguntas (segundos) [0–60] (3.2.6) |
| `fa_single` | 50 | Comparar logros – Si Steam solo responde juego por juego: como máximo estos juegos por amigo (0 = ninguno) [0–500] (3.2.6) |
| `fa_hours` | 72 | Comparar logros – Los logros de amigos se consideran actuales durante estas horas [1–720] (3.2.6) |
| `boom_timer_seconds` | 120 | Modo autodestrucción – Temporizador de seguridad (segundos, mínimo 120) (2.6.6) |
| `boom_what` | `idle` | Modo autodestrucción – Tipo de autodestrucción. “De verdad” significa: Steam inicia el juego como si hubieras presionado Jugar. Quedan fuera los programas, las herramientas, los juegos pendientes de actualizar y todo lo que excluyen las protecciones. Los juegos con otro lanzador quizá tengas que cerrarlos tú. `idle` = Toda la biblioteca en idle / `real` = Todos los juegos instalados, de verdad / `both` = Ambos: los instalados de verdad, el resto en idle (3.0.2) |
| `boom_phone` | desactivado | Modo autodestrucción – Los celulares pueden iniciar este modo. Desactivado (recomendado): ningún celular puede iniciarlo, ni siquiera uno de administrador. Parar siempre funciona. Solo se cambia aquí, en la PC. (3.0.2) |
| `boom_real_pause` | 5.0 | Modo autodestrucción – Juegos reales: pausa entre dos (segundos) (3.0.2) |
| `boom_real_max` | 0 | Modo autodestrucción – Juegos reales: como máximo (0 = todos) (3.0.2) |
| `boom_real_grace` | 10 | Modo autodestrucción – Juegos reales: tiempo para cerrarse solos (segundos) (3.0.2) |
| `boom_kinds` | game, free, app, tool, extra, family | Modo autodestrucción – Qué se inicia (2.6.6) |
| `boom_excluded` | desactivado | Modo autodestrucción – Iniciar también los juegos excluidos (2.6.6) |
| `boom_wave` | 10 | Modo autodestrucción – Juegos por oleada (2.6.6) |
| `boom_wave_pause` | 1.0 | Modo autodestrucción – Pausa entre oleadas (segundos) (2.6.6) |
| `boom_minutes` | 0 | Modo autodestrucción – Terminar tras (minutos, 0 = hasta que lo pare) (2.6.6) |
| `boom_min_free_mb` | 0 | Modo autodestrucción – Freno de emergencia: terminar por debajo de (MB libres, 0 = desactivado) (2.6.6) |
| `boom_low_priority` | sí | Modo autodestrucción – Dejar el procesador primero a Windows y al registro (2.6.6) |
| `boom_resume` | sí | Modo autodestrucción – Después continuar con lo que funcionaba antes (2.6.6) |
| `boom_backup` | sí | Modo autodestrucción – Copiar ajustes y bases de datos antes de empezar (2.6.6) |
| `boom_beat_seconds` | 1.0 | Modo autodestrucción – Registro: anotar el estado cada (segundos) (2.6.6) |
| `boom_keep_logs` | 10 | Modo autodestrucción – Registros que conservar (2.6.6) |
| `mw_on` | sí | Alarma de precio – Comprobar los precios de la lista de seguimiento (recomendado) (2.6.1) |
| `mw_minutes` | 30 | Alarma de precio – Comprobar cada … minutos (2.6.1) |
| `mw_desktop` | sí | Alarma de precio – Mensaje en esta PC (2.6.1) |
| `mw_phone` | sí | Alarma de precio – Mensaje en el teléfono (2.6.1) |
| `mw_quiet` | desactivado | Alarma de precio – Horas de silencio: sin alarmas en ese tiempo (2.6.1) |
| `mw_quiet_from` | 22 | Alarma de precio – Silencio desde (hora) (2.6.1) |
| `mw_quiet_to` | 8 | Alarma de precio – Silencio hasta (hora) (2.6.1) |
| `mw_quiet_do` | later | Alarma de precio – Alarmas de las horas de silencio (2.6.1) |
| `mw_new_drop` | 10 | Alarma de precio – Avisar cuando baje un … % (0 = no) (2.6.1) |
| `mw_new_rise` | 0 | Alarma de precio – Avisar cuando suba un … % (0 = no) (2.6.1) |
| `mw_new_days` | 7 | Alarma de precio – El cambio cuenta dentro de (2.6.1) |
| `mw_new_once` | desactivado | Alarma de precio – Avisar una sola vez y luego desactivar (2.6.1) |
| `mw_source` | lowest | Alarma de precio – Qué precio cuenta (2.6.1) |
| `mw_confirm` | 1 | Alarma de precio – Avisar solo tras tantas comprobaciones seguidas (2.6.1) |
| `mw_rearm` | 3 | Alarma de precio – Lista de nuevo cuando el precio haya vuelto un … % (2.6.1) |
| `mw_more` | 10 | Alarma de precio – Avisar otra vez si el precio se mueve otro … % (0 = no) (2.6.1) |
| `mw_repeat_hours` | 0 | Alarma de precio – Recordar cada … horas mientras dure (0 = no) (2.6.1) |
| `mw_min_sold` | 0 | Alarma de precio – Avisar solo si se vendieron al menos tantos en 24 horas (2.6.1) |
| `mw_pause` | 8 | Alarma de precio – Pausa entre dos preguntas (segundos) (2.6.1) |
| `mw_adapt` | sí | Alarma de precio – Ir más despacio por sí solo tras “demasiadas solicitudes” (2.6.1) |
| `mw_rest_minutes` | 5 | Alarma de precio – Pausa tras “demasiadas solicitudes” (minutos, se duplica cada vez) (2.6.1) |
| `mw_log_most` | 200 | Alarma de precio – Cuántas alarmas anteriores guardar (2.6.1) |
| `cleanup_steam_leftovers` | sí | restos de Steam |

## Control desde el celular
| Clave | Predeterminada | Significado |
|---|---|---|
| `remote_enabled` | desactivado | encendido/apagado |
| `remote_port` | 8765 | puerto |
| `remote_address` (2.2.3) | – | Dirección en el código QR; vacío = la primera (red doméstica) |
| `remote_tls` | sí | cifrado |
| `remote_cert_renew` / `remote_cert_every` / `remote_cert_unit` | `start` / 30 / `days` | renovación del certificado |
| `remote_relay` (2.1.6) | desactivado | En casa y fuera |
| `remote_relay_url` | – | Dirección del buzón |
| `remote_relay_access` / `remote_relay_key` | – | Las dos claves del buzón, guardadas cifradas |
| `remote_relay_actions` | sí | Controlar también fuera de casa (desactivado: solo mirar) |
| `remote_relay_login` | sí | Inicio de sesión de Steam también fuera de casa |
| `remote_relay_log` | sí | Mostrar el registro también fuera de casa |
| `remote_phones` (2.5.7) | – | Los celulares vinculados con sus llaves y permisos, guardados cifrados |
| `remote_new_role` | `control` | Permisos de los celulares recién vinculados (`read`, `control`) |
| `remote_relay_admin` | sí | Los celulares admin también pueden gestionar celulares fuera de casa |
| `remote_control_login` | sí | Los celulares con “Controlar” también pueden iniciar sesión en Steam |
| `remote_control_settings` (2.9.8) | sí | Los celulares con “Controlar” pueden cambiar los ajustes del programa. Las páginas sobre acceso, inicios de sesión y otros servicios siempre necesitan un celular administrador. |
| `remote_sync_phones` (3.1.5) | sí | Los celulares vinculados que pueden cambiar ajustes comparten los de esta PC |
| `remote_friends` (3.2.1) | `all` | Los celulares pueden ver la comparación con amigos: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. Los nombres y las horas de tus amigos van entonces de esta PC al celular, siempre por la línea cifrada. El celular no guarda nada. |
| `remote_friend_achievements` (3.2.6) | `same` | Los celulares pueden ver la comparación de logros: `same` = Igual que con las horas / `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. Los nombres de tus amigos y sus logros van entonces de esta PC al celular, siempre por la línea cifrada. Steam muestra ambas cosas a todo el mundo de todos modos, y el celular no guarda nada. |
| `remote_night` (3.6.7) | `same` | Los celulares pueden ver la noche de juegos: `same` = Igual que con las horas / `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. Los nombres de tus amigos y qué juegos tienen van entonces de esta PC al celular, siempre por la línea cifrada. Steam muestra ambas cosas a todos de todos modos, y el celular no guarda nada. |
| `remote_paid` (3.3.0) | `admin` | Qué celulares pueden ver los precios pagados: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. Lo que compraste y lo que costó va entonces de esta PC a esos celulares, solo por la línea cifrada. No se leen ni envían datos de pago. |
| `remote_wishes` (3.3.3) | `all` | Qué celulares pueden ver la lista de deseos: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. La lista, sus precios y tus deseos van entonces de esta PC a esos celulares, solo por la línea cifrada. Para cambiar un deseo, el celular debe poder controlar. |
| `remote_saves` (3.3.4) | `all` | Qué celulares pueden ver las copias de partidas: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. A esos celulares solo van los nombres de los juegos y la fecha y el tamaño de las copias, nunca un archivo. Un celular que puede controlar también puede iniciar una copia. |
| `remote_level` (3.3.5) | `all` | Qué celulares pueden ver el nivel de Steam: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. A esos celulares van tu nivel, tus XP y las insignias del camino más barato. Un celular que puede controlar también puede hacer que la PC pregunte de nuevo a Steam. |
| `remote_steam_check` (3.3.7) | `all` | Los celulares pueden ver la revisión de Steam: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. La página solo muestra qué respuestas son las esperadas, nunca lo que dicen. |
| `remote_shots` (3.3.8) | `all` | Qué celulares pueden ver cuántas capturas hay: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. A esos celulares solo van los nombres de los juegos, cantidades, fechas y tamaños. Un celular que puede controlar también puede mandar copiar las imágenes nuevas. |
| `remote_shot_pics` (3.3.8) | `off` | Qué celulares pueden ver miniaturas de las capturas: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. Desactivado hasta que lo actives, porque en las capturas pueden verse chats o nombres. Solo se envía la miniatura de Steam, de unos 200 píxeles de ancho, por la conexión cifrada y solo cuando abres un juego en la app. El celular no la guarda. |
| `remote_room` (3.4.0) | `all` | Quién ve las unidades y los juegos instalados: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe el nombre corto de cada unidad, el espacio libre y, por juego, nombre, tamaño, horas propias, última partida y antigüedad de la copia de las partidas. Ninguna carpeta. Desde el celular no se puede desinstalar nada. |
| `remote_diary` (3.4.1) | `all` | Quién ve el diario de juego: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe cuándo y cuánto has jugado a cada juego, y las horas reales de tu biblioteca. Desde el celular no se puede cambiar ni borrar nada. |
| `remote_trophies` (3.4.3) | `all` | Vitrina de trofeos en celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe los nombres de tus logros más raros con su juego, los puntos y las sumas. Los juegos ocultos quedan fuera. |
| `remote_pile` (3.4.4) | `all` | Quién ve la pila de la vergüenza: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe los nombres de tus juegos con su estado, tus propias horas, la duración y cuándo jugaste de verdad por última vez. También puede cambiar el estado de un juego. |
| `remote_gone` (3.4.7) | `all` | Juegos que ya no se venden en celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe los nombres de estos juegos, desde cuándo faltan y tus horas en ellos; si quieres, también los de tu lista de deseados. Los juegos ocultos quedan fuera. |
| `remote_addons` (3.4.9) | `all` | DLC de tus juegos en celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe los nombres y precios de los DLC que faltan y cuántos DLC tienes de cada juego. Los juegos ocultos quedan fuera. |
| `remote_launch` (3.5.0) | `control` | Parámetros de lanzamiento en celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. Solo para leer: un parámetro puede iniciar cualquier programa, por eso solo se cambian en la PC. Las contraseñas y claves van tachadas, los juegos ocultos quedan fuera. |
| `remote_players` (3.5.2) | `all` | Número de jugadores en los celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe los nombres de tus juegos, cuántas personas los juegan y tus horas. Los juegos ocultos quedan fuera. |
| `remote_cloud` (3.5.3) | `all` | Steam Cloud en celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. Los celulares ven los juegos con el número y tamaño de sus archivos, nunca nombres ni contenidos. Las copias van siempre a la PC. Los juegos ocultos quedan fuera. |
| `remote_jotter` (3.5.5) | `control` | Notas de juegos en los celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe todo lo que escribiste, tus puntuaciones, los estados y tus horas, siempre cifrado. No guarda nada. Los celulares que pueden controlar también pueden escribir. Los juegos ocultos quedan fuera. |
| `remote_shops` (3.5.6) | `all` | Juegos de otras tiendas en los celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe los nombres, las tiendas, si un juego está instalado, tus horas y la coincidencia con Steam. Nunca una carpeta. Los juegos ocultos quedan fuera. |
| `remote_companions` (3.5.8) | `control` | Programas para juegos en celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular ve los nombres de los programas, si están abiertos y lo último que pasó, nunca un archivo o carpeta. Los celulares que pueden controlar activan o desactivan un programa, pero no añaden ni inician ninguno. |
| `remote_mods` (3.5.9) | `all` | Mods de Workshop en celulares: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. Los celulares ven los mods con su estado y tamaño, nunca una carpeta de esta PC. Las copias quedan siempre en la PC. Los juegos ocultos siguen ocultos. |
| `remote_downloads` (3.4.6) | `all` | Quién ve las descargas de Steam: `all` = Todos los celulares vinculados / `control` = Solo celulares con “Controlar” o “Admin” / `admin` = Solo celulares admin / `off` = Ningún celular, solo esta PC. El celular recibe el nombre y el tamaño de lo que Steam descarga y descargó, la velocidad y si el idle se aparta. Ninguna carpeta. Un celular con permiso de control puede hacer que el idle se aparte o siga. |
| `remote_read_log` | sí | Los celulares con “Solo ver” pueden ver el registro |
| `remote_phone_note` | sí | Mensaje en esta PC cuando se vincula un celular |
| `remote_away_days` | 0 | Desvincular celulares sin aparecer tantos días (0 = nunca) |
| `remote_patch_show` (2.9.4) | sí | Mostrar la fecha de la actualización de seguridad en celulares Android |
| `remote_patch_days` | 90 | Marcar actualizaciones de seguridad con más de estos días (0 = nunca) |
| `remote_relay_pair` (2.7.2) | sí | Vincular celulares nuevos por el buzón |
| `remote_invite_minutes` | 10 | Vincular desde cualquier lugar: minutos hasta que caduca el código QR |
| `remote_invite_phones` | 1 | Vincular desde cualquier lugar: celulares que admite un código QR |
| `chat_on` (2.5.8) | sí | Mensajería entre esta PC y los celulares |
| `chat_between` | sí | Los celulares pueden escribirse entre sí |
| `chat_read_only` | sí | Los celulares que solo pueden ver pueden escribir |
| `chat_road` | sí | También fuera de casa, por tu buzón de Cloudflare |
| `chat_receipts` | sí | Mostrar a los demás lo que leí |
| `chat_sound` | sí | Sonido con mensajes nuevos |
| `chat_secret` | desactivado | Cubrir los mensajes nuevos (alto secreto) |
| `chat_enter` | sí | Intro envía, Mayús + Intro hace una línea nueva |
| `chat_note` | `name` | Aviso de mensajes nuevos (`off`, `some`, `name`, `full`) |
| `chat_burn` | 0 | Los mensajes nuevos se autodestruyen al leerlos (`0`, `10`, `60`, `3600`, `86400`) |
| `chat_keep_days` | 0 | Eliminar mensajes de este dispositivo tras (`0`, `1`, `7`, `30`, `90`, `365`) |
| `chat_days` | 14 | Los mensajes sin entregar esperan (`1`, `7`, `14`, `30`) |
| `chat_key_days` | 7 | Nueva clave de cartas tras (`1`, `7`, `30`) |
| `chat_sync_what` (2.9.5) | `note, receipts, secret, burn, keep, keys, groups` | Mismos ajustes en todos los dispositivos: Compartido de la mensajería (`note` = Aviso de mensajes nuevos, `receipts` = Mostrar a los demás lo que leí, `secret` = Cubrir los mensajes nuevos (alto secreto), `burn` = Los mensajes nuevos se autodestruyen al leerlos, `keep` = Eliminar mensajes de este dispositivo tras, `keys` = Nueva clave de cartas tras, `groups` = Cambiar los grupos desde cualquier dispositivo) |
| `chat_sync_more` (2.9.7) | `news_others, news_tests, net_ask, update_told, update_back` | Mismos ajustes en todos los dispositivos: Compartido de los demás ajustes (`news_others` = `update_log_others`, `news_tests` = `update_log_tests`, `net_ask` = `net_public_ip`, `update_told` = `update_tell_after`, `update_back` = `update_back_updates`) |
| `ping_keep` (2.3.3) | sí | Guardar un historial de los pings |
| `ping_keep_days` | 365 | Conservar los pings (días). 0 = para siempre. Se guardan como máximo las 4,000 mediciones más recientes. |
| `nb_way` (2.9.6) | `calm` | ¿Cuándo debe llegar el mensaje? `calm` = Agrupado, en cuanto no llegue nada nuevo (recomendado), `every` = Agrupado, a intervalos fijos, `daily` = Agrupado, una vez al día, `each` = Al momento, cada uno por separado (muchos mensajes) |
| `nb_kinds` | `free, game` | Qué se agrupa: `free` = Paquetes gratuitos nuevos añadidos, `game` = Un juego alcanzó su meta, `other` = Todo lo demás (eventos de Steam, precios, cortes de Internet…) |
| `nb_quiet_minutes` / `nb_max_minutes` | 5 / 60 | Sin novedades durante (minutos) / Pero esperar como máximo (minutos) |
| `nb_every_minutes` / `nb_hour` | 60 / 18 | Intervalo (minutos) / A qué hora (0–23) |
| `nb_names` | 5 | Cuántos paquetes o juegos nombrar (0 = solo la cantidad) |
| `nb_ver_way` (4.0.2) | `pace` | Versiones nuevas de este programa: `pace` = La primera de inmediato, las siguientes juntas (recomendado), `daily` = Agrupado, una vez al día, `each` = Al momento, cada uno por separado (muchos mensajes) |
| `nb_ver_hours` / `nb_ver_hour` | 6 / 18 | Siguiente aviso como mínimo después de (horas) / A qué hora (0–23) |
| `push_enabled` (1.8.8) | desactivado | Enviar mensajes al celular |
| `push_tell` | `game, finished, stopped, standby, free, notice, offline` | Qué se avisa: `game` = Un juego alcanzó su meta, `finished` = Todo terminado, `stopped` = Detenido con trabajo pendiente, `standby` = Esperando juegos nuevos, `free` = Paquetes gratuitos nuevos añadidos, `notice` = Eventos de Steam (ofertas, calcomanías, fechas), `offline` = Alarma: la PC ya no responde, `started` = Algo se ha iniciado |
| `push_topic` | – | Canal privado (mantenlo en secreto como una contraseña) |
| `push_server` / `push_token` | `https://ntfy.sh` / – | Servidor ntfy / Token de acceso (opcional) |
| `push_offline_minutes` / `push_offline_running` | 30 / sí | Alarma de desconexión tras (minutos) / Alarma de desconexión solo si hay algo en marcha |
| `push_names` / `push_pc_name` | sí / no | Mencionar los nombres de los juegos / Mencionar el nombre de esta PC |
| `push_collect_minutes` | 5 | Agrupar juegos terminados durante (minutos, 0 = al momento) |
| `push_priority` | 3 | Importancia (1 = sin sonido, 5 = urgente) |
| `push_quiet` / `push_quiet_from` / `push_quiet_to` | no / 22 / 8 | Horas de silencio: llegan sin sonido / Silencio desde (hora) / Silencio hasta (hora) |
| `push_alarm_loud` | desactivado | La alarma de desconexión puede sonar incluso entonces |
| `push_day_max` | 100 | Máximo de mensajes al día |
| `push_click` | sí | Al tocar un mensaje se abre nuestra app |
| `out_discord_on` / `out_telegram_on` / `out_home_on` / `out_web_on` | desactivado | Avisos a Discord, Telegram y más – Enviar avisos aquí (2.6.0) |
| `out_discord_tell` / `out_telegram_tell` / `out_home_tell` / `out_web_tell` | `game, finished, stopped, standby, free, event, check, limit, net, morning, price, giveaway, release, news, power, paid, cards, wish, saves, level, steam, shots, room, diary, trophy, pile, download, gone, addon, players, cloud, mods, shops` | Qué se avisa: `game` = Un juego alcanzó su meta, `finished` = Todo terminado, `stopped` = Detenido con trabajo pendiente, `standby` = Esperando juegos nuevos, `free` = Paquetes gratuitos nuevos añadidos, `event` = Eventos de Steam (ofertas, calcomanías, fechas), `check` = Alarma: vigilar el tiempo de juego, `limit` = Todas las ranuras de Steam están ocupadas, `net` = Corte de internet, `morning` = Informe de buenos días, `price` = Alarma de precio, `giveaway` = Juegos gratis de otras tiendas, `release` = Calendario de lanzamientos, `news` = Novedades de tus juegos, `power` = Suspensión de la PC, `started` = Algo se inició, `paid` = Precios pagados (3.3.0), `cards` = Vigilancia de tarjetas (3.3.1), `wish` = Lista de deseos y alarma de ofertas (3.3.3), `saves` = Copiar partidas guardadas automáticamente (3.3.4), `level` = Nivel de Steam (3.3.5), `steam` = Revisión de Steam (3.3.7), `shots` = Copiar capturas automáticamente (3.3.8), `room` = Hacer espacio en unidades llenas (3.4.0), `diary` = Diario de juego (3.4.1), `trophy` = Vitrina de trofeos (3.4.3), `pile` = Pila de la vergüenza (3.4.4), `download` = Descargas de Steam (3.4.6), `gone` = Ya no se vende (3.4.7), `addon` = DLC de tus juegos (3.4.9), `players` = Número de jugadores (3.5.2), `cloud` = Partidas en Steam Cloud (3.5.3), `mods` = Mods de Workshop (3.5.9), `shops` = Juegos de otras tiendas (3.5.6) |
| `out_discord_names` / `out_telegram_names` / `out_home_names` / `out_web_names` | sí | Mencionar los nombres de los juegos |
| `out_discord_silent` / `out_telegram_silent` / `out_home_silent` / `out_web_silent` | desactivado | Llegar siempre sin sonido |
| `out_discord_url` / `out_discord_card` | – / sí | Discord: URL del webhook (mantenla en secreto) / Como tarjeta de color en vez de texto simple |
| `out_telegram_token` / `out_telegram_chat` / `out_telegram_topic` | – / – / 0 | Telegram: Token de tu bot / Número del chat o @canal / Tema de un grupo (número, 0 = ninguno) |
| `out_home_way` | `panel` | Home Assistant: Llega como: `panel` = Aviso en Home Assistant, `notify` = Mensaje a un dispositivo (notify), `event` = Evento para automatizaciones, `webhook` = Webhook (sin token) |
| `out_home_url` / `out_home_token` / `out_home_service` / `out_home_hook` | – | Dirección de Home Assistant / Token de acceso de larga duración / Servicio, por ejemplo mobile_app_mi_movil / ID del webhook (mantenlo en secreto) |
| `out_web_url` / `out_web_token` | – | Tu propia dirección (webhook): Dirección (https://…) / Token de acceso (opcional, se envía como Bearer) |
| `out_web_form` | `json` | Formato: `json` = JSON con todos los detalles, `slack` = Slack (también Mattermost, Rocket.Chat), `text` = Texto simple |
| `out_home_alive` / `out_web_alive` | 0 | Señal de vida cada (minutos, 0 = ninguna) |
| `out_quiet` / `out_quiet_from` / `out_quiet_to` | no / 22 / 8 | Horas de silencio: llegan sin sonido / Silencio desde (hora) / Silencio hasta (hora) |
| `out_collect_minutes` / `out_pc_name` / `out_day_max` | 5 / no / 200 | Agrupar juegos terminados durante (minutos, 0 = al momento) / Mencionar el nombre de esta PC / Máximo de mensajes al día |
| `phone_login` (2.0.3) | sí | Inicio de sesión en Steam con el celular: Permitir iniciar sesión con el celular |
| `phone_login_keep` | sí | Guardar este inicio de sesión cifrado y renovarlo solo |
| `phone_login_notify` | sí | Avisar al celular cuando haga falta iniciar sesión |
| `phone_login_screen` | sí | Mostrar el código QR en la pantalla de la PC |
| `phone_login_warn` | sí | Avisar pronto cuando el inicio de sesión ya no pueda renovarse solo |
| `phone_login_minutes` | 5 | Esperar la confirmación (minutos) (1–30) |
| `phone_login_name` | – | Nombre que Steam muestra para esta PC (vacío = automático) |
| `morning_enabled` (1.9.6) | sí | Informe de buenos días: Enviar el informe |
| `morning_hour` / `morning_minute` | 8 / 0 | Hora (0–23) / Minuto (0–59) |
| `morning_days` | [0,1,2,3,4,5,6] | En estos días |
| `morning_late_hours` | 6 | PC apagada: enviarlo aún hasta estas horas más tarde (0 = solo puntual) |
| `morning_parts` | `hours, games, free, ach, errors, now, total, joke` | Qué contiene: `hours` = Horas jugadas, `games` = Juegos con más horas, `free` = Nuevos juegos gratis, `ach` = Nuevos logros, `errors` = Errores, `now` = Lo que está en marcha ahora, `total` = Tiempo de juego total, `joke` = Una frase final |
| `morning_top` | 3 | Máximo de nombres por línea |
| `morning_skip_empty` | desactivado | No enviar nada si no ha pasado nada |
| `morning_phone` / `morning_desktop` | sí / no | Mensaje en el celular / Mensaje en esta PC |
| `morning_push_names` | desactivado | Enviar también los nombres de los juegos por el servidor push ajeno (ntfy) |

## Asistentes de IA (MCP)
| Clave | Predeterminada | Significado |
|---|---|---|
| `ai_enabled` | desactivado | asistentes de IA sí/no |
| `ai_control` | desactivado | permitir control (no = solo lectura) |
| `ai_port` | 8766 | puerto (solo 127.0.0.1) |
| `ai_key` | – | clave de la interfaz |
| `ai_blocked_tools` | `[]` | Qué puede usar una IA: Quita una marca y ninguna app de IA lo verá. Todo marcado = recomendado. |
| `ai_max_page` | 200 | Máximo de entradas por respuesta (10–1000) |
| `ai_lock_tries` | 10 | Claves erróneas hasta el bloqueo (3–100) |
| `ai_lock_seconds` | 60 | Tiempo de bloqueo en segundos (10–3600) |
| `ai_plugin_link` | desactivado | La extensión/el plugin de Claude encuentra solo la dirección y la clave (un archivo solo para tu cuenta de usuario) |

## Extensión del navegador (2.7.8)

Muestra en las páginas de Steam del navegador cómo va un juego aquí: horas, objetivo, logros, en marcha o no. Un clic lo inicia o lo detiene.

| Clave | Predeterminada | Significado |
|---|---|---|
| `browser_enabled` | desactivado | Dejar entrar a la extensión del navegador |
| `browser_control` | sí | La extensión puede iniciar y detener juegos. Desactivado: solo mira. Nunca puede desbloquear logros, y los juegos excluidos siguen excluidos. |
| `browser_port` | 8767 | puerto (solo 127.0.0.1) |
| `browser_key` | – | clave de la interfaz |
| `browser_lock_tries` | 10 | Claves erróneas hasta el bloqueo (3–100) |
| `browser_lock_seconds` | 60 | Tiempo de bloqueo en segundos (10–3600) |

## Línea de comandos y modo servidor (1.5.5)
| Clave | Predeterminada | Significado |
|---|---|---|
| `cli_enabled` | sí | Esta ventana responde a la línea de comandos (recomendado) |
| `cli_achievements` | sí | Los comandos pueden iniciar el desbloqueo de logros (cada vez solo con --yes) |
| `server_start` | `playtime` | El modo servidor inicia `playtime` / `achievements` / `both` / `resume` / `none` |
| `server_wait_minutes` | 10 | Minutos de espera a Steam y su inicio de sesión al arrancar (0 = sin límite) |
| `server_check_seconds` | 60 | Segundos entre dos comprobaciones de que Steam sigue ahí (0 = nunca) |
| `server_status_minutes` | 30 | Minutos entre dos líneas de estado en el registro (0 = nunca) |
| `server_exit_when_done` | desactivado | Terminar el modo servidor cuando no quede nada por hacer |
| `server_remote` | sí | El modo servidor atiende también el control desde el celular (si está activado) |
| `server_ai` | sí | El modo servidor atiende también a los asistentes de IA (si están activados) |

## Cachés
**Todo en Ajustes → “Caché y catálogo de Steam”:** las opciones de inventario, historial, precios del mercado, paquetes de juegos, ProtonDB, duración, porcentajes de logros, familia, clasificaciones, pings e imágenes estaban repartidas por otras páginas y ventanas. Ahora están aquí, ordenadas por tema; todos tus valores se conservan. (2.4.3)

| Clave | Predeterminada | Significado |
|---|---|---|
| `cache_storage` | `file` | `file` = `steam_cache.db`, `memory` = solo memoria, se reconstruye tras cada inicio (1.3.1) |
| `catalog_memory` | `auto` | cuánto del catálogo de Steam está en la RAM: `full` = todo, `part` = solo la parte activa, `auto` = según la RAM instalada (2.0.2) |
| `catalog_memory_auto_gb` | `24` | `auto`: todo en la RAM a partir de estos GB (2–1024) |
| `catalog_memory_entries` | `5000` | `part`: apps cuyos datos completos siguen en la RAM (500–400000) |
| `cache_refresh` | `{}` | regla de actualización por caché: `auto`, `never` o cada N `minutes`/`hours`/`days` al estar completa; mínimo 60 min (catálogo, comprobación del perfil, Free Packages) o 15 min (1.3.1) |
| `catalog_prices` | `false` | guardar el precio actual y el mínimo histórico de cada app de pago del catálogo, como mucho una vez al día (1.3.1) |
| `profile_scan_scope` | `catalog` | qué juegos cubre la comprobación del perfil de Steam: `library` = solo tu biblioteca, `catalog` = tu biblioteca y luego el resto del catálogo de Steam (recomendado); sus respuestas siguen válidas al menos 7 días, diga lo que diga `cache_refresh` (1.4.6) |
| `profile_page_delay` | `2.0` | segundos entre dos páginas de la tienda en la comprobación del perfil de Steam, 1–60 (1.4.6) |

## Horarios de idle
| Clave | Predeterminada | Significado |
|---|---|---|
| `schedule_enabled` | `false` | horarios sí/no (1.3.8) |
| `schedule_rules` | `[]` | hasta 50 reglas: `name`, `enabled`, `action` (`allow`/`block`), `days` (0 = lunes), `start`/`end` (`HH:MM`, fin antes del inicio = pasada la medianoche, igual = todo el día), `modes` (`playtime`, `achievements`, `cards`, `free`), `date_from`/`date_until` (`AAAA-MM-DD[ HH:MM]`), `max_parallel` (0 = sin cambio) |
| `schedule_modes` | `{}` | por función: `outside` (`pause`, `stop`, `ignore`) y `auto_start` |
| `schedule_log` | `true` | escribir cada cambio en el registro |
| `schedule_apply_parallel` | `true` | las reglas pueden bajar el número de juegos a la vez |

## Registro
| Clave | Predeterminada | Significado |
|---|---|---|
| `debug_log_level` | `important` | `off` / `important` / `all` |
| `log_rotate_mb` | 10 | dividir el registro a este tamaño, 0 = nunca |
| `log_keep_files` | 3 | partes antiguas conservadas, 0 = todas |

## Editor de estadísticas y logros (1.3.7)
| Clave | Predeterminada | Significado |
|---|---|---|
| `stats_editor_enabled` | `true` | ofrecer el editor de estadísticas (clic derecho → *Editar estadísticas*) |
| `stats_confirm` | `always` | preguntar antes de guardar: `always` / `warnings` / `never` |
| `stats_respect_limits` | `true` | respetar el mín./máx. del juego |
| `stats_respect_increment_only` | `true` | respetar “solo puede subir” (`false` = solo avisar) |
| `stats_respect_max_change` | `true` | avisar de saltos mayores de los que el juego permite por guardado |
| `stats_edit_protected` | `false` | cambiar igualmente las estadísticas protegidas |
| `stats_show_protected` / `stats_show_avgrate` | `true` / `true` | mostrar estadísticas protegidas / promedios |
| `stats_warn_percent` / `stats_warn_absolute` | 1000 / 1000000 | avisar a partir de un cambio de este porcentaje / esta cantidad, 0 = nunca |
| `stats_backup` / `stats_backup_keep` | `true` / 20 | copia antes de guardar / copias guardadas por juego, 0 = todas |
| `stats_reset_enabled` / `stats_reset_achievements_too` | `false` / `false` | mostrar *Restablecer todo* / restablecer también los logros |
| `stats_save_wait_seconds` | 5 | segundos de espera hasta que Steam haya guardado |
| `stats_float_decimals` | 2 | decimales mostrados |
| `achv_confirm` / `achv_fetch_percent` | `true` / `true` | preguntar antes de desbloquear/bloquear / cargar porcentajes globales |
| `achv_default_filter` | `all` | filtro al abrir: `all` / `unlocked` / `locked` / `reachable` / `closed` |
| `achv_allow_protected` | `false` | cambiar igualmente los logros protegidos |
| `achv_allow_closed` | `false` | Probar también los logros de DLC que faltan y los archivados (2.5.9) |
