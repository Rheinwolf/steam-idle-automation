# Free Packages 🎁

Steam regala a menudo juegos, DLC y herramientas («licencias gratuitas»). El programa las encuentra y las añade a tu cuenta – como un coleccionista que recorre la tienda y recoge cada muestra gratis.

## Inicio de sesión

Para reclamar hace falta sesión en la tienda de Steam (cookies `sessionid` + `steamLoginSecure`).

1. Pestaña 🎁 → **🌐 Iniciar sesión en Steam**. Se abre una pequeña ventana de navegador (Edge/Chrome/Brave).
2. Inicia sesión como siempre (Steam Guard incluido). La ventana se cierra sola.
3. Las cookies se guardan en `config.json`, cifradas con AES-256-GCM en cada sistema (desde 1.3.6; antes, Windows las guardaba en el Administrador de credenciales), nunca en texto plano. *Recordarme* las renueva cada 24 horas en segundo plano.
4. **Desde 1.2.7** la sesión también sobrevive a actualizaciones y reinicios: si el programa arranca sin cookies, las lee en segundo plano del mininavegador (que conserva su propia sesión de Steam). Cerrar la ventana cuenta como *cancelado*.
5. **Renovada a tiempo:** hasta tres horas antes de que caduque la sesión de Steam, el programa obtiene una nueva en segundo plano, sin interrumpir Free Packages. Para ello, marca una vez *Recordarme* al iniciar sesión. La pequeña ventana del navegador ahora se cierra correctamente, así que la sesión se conserva de verdad. **Solo espera Free Packages:** si aun así tienes que iniciar sesión de nuevo, el tiempo de juego y los logros siguen. Después, Free Packages continúa con el mismo paquete. Ningún mensaje detiene ya todo el programa. (2.0.0)

## Búsqueda y filtros

- Tipos: juegos, demos (desactivadas por defecto), DLC, software, bandas sonoras, mods.
- Solo con logros (activado), solo con cromos, término de búsqueda.
- **Solo regalos** (`free_only_promos`): solo ofertas -100 % por tiempo limitado, sin free-to-play.
- **Solo lista de deseados**, omitir ignorados, omitir lo que ya tienes.
- Pegar una lista de SubIDs de **SteamDB**.

### Filtro fino para Free Packages (1.5.1)

- **Filtrar por valoración, etiquetas e idioma:** Free Packages se puede acotar por valoración mínima (porcentaje de reseñas positivas, número mínimo de reseñas), etiquetas deseadas y no deseadas, e idiomas, si quieres solo con voces completas. En DLC y demos sin reseñas propias cuenta la valoración del juego base. No se descarta nada: relaja el filtro y los títulos vuelven al instante.
- **Los playtests son un tipo propio:** desactivado por defecto. El programa se une directamente a los playtests abiertos; en los cerrados solo solicita acceso si lo permites. No cuentan para el límite de activaciones de Steam.
- **El canje se pausa mientras juegas:** si se ejecuta un juego que el programa no ha iniciado, el canje espera y sigue en cuanto lo cierras, si quieres tras unos minutos más. Activado por defecto.
- **Después de actualizar:** el catálogo pregunta una vez a Steam por los idiomas de todos los títulos (unos 25 minutos en segundo plano). Todas las opciones están en `config.json` (`free_*`).

### Paquetes gratuitos nuevos en directo desde Steam (1.8.4)

- **Minutos en lugar de la próxima búsqueda:** Steam lleva una lista pública de todo lo que cambia en su tienda. El programa la lee ahora cada cinco minutos, y un paquete gratuito nuevo pasa al principio de la cola en Free Packages, antes que los miles que ya esperan. Hasta ahora solo aparecía al volver a buscar en toda la lista.
- **Sin iniciar sesión:** la lista se lee de forma anónima, sin tu cuenta, tu nombre ni tu contraseña. Solo para obtener los paquetes hace falta tu sesión de Steam, como antes.
- **Gratis, pero aún no disponible:** esos paquetes se recuerdan y se añaden en cuanto salen. Lo que pasó con el programa cerrado se recupera en el siguiente inicio.
- **El catálogo de Steam también se mantiene al día:** la misma lista nombra cada juego, DLC y demo que acaba de cambiar. Con el catálogo de Steam activado, el programa los consulta en la tienda y escribe las respuestas directamente en la caché: precio, descuento, fecha de lanzamiento, reseñas, títulos nuevos. La actualización normal del catálogo sigue funcionando para lo que la lista de Steam ya no cubre.
- **Tú decides:** nueve opciones en el nuevo cuadro *En directo desde Steam* de Free Packages: con qué frecuencia, qué pasa al principio, de qué se avisa, si los hallazgos se obtienen al momento aunque Free Packages no esté en marcha (desactivado por defecto) y cuánto tiempo se recuerda todo.

