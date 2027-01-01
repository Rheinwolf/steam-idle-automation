# Logros 🏆

> Los logros están **desactivados por defecto**. Desbloquearlos es tu decisión – muchos jugadores lo ven como trampa en su propio perfil, y algunos juegos reaccionan.

## Modos

- **Solo logros:** el programa recorre juegos con logros y los desbloquea, sin acumular tiempo (sesión de 5 segundos por juego).
- **Vista de logros por juego** (0.6.7): clic derecho en un juego › *Logros …* muestra cada logro con su porcentaje de desbloqueo. Desbloquea o **vuelve a bloquear** logros sueltos.
- **Desbloqueo natural** (0.6.8): primero los logros más comunes (porcentaje mundial), con pausa aleatoria – parece juego real y no 50 trofeos en un segundo.

## Ajustes

| Ajuste | Significado |
|---|---|
| Juegos a la vez (`achievements_max_parallel`) | separado del tiempo de juego, por defecto 1 |
| Máximo por juego (`achievements_max`) | `0` = todos |
| Pausa entre logros (`achievements_delay_seconds`) | segundos entre dos logros |
| Aleatorio hasta (`achievements_delay_max_seconds`) | en desbloqueo natural: pausa aleatoria entre ambos valores |
| Orden natural (`achievements_natural`) | los comunes primero |
| Orden (`achievements_order`) | progreso, más/menos logros, más abiertos, nombre, aleatorio |

## Ritmo de desbloqueo como una partida real (1.5.4)

Para el modo Logros: el orden y las pausas siguen una partida real en vez de un número fijo de segundos. Cada juego queda abierto todo ese tiempo y ocupa su ranura. Pensado para logros de un jugador en tu propia cuenta; la lista de exclusión (juegos multijugador y con antitrampas) sigue vigente.

- **Orden y pausas según los porcentajes mundiales de desbloqueo:** primero los logros comunes, y cuanto más raro es el siguiente, más larga es la pausa. Tú eliges las horas por juego o los minutos medios por logro.
- **O como el perfil público de un amigo:** el mismo orden y las mismas pausas que sus fechas de desbloqueo, más rápido si quieres. Los logros que el amigo no tiene y los juegos que el perfil no muestra siguen los porcentajes mundiales o quedan bloqueados: tú decides.
- **Desactivado por defecto, cada valor ajustable:** nuevo grupo *Ritmo de desbloqueo (como una partida)* en los ajustes con variación aleatoria, pausa mínima y máxima y vista previa en vivo (`ach_pace_*` en `config.json`). La lista de exclusión sigue vigente, una ejecución detenida continúa más tarde y Steam muestra como siempre la fecha real de desbloqueo.

## Ritmo de desbloqueo según perfiles reales (2.5.4)

- **Varios perfiles:** Hasta cinco perfiles públicos pueden servir de plantilla. La aplicación usa el primero que encaja o el que tiene más logros. Descarta perfiles privados, con muy pocos logros con hora o que recibieron la mayoría de los logros en el mismo momento.
- **Se adapta a tu tiempo:** Toma el orden y las pausas o solo el orden, y estira o encoge toda la plantilla a las horas que quieras. Los logros que le faltan al perfil pueden ir en medio, donde encaje su porcentaje mundial. Si quieres, de noche no se desbloquea nada.
- **Vista previa por juego:** “Plantilla de ritmo” en los logros de un juego muestra el orden, la pausa y la hora prevista antes de que pase nada. Cada juego puede tener su propio perfil.
- **Se guarda poco:** Solo los nombres de los logros y los segundos entre ellos, ni nombre, ni SteamID, ni fecha. Un juego en pausa sigue con la misma plantilla, también sin conexión (30 días, ajustable, se borra en la página de caché).

## 100 % perdidos: juegos terminados que recibieron logros nuevos (3.2.0)

Un desarrollador añade logros a un juego que terminaste hace tiempo, y el juego baja del 100 % sin avisar. El programa recuerda tus juegos perfectos, los compara con Steam y te avisa. Con una clave de Web API se pregunta directamente a Steam; sin ella solo se leen los archivos del cliente de Steam de esta PC y algunos cambios se notan tarde.

- **El programa vigila tus juegos perfectos:** cuando un desarrollador añade logros a un juego que terminaste hace tiempo, o se restablecen algunos, el juego baja del 100 % sin avisar. Ahora recibes un mensaje, y una lista muestra qué juego fue, cuándo ocurrió y cuántos logros faltan.
- **De vuelta al 100 %:** eliges si el modo Logros toma esos juegos enseguida, espera unos días o te los deja a ti. Un botón de la lista le entrega un juego o todos, tras una pregunta.
- **Corregido:** el modo Logros no volvía a mirar un juego terminado una vez, así que los logros posteriores quedaban bloqueados para siempre.
- **Todo ajustable:** cada cuánto mira, qué se avisa y a partir de cuántos logros nuevos, juegos de la familia de Steam, mensajes en la PC y en el teléfono.
- **Android y iPhone:** la misma lista con los mismos botones, en la página Logros y en la primera página en cuanto haya un juego abierto.

## 100 % más rápidos, búsqueda de guías y logros a lo largo del tiempo (1.6.5)

- **¿Qué juego está casi terminado?** *100 % más rápidos …* en el resumen y en las estadísticas ordena tus juegos sin terminar según lo que aún falta, a partir de los porcentajes mundiales de desbloqueo de los logros que te faltan. El esfuerzo es una puntuación para comparar juegos, no un número de horas.
- **Una guía para cada logro:** *Buscar una guía* abre una búsqueda de ese logro exacto en Steam, Google, DuckDuckGo, Bing, YouTube o en una dirección propia.
- **Logros a lo largo del tiempo:** un gráfico de barras en las estadísticas muestra tus desbloqueos por día, semana, mes o año, con el mejor día y los días seguidos. Con una clave API las fechas vienen de Steam; sin ella, de los archivos del cliente de Steam en esta PC. Todas las opciones están en los ajustes (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listas

Pestañas **Todos / Abiertos / Terminados / Revisados / Omitidos**. *Revisados* son juegos donde no se pudo desbloquear nada (p. ej. logros protegidos por servidor).

- **Reintentar protegidos:** las pestañas de Logros tienen un botón nuevo *🔁 Reintentar protegidos (n)*, como *Reintentar omitidos* en Free Packages. Devuelve cada título de *Comprobados* a *Abiertos*, y la siguiente pasada de Logros lo revisa otra vez con la lista actual de Steam. Los logros que Steam marca como protegidos (solo servidor) siguen sin poder desbloquearse con ninguna herramienta – reintentar ayuda si un juego se actualizó o algo falló antes. (0.9.4) Desde 0.9.6 el botón *🔁 Reintentar ▾* solo aparece en la pestaña *Comprobados*, separado y sin número; su menú ofrece todos los títulos protegidos, y un solo título se reintenta con clic derecho.
- **Sin licencia:** Tras un fin de semana gratuito, un reembolso o un préstamo, el juego sigue en la lista, pero Steam ya no lo inicia. Esos juegos cuentan como comprobados en vez de fallar en cada sesión y vuelven solos en cuanto sean tuyos. (1.7.5)
- **La sesión sigue:** Steam no desbloquea los logros de un DLC que no está en tu cuenta, y aun así el programa llamaba a cada puerta. Ahora pregunta antes a Steam, los omite, marca el juego en cuanto lo demás está listo y cede su lugar al siguiente. También se omiten los logros archivados por el desarrollador. (2.4.5)
- **“DLC que faltan”:** un botón sobre la lista de logros muestra cada DLC con su juego, el número de logros y el precio. Uno gratis se abre en Steam con un clic; el programa nunca compra ni añade nada por su cuenta. (2.4.5)
- **Vuelve solo:** en cuanto el DLC está en la cuenta, 10 minutos después de abrirlo en Steam o tras 7 días, el juego vuelve a estar abierto. Todo se puede ajustar o apagar. (2.4.5)
- **Sin pausa tras un rechazo:** si Steam rechaza un logro, el programa ya no espera antes del siguiente. (2.4.5)
- **Números de fila:** el número de la izquierda muestra el lugar en la lista tal como se ve ahora. Solo sirve de orientación al desplazarse y no ordena nada; el orden viene del menú. Se puede desactivar en los ajustes. (1.7.6)

## Logros protegidos

Algunos juegos guardan los logros en sus servidores. El programa lee el esquema de Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) y los omite en vez de reintentar sin fin. Los juegos que Steam rechaza (p. ej. error de inicio) se omiten en la sesión actual.

## Recuentos por adelantado

Con clave API ves *desbloqueados / total* de cada juego al instante, y los juegos al 100 % se omiten solos. Sin clave, solo muestran recuentos los juegos que Steam ya tiene en caché.

**Dos recuentos de logros** (1.0.9): *Toda la biblioteca* cuenta cada logro de cada juego que posees. *Como el perfil de Steam* deja fuera los juegos marcados con “Steam is learning about this game” en la tienda: Steam no los cuenta en la vitrina de logros ni en los juegos completados. Cada recuento se activa o desactiva en Ajustes junto a *Desbloqueo natural*. La primera comprobación lee una página de la tienda cada 2 segundos y luego se recuerda (`profile_features_cache.json`). Los juegos sin página en la tienda no se pueden comprobar y se cuentan. Desde la 1.1.3, los ajustes muestran cuánto lleva esta comprobación (*x de y juegos comprobados*), y *Empezar la comprobación de nuevo …* borra la caché por completo y vuelve a comprobar todos los juegos.