### Cada juego trae consigo sus DLC gratis (2.4.6)

- **Primero el juego, justo detrás sus DLC:** cada vez que se añade un juego, el programa pregunta a Steam cuáles de sus DLC son gratis y los pone a continuación. El juego base ya está ahí, y «necesita el juego base» deja de pasarles.
- **Juegos que ya tienes:** se repasan en segundo plano, y otra vez a los 14 días. Lo encontrado aparece en la lista con su número de logros. Lo que cuesta dinero se descarta.
- **Gratis, pero solo desde Steam:** algunos DLC gratis no tienen paquete en la web y solo Steam puede añadirlos. Quedan entre los omitidos, un clic derecho los abre en Steam y, si quieres, el programa lo hace solo.
- **Tú decides:** nueve opciones en el nuevo cuadro *DLC gratis de tus juegos*: qué juegos, qué va primero, qué se añade sin iniciar, avisos y cada cuánto se vuelve a mirar.

### «19 sin cargar» aunque todo estaba ahí (2.4.7)

- **Bien contado:** Los paquetes del flujo en directo y los DLC gratuitos estaban en la lista, pero no en el número de *cargados*. La página pedía paquetes que ningún clic podía cargar. Ahora cuenta todo lo que está en la lista, y solo falta algo mientras la búsqueda de verdad no ha terminado.
- ***Cargar TODO* responde:** Mientras se añadían paquetes o el programa esperaba a Steam, un clic no mostraba nada. Ahora un breve mensaje indica el resultado.

### La ventana se quedaba parada aunque solo trabajaba el segundo plano (2.5.3)

- **Free Packages:** La página leía una y otra vez la larga lista de paquetes de Steam en la propia ventana. Ahora ocurre en segundo plano y solo cuando Steam ha cambiado la lista.
- **Inventario y estadísticas:** Los precios tras las comisiones se calculan una vez por precio en lugar de una vez por línea. Las estadísticas se cuentan al margen de la ventana.
- **Ningún juego perdido al actualizar:** Si Windows o un programa de limpieza había vaciado la carpeta temporal, algunos juegos no podían pasarse a la nueva versión. Ahora la carpeta simplemente se vuelve a crear.
- **El registro nombra al culpable:** Si la ventana no responde durante más de 1,5 segundos, el registro anota también qué otra parte del programa estaba ocupada.

## Comprobaciones antes de reclamar (0.6.2)

El programa pregunta a Steam qué tienes, qué está en tu lista de deseados e ignorados, y omite paquetes que Steam rechazaría igualmente (DLC sin juego base, sin página de tienda). Ahorra tiempo y activaciones.

**DLC, bandas sonoras y mods (0.9.2):** el juego base sale de los datos de la tienda de Steam o, en los mods de la comunidad, de la página de la tienda. Steam rechaza un paquete así sin su juego base con un HTTP 500 vacío; el programa comprueba entonces la tienda, omite el paquete para siempre (*needs the base game …*) y no lo cuenta como señal de cooldown.

**Desde el catálogo** (1.2.0): con *Guardar en caché todo el catálogo de Steam*, el juego base y la comprobación de pago/gratis salen primero del catálogo, y las aplicaciones gratis del catálogo que aún no tienes (0 € con paquete, free to play) se añaden a la lista.

**Free Packages: juegos base gratuitos, juegos de pago, botón Reintentar (0.9.3):**

- **Primero el juego base gratuito:** cuando un DLC necesita un juego base que es gratuito (free-to-play o regalo al -100 %), el programa añade primero el juego base y luego el DLC, en vez de omitir el DLC para siempre. Algunos free-to-play (p. ej. *Simutrans*) solo se añaden desde el cliente de Steam – entonces el DLC lo indica, y clic derecho › *Añadir juego base en Steam (cliente)* abre la ventana de instalación de Steam (ciérrala, el juego queda en la biblioteca).
- **Lo omitido vuelve solo:** los DLC que esperan un juego base vuelven a *Abiertos* en cuanto tienes el juego base.
- **Ya no se intentan juegos de pago:** la búsqueda «gratis» de Steam también muestra juegos en fin de semana gratuito o prueba (p. ej. *Battlefield 6* por 17,49 €). Ahora se omiten como *Cuesta dinero* antes de buscar siquiera una licencia.
- **Botón Reintentar arreglado:** *Reintentar omitidos ▾* abre un menú: todos los paquetes omitidos (salvo los ya tuyos y los omitidos a mano) o un tipo de motivo, cada uno con su cantidad. Antes solo recuperaba los «rechazados» y parecía no hacer nada. Los de «cuesta dinero» se revisan de nuevo tras una semana.