**Catálogo completo de Steam** (1.1.9): con *Guardar en caché todo el catálogo de Steam* la aplicación no solo comprueba tu biblioteca, sino cada aplicación de Steam – primero tus juegos, luego el resto. Los juegos nuevos ya son conocidos cuando llegan. *Actualizar catálogo* solo pregunta por aplicaciones nuevas o modificadas (también sola una vez al día), *Reconstruir catálogo …* borra `steam_catalog.json` y `profile_features_cache.json` y empieza de cero. La primera pasada completa tarda unos dos días en segundo plano. Necesita la clave Web API y el SteamID64.

**Todo en el catálogo** (1.2.0): el catálogo guarda también los datos de la tienda de cada aplicación – tipo (juego, demo, DLC, mod, software, banda sonora …), precio, descuento y si tiene logros o tarjetas. El número de logros y la comprobación del perfil solo se piden para aplicaciones con logros. *Estadísticas del catálogo …* muestra los totales.

**La comprobación del perfil de Steam vuelve a cubrir todo el catálogo (números primero, 429 frena)** (1.2.8): los juegos marcados con *Logros de Steam* en la tienda se comprueban aunque aún falte su número exacto, y la comprobación incluye todo el catálogo en cuanto llegan los números, sin esperar a los detalles de la tienda.

**Potencial de logros** (1.2.0): la pestaña Logros muestra también cuántos logros tendrías con todos los free packages canjeados y cada logro desbloqueado (*Potencial …*: tus logros, los free packages que aún no tienes, sus logros, el total, lo que queda pendiente y los free packages con más logros). Las aplicaciones que ya tienes cuentan una sola vez.

**Tabla: lo que es posible en todo Steam** (2.2.1): **Todo de un vistazo:** una pequeña tabla en la pestaña Logros tiene tres filas: *Biblioteca*, *Con todos los paquetes gratis* y *Todos los juegos de Steam*. Cada una muestra los juegos, sus logros, lo que ya tienes y, en *Cuenta para Steam*, la parte que aparece en tu perfil. Cada fila contiene la de arriba. **Sin números inventados:** la última fila necesita el catálogo de Steam en caché; hasta entonces lo dice en vez de mostrar un cero. Mientras haya juegos sin comprobar, *≥* significa “al menos”. Los juegos que ya no se venden quedan fuera, y una nota dice cuántos logros son. **Ajustable:** el botón *Tabla* la pliega; las columnas, los juegos que ya no se venden y las demos se cambian en los ajustes. En una ventana baja la lista va primero; un clic en el botón muestra la tabla igualmente.

## Editor de estadísticas y logros (1.3.7)

Clic derecho en un juego → *Editar estadísticas (cambiar valores) …* abre todas las estadísticas del juego: nombre, valor actual, valor predeterminado y los límites que fija el juego. Toca una fila, escribe un valor nuevo (`1 000`, `1,5` y `1.5` funcionan) y presiona *Guardar*. Antes de enviar nada a Steam, el programa comprueba las reglas del juego: por debajo del mínimo, por encima del máximo o menor que antes en una estadística que solo puede subir queda bloqueado; un salto mayor del que el juego permite o un cambio muy grande muestra un aviso. 🔒 marca las estadísticas protegidas (solo el servidor del juego puede cambiarlas), ⌀ los promedios (solo lectura).

Antes de cada guardado, los valores antiguos van a `stats_backups/<AppID>/` en la carpeta de datos; *Copia de seguridad …* los recupera. *Restablecer todo …* (actívalo antes en los ajustes) restablece cada estadística y, si se quiere, cada logro: Steam no puede deshacerlo. Todas las opciones están en *Ajustes → Editor de estadísticas y logros*; consulta la [referencia de ajustes](es-419-Settings-Reference).

## Conjuntos de logros con objetivos (2.5.9)

- **Pestaña “Conjuntos”:** Clic derecho en un juego → logros → “Conjuntos”. Cada actualización, DLC o clase que Steam trata como conjunto tiene su fila con una barra, lo que falta y lo que es inalcanzable.
- **Un objetivo por conjunto:** 50%, un número o 0 para no tocarlo. “Desbloquear hasta el objetivo” desbloquea justo esa cantidad, por defecto primero los más comunes.
- **El modo automático lo respeta:** Cuando todos los conjuntos llegan a su objetivo, el juego se marca y su lugar pasa al siguiente. Un objetivo nuevo lo vuelve a abrir.
- **También a mano:** Los logros de un DLC que falta y los archivados llevan un 🧩 y se omiten al desbloquear a mano, como ya hacía el modo automático.
- **Un resultado honesto:** Tras guardar, el programa vuelve a mirar y dice cuántos omitió, rechazó o revirtió Steam.