**Reintentar logros protegidos, recarga real de Free Packages, resaltado (0.9.4):**

- **🔄 Recargar empieza de verdad desde cero:** un pequeño diálogo pregunta qué borrar: caché de búsqueda (lista, total, número de logros), caché de detalles de la app (precios, juegos base), omitidos automáticos (cuesta dinero, falta el juego base, sin paquete gratis …) y, si quieres, tus propios omitidos. La elección se recuerda. Los títulos ya añadidos siempre se quedan. Los contadores empiezan en 0 y vuelven a crecer mientras se recorre toda la Store. *⚡ Cargar TODO*, en cambio, lo conserva todo y solo continúa donde se quedó la última búsqueda.
- **El resaltado desaparece:** un clic fuera de una lista (encima, en un botón, en otra lista) o en una zona vacía de la lista ahora quita la fila resaltada. Elegir una entrada del menú del clic derecho la conserva.

**Contadores durante la búsqueda, ventanas en el monitor correcto (0.9.7):**

- **Contadores durante la búsqueda:** *Cargados / Total* muestra el total de Steam con un *~* hasta que se cargan todas las páginas (Steam solo lo estima), y *abiertos* cuenta solo los títulos ya cargados – el mismo número que la pestaña *Abiertos*, p. ej. *10.530 abiertos · ~13.104 aún sin cargar*. Antes, los títulos aún sin cargar contaban como abiertos (23.634 en vez de 10.530). La línea de progreso dice *Cargados: 11.600 / ~24.704*.
- **Las ventanas se abren en el monitor correcto:** las ventanas adicionales (diálogo Recargar, historial, limpieza de licencias …) y los mensajes se abren centrados sobre la ventana del programa, en el mismo monitor. Antes, Windows las ponía arriba a la izquierda del monitor principal – con el programa a pantalla completa en un segundo monitor parecía un fallo.

**Un motivo claro en vez de «sin SubID gratuito» (0.9.8):**

- **Motivos claros en vez de «sin SubID gratuito»:** cuando una página de la tienda no ofrece nada que añadir, la lista dice ahora por qué: *cuesta dinero (17,49€, -75%)* en juegos solo rebajados o con fin de semana gratis, *Acceso anticipado sin opción de compra – ya no se vende a jugadores nuevos*, *retirado de la venta*, *aún no publicado (próximamente)*, *free-to-play solo a través del cliente de Steam* o *sin opción de compra en la página – retirado o no vendido en tu región*. Los títulos de pago van al grupo *cuesta dinero* y se revisan de nuevo tras una semana.
- Las entradas omitidas antes conservan su texto antiguo hasta que uses *Reintentar omitidos*.

**Acceso anticipado, playtests cerrados, Steam decide el límite (1.0.0):**

- **El acceso anticipado se reconoce:** la 0.9.8 aún escribía «sin SubID gratuito» para Idle Medieval Tavern. El motivo: cada página de la tienda de Steam lleva una regla de estilo que menciona la caja de compra, aunque la página no tenga ninguna, y la comprobación la tomaba por una. Ahora solo cuenta una caja de compra real, así que la lista dice *Acceso anticipado sin opción de compra – ya no se vende a jugadores nuevos*. Cuando `/api/appdetails` no sabe nada de una app (juegos retirados), también se lee la propia página de la tienda en vez de «sin página de tienda para tu cuenta».
- **Playtests cerrados:** Gridiron, NightSpawn y páginas parecidas solo ofrecen *Solicitar acceso* – la lista dice ahora *playtest cerrado – solo mediante «Solicitar acceso» en la página de la tienda*.
- **Steam decide el límite, no nuestro contador:** el contador propio (unos 30 cada 90 minutos) solo estima el límite de Steam; añadir a mano y la otra app pueden adelantarlo (mostraba 32/30 mientras añadir a mano seguía funcionando). Cuando dice «lleno», el siguiente paquete se intenta igualmente: si Steam lo acepta, Steam decide desde entonces hasta que informe del límite él mismo; solo entonces empieza el cooldown.

**Orden de obtención = orden de la lista (1.0.3):**

- **Primero lo que se ve arriba:** con *búsqueda en la tienda: más recientes* y la lista ordenada por logros, la app tomaba los títulos más nuevos (a menudo sin número de logros conocido, es decir, muy abajo en la lista) mientras la parte superior no se movía. Ahora toma los paquetes exactamente en el orden de la lista: el primer título se comprueba, se añade y sale de *Pendientes*, y el siguiente sube.

**Página de inicio de sesión con sesión activa = límite de activaciones (1.0.5):**

- **Se acabó el falso «sesión caducada»:** tras unos 30 paquetes en pocos minutos, Steam respondía a los siguientes enviándolos a su página de inicio de sesión, aunque la sesión estaba bien (la comprobación decía *conectado* cada vez). La app lo tomaba por una sesión caducada, la renovaba una y otra vez y al final pedía cookies nuevas. Ahora comprueba la sesión: conectado pero enviado a la página de inicio = límite de activaciones de Steam, así que empieza la espera normal y la sesión no se toca.

## El límite de Steam

Steam permite unas **30 activaciones cada 90 minutos** (ventana móvil). El programa las cuenta (`free_window_limit` / `free_window_minutes`, ajustables) y espera durante la pausa (91 minutos por defecto) en vez de saturar a Steam.

## Errores explicados

Cada respuesta de Steam (los 84 códigos de resultado de compra) se muestra en lenguaje claro, agrupada (límite, ya en posesión, bloqueo regional, …). **HTTP 403 con sesión válida** = paquete bloqueado, se omite. Si se rechaza un paquete, deciden otros al azar (`free_random_checks`, 2 de fábrica): si uno pasa, se omite el rechazado; si no, el programa hace una pausa. Clic derecho › *Omitir* / *Reintentar* a mano.

**Sin internet (0.8.9):** si no se puede contactar con Steam, no cuenta como rechazo. El programa muestra *Sin internet*, espera a que vuelva la conexión y luego reintenta el mismo paquete. Así, un corte nunca provoca una pausa ni un salto automático.

## Solo añadir paquetes (desde 1.0.5)

*Iniciar* solo añade paquetes. Con el bucle continuo (`pipeline_loop`) activado, los siguientes paquetes se traen automáticamente tras la espera. Logros y Tiempo de juego se inician por separado en sus propias pestañas; la antigua cadena automática (recargar biblioteca → logros → tiempo de juego) se eliminó en 1.0.5.

## Vigilante (0.6.9)

Busca cada N horas nuevos regalos (`free_watch_hours`, 0 = desactivado) y los reclama (o solo avisa).

## Limpiar licencias gratuitas (0.7.0)

Lista las licencias gratuitas de tu cuenta con tipo (juego, demo, DLC, software) y logros. Quita las que no quieras (p. ej. todas las demos). **Los juegos con logros están protegidos** por defecto.

**¿Por qué Free Packages mostraba de pronto ~29.000 entradas en vez de ~24.700?** Hasta 1.4.4 el catálogo completo de Steam añadía unos 4.600 juegos anunciados pero no publicados (*Próximamente*) que Steam llama gratis. No eran demos. Desde 1.4.5 siguen en la caché y solo aparecen al publicarse.

## Juegos gratis de otras tiendas (2.6.4)

Mira qué regalan Epic, GOG y Prime Gaming y te avisa. No hace falta iniciar sesión en esas tiendas y no se reclama nada por ti: el botón abre la página de la tienda, el resto es cosa tuya. Prime requiere una suscripción de pago a Amazon Prime, y Amazon no indica fecha de fin.

- **Una lista para tres tiendas:** *Paquetes gratis → Epic, GOG, Prime* muestra qué regalan ahora Epic, GOG y Prime Gaming, hasta cuándo, y qué está anunciado. Un clic abre la página de la tienda.
- **Avisa a tiempo:** los nuevos juegos gratis se anuncian en el PC, en el móvil y, si quieres, en Discord y similares. En «Avanzado» puedes añadir un recordatorio antes del final y los juegos anunciados. Lo que marques no se vuelve a mencionar.
- **Sin iniciar sesión y sin reclamar:** la aplicación solo lee páginas públicas. Conseguir el juego es cosa tuya; es el amigo que grita «¡pizza gratis!», pero no te la lleva a casa.
- **Sincera con Prime:** Amazon solo indica el día de inicio, nunca el final, así que la lista dice «sin fecha de fin». Los juegos de Prime requieren una suscripción de pago a Amazon Prime.
