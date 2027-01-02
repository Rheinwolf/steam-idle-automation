# Control desde el celular 📱

Controla el programa de la PC desde tu celular – sin nube, sin cuenta. El celular habla directamente con tu PC.

## Dos formas

| | Página del navegador | Aplicación móvil |
|---|---|---|
| Instalar | nada – abrir la página, *Añadir a pantalla de inicio* | `.apk` Android / `.ipa` iPhone de la versión |
| Varias PC | no | sí |
| Notificaciones en segundo plano | limitadas | sí |

## Activar (PC)

*Ajustes → Control desde el celular* (2.8.9)

**1. Activar**

Mira y controla este programa desde el celular. Tres pasos y listo.

**2. ¿Dónde quieres usar el celular?**

- **Solo en casa:** El celular y la PC están en la misma Wi-Fi. No hay que configurar nada más.
- **En casa y fuera:** En casa todo sigue yendo por tu Wi-Fi. Fuera se suma tu propio buzón gratuito de Cloudflare. Vinculas el celular una sola vez y después cambia de camino por sí solo.

## Emparejar (celular)

### Solo en casa

1. El celular debe estar en la misma Wi-Fi que esta PC.  
2. Abre la app, toca “Añadir PC” y escanea este código QR. Sin la app: escanéalo con la cámara y abre el enlace en el navegador.  
3. Si Windows pregunta por el cortafuegos, haz clic en “Permitir acceso”.  
Solo hay que hacerlo una vez por celular.  

### En casa y fuera

1. Abre la app del celular. Da igual dónde estés, los datos móviles y una VPN no molestan.  
2. Toca “Añadir PC” y escanea este código QR.  
Basta una vez por celular. Después cambia de camino por sí solo: tu Wi-Fi en casa, tu buzón fuera.  
No enseñes el código a nadie más, porque deja entrar a un celular.  

## Instalar la app

- **Android:** descarga `SteamIdleAutomation-vX.Y.Z-Android.apk`, ábrelo y permite una vez *Instalar apps desconocidas*. Las actualizaciones se instalan encima.
- **iPhone:** descarga `…-iOS-unsigned.ipa` e instálalo con [Sideloadly](https://sideloadly.io/) y tu Apple ID gratuito. Apple deja funcionar estas apps 7 días; Sideloadly las renueva mientras se ejecuta en la PC.

## Qué puedes hacer

Resumen con progreso y tiempo restante; iniciar/detener Tiempo de juego, Logros y Free Packages; listas con búsqueda; iniciar un solo juego; cambiar juegos a la vez; leer el registro; recibir notificaciones (objetivo alcanzado, paquetes añadidos, sesión terminada). Los logros solo empiezan tras confirmarlo en el celular.

**Alarma sin conexión:** si una PC no responde durante 30 minutos (15–240, ajustable por PC), el celular te avisa una vez, y otra vez cuando vuelve.

## Seguridad

- **Desactivado por defecto.**
- Cada petición necesita el código; 10 códigos erróneos bloquean esa dirección un minuto. *Nuevo código* desconecta todos los celulares.
- **Cifrado (0.7.7):** HTTPS con un certificado que crea la propia PC. El QR lleva su huella, así que la app solo acepta *tu* PC (pinning) – nadie en la misma Wi-Fi puede escuchar. Desde 0.8.2 el certificado se crea con la biblioteca probada `cryptography`/OpenSSL.
- **Nuevo certificado:** nunca / en cada inicio (defecto) / cada X días o semanas. Los celulares emparejados lo adoptan solos.
- Un navegador avisa una vez por certificado (autofirmado) – es lo esperado.

## Sigue emparejado (1.2.2)

- El código de emparejamiento, la contraseña de emparejamiento, la clave de la API de Steam, la clave de IsThereAnyDeal y la clave de IA se guardan **cifrados** en `config.json` (DPAPI de Windows: solo tu cuenta de Windows en esta PC puede abrirlos). Los valores en texto plano de versiones anteriores se cifran en el primer inicio. Tras reiniciar la app o la PC, el teléfono simplemente vuelve a conectarse.
- La app del teléfono guarda sus emparejamientos en el almacenamiento seguro del teléfono (Keystore / Keychain).
- **¿Nueva dirección IP?** La app pregunta en la red de casa por su PC (con un ID derivado de la contraseña de emparejamiento) y adopta la nueva dirección sola. iPhone: las apps instaladas por sideloading quizá no puedan enviar esta búsqueda; escribe la nueva dirección una vez.

## Códigos de un solo uso (1.2.2)

- La app ya no envía el código fijo, sino un **código de un solo uso de 8 dígitos** (TOTP, RFC 6238, HMAC-SHA256) que cambia cada 30 segundos y se genera a partir de la contraseña de emparejamiento. Un código interceptado no vale nada medio minuto después.
- Un emparejamiento nuevo recibe una **contraseña aleatoria de 128 caracteres**. *🔑 Contraseña para códigos de un solo uso …* crea una nueva o usa la tuya (16–128 caracteres visibles). Cambiarla desconecta todos los teléfonos: vuelve a escanear el código QR.
- Los relojes del teléfono y de la PC pueden diferir un poco; la app lo corrige sola. La página del navegador sigue usando el código de emparejamiento.

## Ajustes de la app (1.2.2)

Ícono de engranaje en la app: **Pantalla de inicio**: automática (directo a la PC si solo se muestra uno), siempre la vista general, la última PC abierta o una PC fija. **PC mostradas**: oculta las PC que no usas; siguen emparejados.

## App del celular: directo a la PC principal (2.2.4)

- **La lista de PC se puede desactivar:** Si se desactiva, la app se abre siempre con tu PC principal y desaparece la flecha de arriba a la izquierda. Tus otras PC y la opción de añadir una PC están entonces en la pestaña de ajustes. La opción está arriba del todo en los ajustes de la app, en la pantalla de inicio; allí también se elige la PC principal.
- **Se muestra el camino:** Bajo el nombre de la PC ves ahora cómo está conectado el celular: red doméstica, Tailscale o Cloudflare.

## App del celular: ping y novedades (2.2.6)

- **Botón Ping:** En el resumen, debajo de las tarjetas. Presiona, espera y aparecen los milisegundos de todo el viaje del celular a la PC y de vuelta, junto con el camino seguido. Un toque en la tarjeta muestra las últimas mediciones, qué se mide y las opciones.
- **Novedades en la app:** Toca la versión de la app en los ajustes: todas las versiones, la más nueva primero, en tu idioma, con búsqueda y marcas para la versión del celular y la de la PC. Queda una copia en el celular, así que también se lee sin internet.

## App del celular: historial de pings (2.3.3)

- **Se guarda cada ping:** La PC anota cada medición en su base de datos de caché y el celular carga el historial desde allí, de un día, una semana o todo. Un celular nuevo o una app reinstalada muestra enseguida las mediciones antiguas. En la PC puedes desactivarlo o elegir cuánto tiempo se guardan.
- **Dos direcciones:** Del celular a la PC cronometra el celular; de la PC al celular, la PC. Ambas son viajes de ida y vuelta, porque para medir solo la ida harían falta dos relojes iguales al milisegundo.

## App móvil: el registro como mini terminal (2.4.8)

- **Carga como en una película de hackers:** Abre *Registro* y el registro real de la PC pasa línea a línea. Cada línea de estado está medida: el camino a la PC, el cifrado, lo rápido que respondió la PC y cuántas líneas han llegado, en número y en porcentaje.
- **Sigue en directo:** Las líneas nuevas aparecen abajo por sí solas. Sube para leer con calma y un toque te devuelve a la línea más reciente. Se puede copiar todo el registro. Tras reiniciar el programa, la PC también muestra las últimas líneas de antes.
- **Se acabó el “vacío” por error:** La página decía “El registro está vacío” incluso mientras cargaba o cuando la PC no respondía. Ahora dice qué ocurre y por qué. En el iPhone el fondo vuelve a llenar todo el ancho.
- **Todo ajustable:** Velocidad (o sin espectáculo), una vez por visita o siempre, verde, ámbar, blanco o el color de la app, número de líneas, tamaño de letra y ajuste de línea.

### El registro en el celular va en directo y es tan largo como quieras (2.7.4)

- **En tiempo real:** una línea nueva aparece en el celular en el momento en que la PC la escribe, también fuera de casa a través de tu buzón de Cloudflare. Hasta ahora llegaban paquetes enteros de líneas cada pocos segundos.
- **Tantas líneas como quieras:** elige 100, 200, 500, 1000, 2000, 5000 o todo el archivo de registro, arriba en la página del registro. Todo pasa volando, y hasta un archivo enorme aparece rápido en pantalla.
- **El archivo de registro completo:** el celular muestra ahora lo que la PC escribe en su archivo de registro, no solo las líneas de la ventana del programa. Puedes volver a lo anterior y elegir en directo, cada 3, 5 o 15 segundos, o solo a mano.
- **Qué necesita:** la PC y la app desde esta versión. Con una PC más antigua, la página busca líneas nuevas cada 3 segundos.

### El registro ya no se corta al cargar (2.8.3)

- **Llega todo de verdad:** con “Todo”, el registro podía pararse tras unos miles de líneas, porque una sola respuesta perdida terminaba toda la carga. Con datos móviles, a través de una VPN o de tu buzón de Cloudflare, eso pasa con facilidad. Ahora la app vuelve a preguntar sola y sigue exactamente en la misma línea, sin huecos ni repeticiones.
- **Se adapta a la conexión:** los trozos crecen si es rápida y se encogen si es mala. Si la conexión falta más tiempo, todo lo cargado se queda, y la carga sigue sola en cuanto vuelve, o con “Seguir cargando”. Solo la app del celular tiene que ser nueva.

## Dile a tu PC qué hacer: comandos de voz en la app del celular (3.1.1)

- **Decirlo o escribirlo:** un botón de micrófono en el resumen abre la página. “Inicia Portal 2”, “Detén todo” y “12 juegos a la vez” funcionan, y la PC encuentra el juego aunque el nombre se haya entendido a medias.
- **Primero se muestra, luego se ejecuta:** ves lo que se oyó y lo que haría la PC, y solo tu toque lo ejecuta. Si quieres, se ejecuta tras 3 segundos o solo pregunta si hay dudas. Desbloquear logros siempre necesita su propio toque.
- **Sin servicio nuevo ni costes:** escucha el reconocimiento de voz del teléfono y tu PC entiende la frase, en 36 idiomas. La app de Android no tiene acceso al micrófono; el iPhone pregunta una vez.
- **iPhone: también con Siri y Atajos:** “Comando para GAMING-PC” pide la frase, repite lo que entendió y luego lo hace.

## App de Android: rehecha desde cero con el aspecto Pixel (2.5.0)

- **Las piezas de Google:** La app de Android usa ahora el diseño más nuevo de Google, Material 3 Expressive: los colores de tu fondo de pantalla, números grandes, ondas de progreso en movimiento e imágenes reales de los juegos. Se ve y se mueve como las apps de un Pixel.
- **Todo vuelve a estar:** Vinieron todas las páginas, avisos y ajustes, además del total de horas en directo con dos decimales y un botón para los ajustes rápidos. La descarga baja de 58 MB a menos de 4 MB.
- **Emparejar una vez más:** Instálala sobre la app antigua y vuelve a escanear el código QR de tu PC. La app te lo recuerda. En la PC no cambia nada. Android 17 pregunta además si la app puede hablar con los dispositivos de tu red doméstica.
- **Dos apps de verdad:** Las dos apps móviles están escritas ahora en el lenguaje de su teléfono, el código Flutter común desapareció. Por eso el archivo adicional para iPhone con iOS anterior a 17 termina con la v2.4.9.

## El resumen del año ya está también en el celular (2.7.7)

- **El expediente laboral de tu PC para pasar con el dedo:** portada, entradas y salidas, turnos, tareas, méritos y carta de recomendación, con las mismas cifras que en la app de escritorio. El sello también cae aquí, y lo notas.
- **Con Steam Replay:** las cifras de Steam aparecen junto a las de tu PC. Es la PC quien pregunta a Steam, así que tu sesión se queda en la PC.
- **Dónde está:** todo el año en la página “Biblioteca” y, en torno a Año Nuevo, directamente en la primera página de la app del celular. También puedes ver años anteriores.
- **Lo que eliges en la PC vale aquí:** se respetan los nombres ocultos, la carta sobria y la página de Steam Replay. La PC y la app del celular necesitan esta versión o una más nueva.

## Panel informativo tras un corte de internet (2.5.1)

- **Panel en el celular:** La próxima vez que abras la aplicación móvil aparece un panel una sola vez: cuánto tiempo estuvo fuera la PC, qué siguió en marcha y qué llegó. Un mensaje avisa cuando la PC volvió y cómo terminó la comparación.

### Marcar los cortes de internet, consultarlos después y ver todas las direcciones IP (2.8.5)

- **Marcado, y desaparece:** el aviso sobre un corte tiene un botón “Marcar como leído”. Después desaparece del resumen, en la PC y en cada celular. Antes se quedaba un día entero.
- **Historial de los cortes:** la PC anota cuándo faltó internet, cuánto tiempo y si después llegó todo a Steam. La PC y el celular lo muestran en “Internet y direcciones IP”, con la cantidad, el tiempo total y el más largo. Tú decides cuánto se guarda, si cuentan los cortes breves y si se anota algo (*Ajustes → Caché*).
- **Qué dispositivo tiene qué IP:** la misma página muestra las direcciones de la PC y de tus celulares: red doméstica, red móvil, VPN y la dirección que ve internet, con su país. Un toque la copia. La dirección en internet viene de Cloudflare; se puede desactivar.
- **Cloudflare sigue siendo Cloudflare:** la app del celular decía a veces “red doméstica” aunque estaba conectada por Cloudflare. Tomaba “aún no se sabe” por “en casa”. Ahora muestra la vía que tomó de verdad la última respuesta, y nada mientras no haya ninguna.

### Alarma: cuánto falta, por qué y cómo arreglarlo (2.8.6)

- **Se acabó el “algo va mal”:** la alarma nombra cada juego afectado, con las horas en la aplicación, las horas en Steam, la diferencia entre ambas y el momento desde el que Steam ya no cuenta. Debajo aparece la causa probable, por ejemplo un corte de internet con sus horas, en la PC y en el celular.
- **Reparar con un toque:** “Reiniciar el juego” cierra el juego, lo vuelve a iniciar y recupera el tiempo que falta. Con “Reparar automáticamente”, la aplicación lo hace sola, como mucho dos veces por juego; después dice qué más puede ayudar. Ambas cosas se pueden desactivar, y la página muestra qué se reparó y si Steam vuelve a contar.
- **Alarma más temprana:** una actualización de la aplicación ya no hace empezar la espera desde cero. En un juego ya terminado bastan 30 minutos de menos para un aviso, en lugar de tres horas. Ambos límites están en los ajustes.

## La app de Android se actualiza sola (2.5.2)

- **Actualizaciones automáticas (Android):** La app busca una versión nueva en GitHub, la descarga y la instala. Permítele una vez instalar aplicaciones; desde Android 12 ya no pregunta después. En celulares más antiguos, Android pregunta cada vez. El botón para hacerlo al momento está arriba del todo en las novedades.
- **Como prefieras:** Instalar sola, descargar y preguntar, solo avisar o desactivado. En “Avanzado”: cada cuánto mira, solo con Wi-Fi, cuándo puede instalar, solo durante la carga.
- **Comprobado antes de instalar:** La app compara la suma de comprobación del archivo con la de GitHub y su firma con la propia. Un archivo que no coincide se elimina.
- **iPhone:** Apple no permite que una app instalada desde una computadora se sustituya a sí misma. La app avisa cuando hay una versión nueva y lleva al archivo.

## App de Android: volver a una versión anterior, y un nombre nuevo (2.7.5)

- **Volver a una versión anterior:** abre una versión anterior en el registro de cambios de la app de Android y toca el botón para volver. Un aviso dice qué puede salir mal y qué pierdes. “Continuar” queda bloqueado 10 segundos. La app comprueba el archivo de GitHub antes de usarlo.
- **Desde la v2.7.5 todo se conserva:** estas versiones se sustituyen en ambos sentidos, con tus PC vinculadas, ajustes y mensajes. La app anota antes tus ajustes y al volver recupera lo que la versión antigua perdió.
- **Anteriores a la v2.7.5:** Android solo lo permite tras desinstalar, y eso borra las PC vinculadas, ajustes y mensajes del teléfono. La app deja el archivo comprobado en “Descargas” y muestra los tres pasos que faltan. En la PC no cambia nada.
- **Actualizaciones automáticas después:** de forma predeterminada la app solo avisa de versiones nuevas y no vuelve a subir sola. Se elige en los ajustes avanzados de actualizaciones de la app.
- **Nombre nuevo:** la app del celular se llama ahora *SIA: Remote Control* en Android y iPhone, abreviado *SIA Remote* bajo el ícono. SIA significa Steam Idle Automation. Tus PC vinculadas se conservan. En el iPhone no se puede volver atrás porque Apple no lo permite.

## Android: un widget para la pantalla de inicio (3.1.0)

- **Tu PC en la pantalla de inicio:** el widget muestra el progreso, el tiempo restante y los juegos en marcha con su carátula, que se llena de color a medida que se acerca la meta. Se adapta a su tamaño, desde una tira estrecha hasta una lista entera. Un toque abre la página correspondiente o el juego, un botón vuelve a preguntar y otro inicia o detiene. El widget solo puede detener los logros, porque la app pregunta antes de desbloquearlos.
- **Cada widget con sus propios ajustes:** qué PC, tiempo de juego, logros, paquetes gratis o todo de un vistazo, claro u oscuro, transparencia, tamaño del texto, número y orden de los juegos y mucho más. Añádelo en los ajustes de la app o manteniendo presionado un hueco libre de la pantalla de inicio; desde Android 12, mantén presionado el widget para cambiarlo.
- **Cuida la batería, también fuera de casa:** pregunta cada 30 minutos (ajustable, o solo al tocar), hace una pausa con poca batería y funciona también a través de tu buzón de Cloudflare. Mientras la app o “Avisar al instante” esté activa, simplemente escucha. Si no se llega a la PC, se quedan los últimos números con su hora. En la demo solo muestra la PC inventada.
- **Android: “Mostrar portadas de juegos” se puede desactivar:** entonces ni la app ni el widget cargan imágenes de Steam. La política de privacidad ya prometía este interruptor, pero hasta ahora solo lo tenía la app del iPhone.

## iPhone: el widget alcanza a Android (3.1.3)

- **Versión grande, tiempo restante y botones:** el widget ahora también existe en grande, y extragrande en el iPad, con una lista de los juegos en marcha cuya carátula se llena de color. Muestra el tiempo restante. Un botón vuelve a preguntar, otro inicia o detiene, sin abrir la app. Los logros solo se pueden detener allí, porque la app pregunta antes de desbloquear.
- **Cada widget con sus propios ajustes:** mantenlo presionado y elige “Editar widget”. Qué PC, qué área o todo de un vistazo, claro u oscuro, color, tamaño del texto, número y orden de los juegos, cada cuánto pregunta y mucho más.
- **Pregunta a la PC por sí mismo:** cada 30 minutos o como elijas, también a través de tu buzón de Cloudflare. En modo de bajo consumo hace una pausa. Si no se llega a la PC, quedan los últimos números con su hora.
- **Un widget vacío dice por qué:** al tocarlo se abre una página nueva de la app con el motivo, instrucciones y una vista previa. El archivo para iPhone ahora indica el espacio común de la app y los widgets, para que AltStore y SideStore puedan crearlo. Con Sideloadly y un Apple ID gratuito el widget probablemente seguirá vacío.

## Ajustes del celular reordenados, iguales en todas partes desde el principio (3.1.5)

- **Todos los ajustes de la PC en un solo lugar:** al final de la página de la PC en la app está ahora la entrada “Todos los ajustes de la PC”. Incluye también la página de diseño de la PC, y muchos botones funcionan desde allí, por ejemplo una nueva comprobación o un mensaje de prueba. Lo que solo se puede hacer en la PC, como introducir claves, iniciar sesión y borrar, aparece allí con su nombre en lugar de faltar sin más.
- **Los mismos ajustes en todas partes, activado desde el principio:** justo encima eliges si se comparte y qué. Tu PC y sus celulares se ponen ahora de acuerdo solos. El celular lo dice una vez, y un toque lo deshace y recupera sus propios ajustes. Quien ya dijo que no sigue tranquilo.
- **Nuevo interruptor en la PC:** “Sincronizar también los celulares” en los ajustes del control remoto, activado desde el principio. Los celulares que no pueden cambiar ajustes quedan fuera.
- **Sigue sin compartirse nunca:** el diseño, los colores y todo lo secreto. Aquello con lo que un celular podría quedarse sin acceso se sigue cambiando solo en la PC.

## Las apps de Android y iPhone al mismo nivel (3.1.4)

- **Android, sin abrir la app:** el progreso en directo se puede limitar al tiempo de juego, los logros o los paquetes gratuitos, detiene todo con un botón y muestra una cuenta atrás hasta el próximo juego terminado. Al mantener presionado el ícono aparecen estado, tiempo de juego, paquetes gratuitos y detener.
- **Android, en la app:** inicia y detén un juego desde la lista, comparte su página de la tienda, filtra sus logros y mira cuándo los desbloqueaste. Ajustes nuevos: cada cuánto se renuevan los números, pregunta antes de detener, vibración y vista previa oculta en el selector de apps (desde Android 13).
- **iPhone:** las listas siguen cargando solas al llegar al final. Si iOS bloquea la cámara o las notificaciones, la app ahora lo dice y lleva al ajuste correcto en lugar de mostrar una imagen negra o nada.
- **Al mismo paso:** estos ajustes viajan ahora entre Android y iPhone, también qué horas cuentan para la clasificación. Los colores y el diseño siguen siendo propios de cada dispositivo. Lo que solo permite un sistema se queda allí, por ejemplo la actualización automática en Android.

## Un botón Guardar en lugar de cambiarlo todo al instante (3.1.6)

- **Botón Guardar:** los ajustes que rehacen la lista en marcha (minutos por juego, objetivo, orden, exclusiones y más) ahora esperan hasta que presiones “Guardar”. Al guardar se detienen todos los juegos en marcha y se empieza de nuevo con los nuevos ajustes. El tiempo transcurrido cuenta.
- **Android y iPhone:** los mismos ajustes tienen allí el mismo botón. Varios cambios van juntos a la PC.

## Comparar logros (3.2.6)

- **También en Android y iPhone:** “Comparar logros” en la página de estadísticas de la aplicación y en la página de cada juego: la clasificación, un amigo y cada logro de un juego con su fecha. En la PC decides qué celulares pueden verlo (`remote_friend_achievements`): como con las horas, todos, los que tienen “Control”, solo los de administrador o ninguno. Va cifrado por el camino y el celular no guarda nada.

## Toda la app del celular en tiempo real (3.7.1)

- **Lo que pasa en la PC está al momento en el celular:** cada página que muestra algo de tu PC se actualiza sola, hasta una vez por segundo. Vale para el resumen, las listas, las estadísticas, las descargas y todas las demás. Hasta ahora cada página volvía a preguntar cada pocos segundos.
- **Solo viajan los cambios:** la PC espera a que algo sea distinto y entonces envía solo esa parte. Mientras no pasa nada, casi no se envía nada.
- **Gratis también fuera de casa:** a través de tu buzón de Cloudflare la app mantiene ahora una línea abierta mientras la miras. Cloudflare cuenta veinte mensajes en ella como una petición. La PC también lleva la cuenta: tras muchas horas en un mismo día envía con menos frecuencia, cada 5 y después cada 30 segundos, para que el límite gratuito alcance.
- **Configura el buzón una vez más:** la línea abierta necesita su nueva versión. La PC te avisa, son unos pocos clics y no hay que volver a vincular ningún celular. Hasta entonces, fuera de casa la app pregunta cada pocos segundos como antes.
- **Android e iPhone:** las dos apps saben hacerlo. En los ajustes de la app, “Actualizar en tiempo real” ofrece “Siempre”, “Solo por la vía directa” y “Desactivado”. Todavía no se ha probado en un iPhone real.

## Una noche de juegos con tus amigos de Steam (3.6.7)

- **En Android y iPhone:** los mismos grupos, filtros y sorteo, también en la demo. En la PC decides qué celulares pueden verlo (`remote_night`): como con las horas, todos, los que tienen “Control”, solo los de administrador o ninguno. Los nombres viajan cifrados y el celular no guarda nada.
- Los nombres de tus amigos y qué juegos tienen van entonces de esta PC al celular, siempre por la línea cifrada. Steam muestra ambas cosas a todos de todos modos, y el celular no guarda nada.

## Compara tu tiempo de juego con amigos también en el celular (3.2.1)

- **Android y iPhone:** la comparación con tus amigos de Steam se abre ahora desde la página de estadísticas de la aplicación: tu puesto, quién está justo por encima y por debajo, todos en orden y cada juego junto al amigo que más lo jugó. Todas las horas o las dos últimas semanas, con búsqueda.
- **Un amigo:** toca un nombre para ver lado a lado cada juego que tienen los dos, todos o solo aquellos en los que uno va por delante. “Leer de nuevo” vuelve a preguntar a Steam a través de la PC.
- **Los nombres siguen en tus manos:** solo van a celulares vinculados y solo por la línea cifrada, y el celular no guarda nada. En la PC eliges qué celulares pueden verlos: todos, los que pueden controlar, solo los de administrador o ninguno (`remote_friends`).

## Los dos tiempos en el celular: para los juegos actuales y con todos los paquetes gratis (3.7.2)

- **El descanso, sin trampa:** mientras Free Packages está en marcha, la página Tiempo de juego del celular muestra dos tiempos, cada uno con su porcentaje, igual en Android y iPhone: hasta que terminen los juegos actuales y hasta que termine también todo lo que Free Packages aún va a traer. Debajo se ve cuántos paquetes faltan por llegar y cuándo debería estar todo listo. La página del navegador también lo muestra.
- **Una sola estimación para todos:** la aplicación de escritorio, los celulares y la página del navegador calculan ahora con los mismos números. Hasta ahora los celulares no sabían que Free Packages sigue añadiendo juegos ni que los logros le quitan ranuras al tiempo de juego.

## El inicio de sesión en Steam con el celular vuelve a funcionar, con aviso antes de caducar (3.7.3)

- **Steam quiere verlo con sus propios ojos:** la app de Steam ya no acepta un enlace de inicio de sesión abierto por otra app, insiste en escanear. Por eso la PC muestra ahora el código QR en grande por delante de todo, y la app del celular lleva al escáner de Steam, igual en Android y iPhone. Si la app de Steam está en un segundo dispositivo, el celular puede mostrar el código él mismo.
- **Avisado antes de que se apague la luz:** si el inicio de sesión ya no puede renovarse solo, por ejemplo tras un Windows nuevo, la PC y el celular lo dicen mientras aún vale, con las horas que quedan. Hasta ahora simplemente se paraba un día después. Ambas cosas se pueden desactivar.

## El tiempo de juego se arma con bloques, en su propia página (3.1.7)

- **Bloques en lugar de una larga lista de ajustes:** qué se ejecuta, cuánto tiempo y en qué orden se elige ahora en la propia página Tiempo de juego. Un plan se compone de bloques que van uno tras otro, por ejemplo: primero los juegos de pago hasta entre 36 y 384 horas, luego todos los gratuitos hasta 10 horas. Puedes guardar varios planes y cambiar entre ellos.
- **Android y iPhone:** los mismos bloques se abren desde la página Tiempo de juego de la aplicación.

## Vigilancia de tarjetas (3.3.1)

- **También en Android y iPhone:** la página de tarjetas dice cuándo miró la PC, cuándo volverá a mirar y a qué espera. Todos los ajustes están ahí también.

## Vigilar y guardar tus mods del Workshop (3.5.9)

- **En Android y iPhone:** la misma lista con búsqueda y filtros, también en la demo. Desde ahí puedes iniciar otra comprobación o una copia; los archivos se quedan siempre en la PC y nunca se envían carpetas.
- Los celulares ven los mods con su estado y tamaño, nunca una carpeta de esta PC. Las copias quedan siempre en la PC. Los juegos ocultos siguen ocultos.

## Programas que empiezan y terminan con tus juegos (3.5.8)

- **En Android y iPhone:** ves qué programas están abiertos y qué pasó por último, también en la demo, y puedes activar o desactivar cada uno. Un celular no puede añadir ni iniciar programas y nunca ve archivos ni carpetas.
- El celular ve los nombres de los programas, si están abiertos y lo último que pasó, nunca un archivo o carpeta. Los celulares que pueden controlar activan o desactivan un programa, pero no añaden ni inician ninguno.

## Tus juegos de otras tiendas, comparados con Steam (3.5.6)

- **En Android y iPhone:** la misma lista con búsqueda y filtros, también en la demo. Nunca se envían carpetas, los juegos ocultos quedan fuera y tú decides qué celulares la ven.
- El celular recibe los nombres, las tiendas, si un juego está instalado, tus horas y la coincidencia con Steam. Nunca una carpeta. Los juegos ocultos quedan fuera.

## Tus propias notas, valoraciones y estados para cada juego (3.5.5)

- **En Android y iPhone:** leer, escribir, valorar y fijar desde el sofá, también en la demo. Si la nota se cambió mientras tanto en la PC, no se sobrescribe nada y se te avisa. El celular no guarda ninguna copia y tú decides qué celulares ven las notas.
- El celular recibe todo lo que escribiste, tus puntuaciones, los estados y tus horas, siempre cifrado. No guarda nada. Los celulares que pueden controlar también pueden escribir. Los juegos ocultos quedan fuera.

## Ver las partidas de tu Steam Cloud y copiarlas a tu PC (3.5.3)

- **En Android y iPhone:** la misma lista con búsqueda y filtro, también en la demo, y un botón para que la PC copie un juego o todos. Las copias siempre quedan en la PC, y el celular no ve nombres de archivo.
- Los celulares ven los juegos con el número y tamaño de sus archivos, nunca nombres ni contenidos. Las copias van siempre a la PC. Los juegos ocultos quedan fuera.

## Cuántas personas juegan ahora mismo a tus juegos (3.5.2)

- **En Android y iPhone:** la misma lista con búsqueda y filtro, también en la demo. Los juegos ocultos no aparecen.
- El celular recibe los nombres de tus juegos, cuántas personas los juegan y tus horas. Los juegos ocultos quedan fuera.

## Ver, cambiar y recuperar los parámetros de lanzamiento de todos tus juegos (3.5.0)

- **En Android y iPhone, solo para leer:** un parámetro de lanzamiento puede iniciar cualquier programa, así que ningún celular puede cambiarlos. La PC tacha las contraseñas y claves antes de enviarlos.
- Solo para leer: un parámetro puede iniciar cualquier programa, por eso solo se cambian en la PC. Las contraseñas y claves van tachadas, los juegos ocultos quedan fuera.

## Ver qué DLC les faltan a tus juegos y cuánto cuestan (3.4.9)

- **También en Android y iPhone:** la página “DLC de tus juegos” de la biblioteca muestra las mismas listas. El celular no guarda nada.
- El celular recibe los nombres y precios de los DLC que faltan y cuántos DLC tienes de cada juego. Los juegos ocultos quedan fuera.

## Ver cuáles de tus juegos ya no se pueden comprar (3.4.7)

- **También en Android y iPhone:** la página “Ya no se vende” de la biblioteca muestra la misma lista. El celular no guarda nada de eso.
- El celular recibe los nombres de estos juegos, desde cuándo faltan y tus horas en ellos; si quieres, también los de tu lista de deseados. Los juegos ocultos quedan fuera.

## Las descargas de Steam de un vistazo (3.4.6)

- **También en Android y iPhone:** la página “Descargas de Steam” de la biblioteca muestra lo mismo. Un celular que puede controlar puede hacer que el idle se aparte o siga. El celular no guarda nada de eso.
- El celular recibe el nombre y el tamaño de lo que Steam descarga y descargó, la velocidad y si el idle se aparta. Ninguna carpeta. Un celular con permiso de control puede hacer que el idle se aparte o siga.

## Acabar con la pila de la vergüenza (3.4.4)

- **También en Android y iPhone:** la página “Pila de la vergüenza” de la biblioteca muestra las mismas listas. Un celular que puede controlar también puede fijar el estado de un juego. El celular no guarda nada de eso.
- El celular recibe los nombres de tus juegos con su estado, tus propias horas, la duración y cuándo jugaste de verdad por última vez. También puede cambiar el estado de un juego.

## Una vitrina con tus logros más raros (3.4.3)

- **También en Android y iPhone:** la página “Vitrina de trofeos” de la biblioteca muestra las mismas listas y el interruptor. El celular no guarda nada.
- El celular recibe los nombres de tus logros más raros con su juego, los puntos y las sumas. Los juegos ocultos quedan fuera.

## Un diario de lo que jugaste de verdad (3.4.1)

- **También en Android y iPhone:** la página “Diario de juego” de la biblioteca muestra las mismas listas. El celular no guarda nada y no puede borrar nada.
- El celular recibe cuándo y cuánto has jugado a cada juego, y las horas reales de tu biblioteca. Desde el celular no se puede cambiar ni borrar nada.

## Qué juegos pueden irse cuando una unidad está llena (3.4.0)

- **También en Android y iPhone:** la página “Hacer espacio” de la biblioteca muestra cada unidad y la misma lista. Los celulares que pueden controlar la PC pueden proteger un juego. Desde el celular no se puede desinstalar nada.
- El celular recibe el nombre corto de cada unidad, el espacio libre y, por juego, nombre, tamaño, horas propias, última partida y antigüedad de la copia de las partidas. Ninguna carpeta. Desde el celular no se puede desinstalar nada.

## Las capturas se copian solas en tu propia carpeta (3.3.8)

- **También en Android y iPhone:** la página “Capturas” de la biblioteca muestra cuántas imágenes tiene cada juego y cuántas están copiadas. Los celulares que pueden controlar la PC pueden mandar copiar las nuevas. Las miniaturas en el celular están desactivadas hasta que las permitas en la PC, porque en las capturas pueden verse chats o nombres.
- A esos celulares solo van los nombres de los juegos, cantidades, fechas y tamaños. Un celular que puede controlar también puede mandar copiar las imágenes nuevas.
- Desactivado hasta que lo actives, porque en las capturas pueden verse chats o nombres. Solo se envía la miniatura de Steam, de unos 200 píxeles de ancho, por la conexión cifrada y solo cuando abres un juego en la app. El celular no la guarda.

## La comprobación de Steam nota cuando Steam cambia algo (3.3.7)

- **También en Android y iPhone:** la página “Revisión de Steam” de la biblioteca muestra cada línea, con lo que necesita atención primero. Los teléfonos que pueden controlar la PC pueden iniciar una comprobación. En la PC eliges qué teléfonos la ven.
- La página solo muestra qué respuestas son las esperadas, nunca lo que dicen.

## Tu nivel de Steam y el camino más barato para subir (3.3.5)

- **También en Android y iPhone:** la página “Nivel de Steam” de la biblioteca muestra nivel, objetivo y lista. Los teléfonos que pueden controlar la PC pueden hacer que pregunte de nuevo a Steam y busque sets más baratos. En la PC eliges qué teléfonos la ven.
- A esos celulares van tu nivel, tus XP y las insignias del camino más barato. Un celular que puede controlar también puede hacer que la PC pregunte de nuevo a Steam.

## Las partidas guardadas se copian solas (3.3.4)

- **También en Android y iPhone:** la página “Partidas” de la biblioteca muestra qué juegos tienen copias, de cuándo son y cuánto ocupan. Los teléfonos que pueden controlar la PC pueden iniciar una copia allí. Al teléfono nunca llega ningún archivo, y las copias solo se restauran en la PC.
- A esos celulares solo van los nombres de los juegos y la fecha y el tamaño de las copias, nunca un archivo. Un celular que puede controlar también puede iniciar una copia.

## Precios deseados para tu lista de deseados (3.3.3)

- **También en Android y iPhone:** la página “Lista de deseos y alarma de ofertas” de la biblioteca muestra precios, precios más bajos y el final de las ofertas, con búsqueda y filtros. Los teléfonos que pueden controlar la PC pueden poner precios deseados allí. En la PC eliges qué teléfonos ven la lista, y el teléfono no guarda nada.
- La lista, sus precios y tus deseos van entonces de esta PC a esos celulares, solo por la línea cifrada. Para cambiar un deseo, el celular debe poder controlar.

## Comprar las tarjetas que faltan (3.2.7)

- **También en Android y iPhone:** “Comprar las tarjetas que faltan” en las estadísticas y en la página de las tarjetas. La PC calcula y el celular abre la página de Steam en su navegador, donde debes haber iniciado sesión.
- En Steam, revisa los precios y presiona allí el botón. Steam crea órdenes de compra y necesita saldo suficiente en tu cartera de Steam. Las tarjetas compradas no se pueden vender ni intercambiar durante una semana. Las órdenes de compra aún abiertas no se cuentan aquí.
- **Todas, no solo las diez primeras:** la PC lee ahora poco a poco los precios de todas las colecciones que coinciden, esté o no abierto el celular. Pregunta lo bastante despacio para Steam, así que una lista larga tarda unas horas. Después de un reinicio sigue donde se quedó. (3.9.8)
- **Un precio antiguo sigue visible, con su fecha:** antes desaparecía a las seis horas y volvía a ser “precio desconocido”. El carrito sigue sin llenarse nunca con precios antiguos: la PC le pregunta antes a Steam otra vez. (3.9.8)
- **Ves por dónde va:** la PC y el celular muestran, por ejemplo, “120 de 507” y dicen por qué todavía falta un precio. (3.9.8)
- **Primero, terminar lo empezado:** la lista muestra ahora solo lo que le falta a la próxima insignia de cada colección, así que 22 tarjetas por colección se reducen a unas pocas. El cálculo hasta el nivel de insignia elegido está a un toque. (4.0.1)
- **Ordena como quieras:** menos tarjetas que faltan, más baratas, más jugadas o por nombre, ahora también en el celular. (4.0.1)
- **Lo que aporta:** la página dice cuántas insignias, y más o menos cuánto dinero, pide el próximo nivel de Steam, y cuántos XP dan juntas todas las colecciones abiertas. Las colecciones completas y las tarjetas que todavía caen gratis se cuentan aparte. (4.0.1)

## Invisible para los amigos (3.2.9)

- **También en Android y iPhone:** las páginas de tiempo de juego y logros muestran si estás oculto, y “Mostrarme ahora” o “Ocultarme de nuevo” lo cambia para esta sesión. Todos los ajustes están también en el celular.
- Mientras los juegos corren, Steam te muestra desconectado ante tus amigos. Después vuelve tu estado anterior. Tu perfil no cambia: las horas y los juegos recientes siguen visibles allí, según tus ajustes de privacidad.

## Precios pagados (3.3.0)

- **También en Android y iPhone:** la página “Precios pagados” de la biblioteca muestra sumas, compras y plazos, con búsqueda y filtros. Solo la ven los teléfonos de administrador mientras no elijas otra cosa en la PC, y el teléfono no guarda nada.
- Lo que compraste y lo que costó va entonces de esta PC a esos celulares, solo por la línea cifrada. No se leen ni envían datos de pago.

## Vender todo el inventario a tu ritmo (3.2.5)

- **Android y iPhone:** mientras la PC vende, la página de inicio muestra lo mismo con pausa, detener y ritmo. El teléfono nunca inicia una venta ni la confirma.
- **Para que Steam Guard no se quede atrás:** si quieres, un descanso más largo tras cierto número de artículos, una espera mientras haya demasiadas ofertas sin confirmar, y el orden que elijas (como en la lista, primero lo más caro o lo más barato, juego por juego). Confirmar sigue siendo cosa tuya, en la aplicación de Steam.

## Ocultar juegos sueltos en todas las listas (3.2.2)

- **Android y iPhone:** toca un juego y luego “Ocultar juego”. La página *Listas* muestra cuántos están ocultos y recupera uno o todos.
- **Sigue en marcha:** un juego oculto sigue acumulando horas y contando en los totales. Esa es la diferencia con la lista de exclusión, que detiene un juego pero lo sigue mostrando.

## App para Android: probarla sin PC (2.9.0)

- **Demo:** *Probar la demo* en la página de inicio vacía (o al final de los ajustes de la app) abre una PC inventada con juegos inventados. Todas las páginas se pueden abrir y usar, no se envía nada. La app para iPhone ya lo tenía.
- **Qué hace la app, en un solo lugar:** Al final de los ajustes de la app encuentras ahora para qué sirve, qué dicen las normas de Steam, la política de privacidad y el código fuente.
- **Lista para Google Play:** Cada versión incluye ahora también el archivo para la tienda (`Google-Play.aab`). La app que contiene no se actualiza por su cuenta, porque allí lo hace Google Play. La app de GitHub se sigue actualizando sola.
- **En la demo solo ves la demo:** mientras está abierta, las notificaciones, el mensaje permanente, el mosaico y los widgets tratan solo de la PC inventada. Tu PC de verdad sigue funcionando, pero el teléfono no informa de él. Al salir de la demo vuelve por sí solo, y el tiempo en la demo no cuenta como una caída. Si dejas la demo abierta y guardas el teléfono, tu PC vuelve a avisar al cabo de una hora aproximadamente. (2.9.9)
- **Android: “Progreso en directo” se apaga al momento:** el progreso en la barra de estado seguía hasta cuatro minutos después de desactivarlo, porque el teléfono aún esperaba una respuesta de la PC. Ahora desaparece enseguida y no vuelve, tampoco al desactivar y activar las notificaciones. El pequeño mensaje silencioso pertenece a “Avisar al instante”; Android lo exige mientras la línea está abierta. (2.9.9)

## Gestionar celulares: cada uno con su llave y sus permisos (2.5.7)

- **Cada celular por separado:** *Ajustes → Control desde el celular* muestra todos los celulares vinculados con nombre, dispositivo, cuándo se vieron por última vez y por qué vía. Cada uno se puede renombrar y desconectar solo; los demás siguen vinculados.
- **Permisos:** Solo ver, Controlar o Admin para cada celular. Solo un celular admin puede gestionar los demás. La PC comprueba los permisos en cada petición; la app solo oculta lo que no está permitido.
- **Desconectado es fuera, también de viaje:** Cada celular tiene ahora su propia llave de la PC y del buzón de Cloudflare. Hasta ahora, un código nuevo no cerraba el buzón a los celulares antiguos. La PC pide configurar una vez más un buzón anterior; los celulares no notan nada.
- **Sin volver a vincular:** Los celulares ya vinculados siguen funcionando y obtienen su llave solos con la nueva app. Un celular desconectado lo dice con amabilidad y ofrece vincularlo de nuevo.
- **También sin ventana:** `steam-idle phones` hace lo mismo en la línea de comandos, y un celular admin en la app.

## Los ajustes del programa en el celular (2.9.8)

- **Casi todos los interruptores, números y opciones del programa de la PC están ahora en el celular:** en *Ajustes → Ajustes del programa*, con las mismas páginas que en la ventana. Lo que cambias se aplica al momento en la PC, en casa y fuera.
- **Buscar en vez de desplazarse:** una búsqueda recorre todas las páginas. Cada ajuste dice qué hace y qué se recomienda, y un toque recupera la recomendación.
- **Tú decides quién puede:** los celulares de solo lectura solo miran. *Los celulares con “Controlar” pueden cambiar los ajustes del programa* se puede desactivar. Las páginas sobre acceso, inicios de sesión y otros servicios siempre necesitan un celular administrador.
- **Todavía solo en la PC:** tablas, inicios de sesión, botones, el diseño y algunas cosas que podrían dejarte fuera. Las contraseñas y claves nunca viajan, el celular solo ve si hay una guardada. El resto llegará poco a poco.

## Nombre de este dispositivo (2.7.3)

- **Se acabó el “iPhone” sin nombre:** la PC muestra ahora por sí sola el modelo exacto, por ejemplo “iPhone 17 Pro”. Los celulares ya vinculados lo comunican la próxima vez que contacten con la PC, sin volver a vincular.
- **El nombre de los Ajustes del iPhone:** Apple se lo oculta a las apps. La app Atajos puede leerlo y pasarlo: *Ajustes → Nombre de este dispositivo* en la app móvil muestra los cuatro pasos. Con una automatización se mantiene al día solo.
- **O un nombre propio:** en el mismo lugar puedes escribir uno o mostrar siempre el modelo. Un nombre puesto en la PC tiene prioridad.

### Los teléfonos Android muestran su modelo (2.8.7)

- **“Galaxy S24 Ultra” en lugar de “SM-S928B”:** en la lista de teléfonos, un teléfono Android aparece ahora por sí solo con el nombre de modelo con el que se vende. La aplicación incluye más de 12,000 teléfonos y tablets de la lista pública de Google; no se consulta nada en línea.
- **Tú decides:** *Ajustes de la app → Nombre de este dispositivo* ofrece el modelo (recomendado), el nombre de los ajustes de Android o uno propio. Un nombre puesto en la PC tiene prioridad.
- **Con el fabricante, si quieres:** un nuevo interruptor convierte “Pixel 8” en “Google Pixel 8” e “iPhone 17 Pro” en “Apple iPhone 17 Pro”. Está en Android y en el iPhone, y al principio está desactivado.
- **Sin volver a vincular:** los teléfonos ya vinculados lo comunican la próxima vez que lleguen a la PC. A partir de ahora también comunican un nombre nuevo o una versión nueva de Android.
- **iPhone: el interruptor del fabricante, a la vista:** “Mostrar el fabricante antes del modelo” está ahora directamente en *Ajustes de la app*, no solo detrás de “Nombre de este dispositivo”. Si tu teléfono usa un nombre propio, el interruptor avisa de que ahora mismo no cambia nada. Android también lo indica. (2.9.3)

## Mensajería entre la PC y los celulares, cifrada de extremo a extremo (2.5.8)

- **Escribíos:** La nueva página *Mensajería* envía mensajes de la PC al celular y de vuelta. Con varios celulares hay chats individuales y grupos, también de celular a celular. En casa por wifi, fuera por tu propio buzón de Cloudflare.
- **Cifrada de extremo a extremo:** El dispositivo que envía sella cada mensaje y solo los destinatarios pueden abrirlo. Ni Cloudflare ni, entre dos celulares, la PC de en medio pueden leerlo. Las claves viejas se tiran con regularidad, y un celular desvinculado no recibe mensajes nuevos.
- **Alto secreto:** Cubre los mensajes hasta que alguien los toque, haz que se destruyan tras leerlos, compara un número de seguridad de 60 cifras o destrúyelo todo con un botón.
- **Tú decides:** Qué revela un aviso, si los demás ven que has leído algo, cuánto tiempo se quedan los mensajes y cada cuánto cambian las claves. “Qué está protegido” dice en la app qué es seguro y qué no.

**Qué está protegido**

- Cada mensaje se sella en el dispositivo de quien lo envía y solo se abre en el del destinatario (HPKE con X25519 y AES-256, firmado con Ed25519). Ni Cloudflare ni, entre dos celulares, la PC de en medio pueden leerlo.
- La PC ve quién escribe a quién, cuándo y más o menos cuánto. Cloudflare solo ve que pasa algo.
- Las claves de las cartas se cambian con regularidad y se tiran. Lo que alguien grabe hoy ya no se podrá abrir en unas semanas, ni siquiera con un dispositivo robado.
- No está protegido: un dispositivo desbloqueado o infectado, las capturas de pantalla, quien mire por encima de tu hombro. Hasta comparar el número de seguridad, la primera clave se acepta por confianza. Futuras computadoras cuánticas podrían abrir cartas grabadas.
- Con los mismos ajustes en todos, los dispositivos que participan se comunican sus ajustes, sellados como cualquier mensaje. Ninguno participa sin un sí en el propio dispositivo. Quien participa también puede cambiar ajustes de los demás, por ejemplo cuándo se borran los mensajes antiguos.
- Ningún experto externo revisó esta mensajería. Para códigos nucleares de verdad, sigue usando el teléfono rojo.

**Mensajería: los mismos ajustes en todos los dispositivos (2.9.5)**

- **Un interruptor y todos los dispositivos de acuerdo:** activa “Mismos ajustes en todos los dispositivos” en los ajustes de la mensajería. Si cambias algo en un dispositivo, por ejemplo cuánto tiempo se guardan los mensajes, también cambia en la PC y en cada celular que participe, tanto en chats de dos como en grupos.
- **Se pregunta una vez y nunca más:** cada uno de los demás dispositivos muestra la pregunta una vez, y allí no cambia nada antes de tu sí. Después funciona solo, también fuera de casa. Un dispositivo que estaba apagado se pone al día en cuanto vuelve a tener conexión.
- **También los grupos:** puedes cambiar el nombre de un grupo y quién está en él desde cada dispositivo que participe, no solo desde el que lo creó.
- **Tú decides qué se comparte:** en “Lo que este dispositivo comparte con los demás” cada dispositivo puede reservarse ajustes sueltos o dejar de participar cuando quieras. Los ajustes viajan sellados como cada mensaje. Todos los dispositivos necesitan esta versión.

**Los mismos ajustes en todos los dispositivos, no solo en la mensajería (2.9.7)**

- **Un cambio y vale en todas partes:** “Mismos ajustes en todos los dispositivos” tiene ahora su propia página en los ajustes de la PC y de los celulares. Además de la mensajería incluye de qué recibes notificaciones, el registro, el ping, el historial de cambios, las actualizaciones, el camino a la PC y más. La PC participa con los ajustes que tiene en común con los celulares.
- **Lo que se queda en cada dispositivo:** el diseño, los colores, el tamaño del texto, los inicios de sesión, las claves y las carpetas nunca se comparten. En “Compartido de los demás ajustes” cada dispositivo también puede dejar fuera temas enteros.
- **¿Ya estaba activado?** Entonces cada dispositivo pregunta una vez más si también pueden participar los demás ajustes. Hasta tu sí solo se comparte la mensajería. Todos los dispositivos necesitan esta versión.

## App de iPhone con Liquid Glass (1.4.2)

- Desde la 1.4.2 la app de iPhone es nativa (SwiftUI). En **iOS 26** se ve en el *Liquid Glass* de Apple; en iOS 17–18, en vidrio esmerilado. Instala `…-iOS-unsigned.ipa` con Sideloadly como siempre: tus PC emparejadas se conservan.
- **Ajustes → Diseño** elige el estilo (automático, Liquid Glass, vidrio esmerilado, tarjetas sólidas), vidrio transparente o normal, color de acento, fondo (aurora, degradado, portada, liso), oscuro/claro y vibración. **Avanzado** despliega radio, espacio, fusión, barra de pestañas y de estado (iOS 26), portadas, anillo o barra, actualización, tamaño del registro y *preguntar antes de detener*. Los valores recomendados están marcados.
- El ícono sigue a la pantalla de inicio: claro, oscuro, teñido y, en iOS 26, vidrio transparente o teñido. Los iPhone con menos de iOS 17 pueden usar la versión Flutter clásica (`…-iOS-Flutter-classic.ipa` en el ZIP All-Files de la v2.4.9, la última).

## App de iPhone con todos los detalles y un nuevo diseño (2.0.5)

- **Cada tarjeta se abre:** Tiempo de juego, logros, Free Packages, biblioteca, horas totales, alarma y eventos de Steam tienen ahora su propia página. Cada juego también, con precio, duración, ProtonDB y sus logros. Los secretos siguen tapados hasta que los tocas. La app de Android tiene las mismas páginas.
- **Nuevo aspecto para iOS 27:** Las carátulas se llenan de color desde abajo hasta alcanzar el objetivo, las cifras grandes muestran de un vistazo qué pasa, y tarjetas y botones son de Liquid Glass. Los iPhone más antiguos, desde iOS 17, tienen cristal esmerilado.
- **También fuera de la app:** Actividad en vivo en la pantalla bloqueada y en la Dynamic Island, widgets, botones en el centro de control, Siri y Atajos, y vibración. Todo se puede desactivar o ajustar en los ajustes.
- **Con sinceridad:** Instalados con Sideloadly, los widgets probablemente solo muestren un aviso en lugar de cifras, porque al archivo sin firmar le falta el permiso de Apple para una carpeta compartida. Los extras solo han funcionado hasta ahora en el simulador de Apple, no en un iPhone real.

## App para iPhone: nombre, demo y AltStore (2.0.6)

- **Nuevo nombre en el iPhone:** la app se llama ahora *Idle Remote*. No es un producto oficial de Valve. El programa de PC y la app de Android conservan su nombre, y tus PC emparejadas siguen ahí.
- **Probar sin PC:** la demo, en la pantalla de inicio o en *Acerca de*, abre todas las páginas con una PC y juegos inventados. Un aviso lo indica, nada va a Steam, y un segundo cuenta como un minuto.
- **TestFlight y AltStore PAL están preparados, pero aún no abiertos.** Hacen falta una cuenta de Apple de pago y la revisión de cada versión por Apple. Hasta entonces, instala con Sideloadly como antes. AltStore PAL solo existe en la UE, Japón y Brasil.

## Notificaciones – directamente desde la app del celular (2.3.7)

- **Android: al momento y sin otra app:** La app del celular mantiene su propia línea con la PC, en casa directamente y fuera a través de tu propio buzón. Android muestra para ello un pequeño aviso silencioso que puedes ocultar. Tú eliges qué se avisa.
- **iPhone: preparado, aún no terminado:** El push de verdad necesita una cuenta de desarrollador de Apple de pago y una clave en tu propio buzón de Cloudflare. Hasta entonces iOS decide cuándo puede mirar la app, así que un aviso puede llegar tarde.
- **Botón de prueba:** En la PC y en la app del celular. La app ntfy queda como otra vía, pero ya no hace falta.
- **Si usas el buzón:** Configúralo una vez más en la PC y los avisos llegarán al momento también fuera de casa. Los celulares siguen vinculados.

**La app del celular avisa de versiones nuevas (4.0.2)**

- **Tu celular te avisa cuando sale una versión nueva:** el aviso nombra la versión y dice en una línea qué hay de nuevo, en el idioma de la app. Al tocarlo se abre la lista de novedades.
- **Sin otra avalancha:** la primera versión se avisa al momento y todo lo que llega en las seis horas siguientes viene junto en un solo aviso. También puede ser una vez al día, cada una por separado o nada.
- **Android y iPhone:** las dos apps saben hacerlo. Sin el push de Apple, iOS decide cuándo puede revisar un iPhone, así que ahí el aviso puede llegar horas más tarde. La app lo dice junto al interruptor.
- **Tu PC encuentra la versión:** la aplicación de escritorio la comunica en cuanto los archivos están listos, aunque se acabe de actualizar. Para eso su búsqueda de actualizaciones tiene que estar activada.

**Notificaciones: un mensaje en lugar de 29 y ajustes más ordenados (2.9.6)**

- **Un mensaje en lugar de 29:** los nuevos paquetes gratis y los juegos terminados se reúnen y llegan juntos, por ejemplo “29 nuevos paquetes gratis 💸”, con los primeros nombres debajo. Los paquetes que el programa añade solo en cuanto aparecen ahora también se cuentan.
- **Primero qué, luego cuándo:** la página de notificaciones de la app del celular pregunta ahora en este orden de qué quieres enterarte y cuándo: en cuanto haya calma, a intervalos fijos, una vez al día o al momento. El “cuándo” vale para todos los celulares de esta PC y se cambia en el celular y en la PC.
- **Para amigos del spam:** un mensaje por cada paquete sigue existiendo, como “Al momento, cada uno por separado (muchos mensajes)”. Solo que ya no es lo predeterminado.
- **ntfy pasa a segundo plano:** la app adicional está plegada y mejor explicada. En Android nadie la necesita, la app del celular avisa por sí misma. Solo ayuda en el iPhone si los mensajes deben llegar al momento.

## Push al celular (1.8.8)

Llega aunque la app del celular esté cerrada o estés fuera de casa. La app gratuita ntfy muestra los mensajes. Pasan por su servidor, que puede leerlos y ve la dirección de Internet de esta PC.

1. Instala la app gratuita ntfy en el celular (App Store o Google Play).
2. Toca + e introduce el nombre del canal de abajo.
3. Envía una prueba.

- **Cómo funciona:** Apple no permite push en las apps instaladas con Sideloadly, así que la app gratuita *ntfy* (iPhone y Android) recibe los mensajes. Actívalo, introduce una vez el canal privado en ntfy y envía una prueba.
- **Alarma cuando la PC deja de responder:** si la PC se cuelga o se queda sin corriente o sin Internet, el teléfono suena a los 30 minutos (ajustable). La alarma espera en el servidor y la PC la va aplazando mientras siga viva.
- **También desde el teléfono:** las apps móviles tienen una sección nueva que activa el push, muestra y copia el canal y envía una prueba.
- **Tú decides:** desactivado por defecto, porque los mensajes pasan por el servidor de ntfy. Se puede ajustar qué se avisa, las horas de silencio, la agrupación, la importancia, un límite diario, un servidor propio y más, también en el modo servidor sin ventana.
- ntfy.sh limita los mensajes por dirección de Internet y día. Detrás de una VPN los compartes con desconocidos. Con una cuenta gratuita de ntfy y su token tienes tu propio cupo.

## Informe de buenos días (1.9.6)

Un mensaje breve cada mañana: horas sumadas desde el último informe, nuevos juegos gratis, logros y errores. Lo que pasa por un servidor push ajeno solo contiene números, salvo que permitas allí los nombres de los juegos.

- **Cada mañana en tu celular:** cuántas horas se sumaron desde el último informe y en qué juegos, nuevos juegos gratis, logros, errores y lo que está en marcha ahora mismo. El informe llega a la aplicación del celular y también por ntfy si los mensajes push están activados.
- **Nada se cuenta dos veces:** el programa recuerda una imagen de tu biblioteca y la compara a la mañana siguiente. Las paradas, pausas y actualizaciones intermedias no cambian nada.
- **Poco sale de tu casa:** lo que pasa por el servidor ntfy solo contiene números. Los nombres de los juegos solo van allí si tú lo activas.
- **Tú decides:** hora y días, contenido, cuántos nombres, con cuánto retraso puede llegar si la PC estaba apagada, ningún mensaje si no ha pasado nada. Un botón muestra el informe en cualquier momento.

## Inicio de sesión en Steam con el celular (2.0.3)

Cuando Free Packages necesita un nuevo inicio de sesión, un toque en la app del celular lo empieza. La PC muestra un código QR, lo escaneas con la app oficial de Steam y confirmas allí. Ninguna contraseña pasa por este programa. Requiere el control remoto cifrado.

- **Empezar en el celular, escanear en la PC:** cuando el inicio de sesión en Steam caducó, la app del celular muestra qué PC lo pide. Un toque y esa PC muestra un código QR, lo escaneas y confirmas en la app oficial de Steam, y Free Packages sigue donde se quedó.
- **Tu contraseña se queda en Steam:** Nunca pasa por este programa. El enlace solo viaja por la conexión cifrada hasta el celular, nunca por ntfy ni al registro. Confirma solo si acabas de tocar tú mismo.
- **Se renueva sola:** La PC guarda la sesión confirmada cifrada con AES-256 y la renueva sin navegador. Se puede desactivar. También se ajustan el aviso al celular, el tiempo de espera y el nombre que muestra Steam.
- **Con sinceridad:** Pedir el enlace a Steam se probó de verdad. Todo lo posterior a la confirmación solo se probó con un Steam simulado.

## Steam Deck (1.9.2)

Un plugin para [Decky Loader](https://decky.xyz/) muestra el estado del idle en el modo Juego. La Deck solo mira y da órdenes; el idle sigue ocurriendo en la PC.

1. **Conseguir Decky:** instala Decky Loader en el modo Escritorio, si aún no lo tienes.
2. **Descargar el plugin:** todavía en el modo Escritorio, descarga `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` de la versión. No lo descomprimas.
3. **Instalar:** de vuelta en el modo Juego, botón **…** → Decky (ícono de enchufe) → engranaje. Activa el modo desarrollador en los ajustes generales y elige *Developer → Install Plugin from ZIP File → Browse*.
4. **Emparejar:** activa el control desde el celular en la PC. En el plugin elige *Buscar en la red local* o escribe la dirección, compara la huella con la de la PC y escribe el código de 8 caracteres.

- **Muestra:** tiempo de juego, logros y paquetes gratis con progreso y tiempo restante, los juegos en marcha y por qué algo está en pausa. Un punto en el ícono lo resume: verde = en marcha, amarillo = en espera, gris = apagado, rojo = PC inaccesible.
- **Avisos:** objetivo alcanzado, todo terminado, paquetes añadidos, detenido; más en *Ajustes* y otras opciones en *Avanzado*.
- **Seguridad:** el mismo cifrado, comprobación del certificado y códigos de un solo uso que la app móvil. El emparejamiento se guarda en la Deck en un archivo que solo puede leer el usuario de la Deck; el archivo en sí no está cifrado. *Nuevo código* o una nueva contraseña en la PC deja fuera a una Deck perdida.
- **Actualizaciones:** Decky no actualiza solo los plugins instalados desde un ZIP. Instala el nuevo ZIP igual; el emparejamiento se conserva.
- **Con sinceridad:** hasta ahora probado sin una Steam Deck real. El manejo con el control, el teclado en pantalla y la suspensión son los puntos donde es más probable una sorpresa.

## Fuera de casa

### Control remoto fuera de casa (sin VPN) (2.1.6)

Llega a esta PC desde cualquier lugar. El celular y la PC se encuentran en un buzón de tu propia cuenta gratuita de Cloudflare. Cloudflare solo lleva cartas selladas: están cifradas, y solo esta PC y tus celulares vinculados tienen la clave.

1. Crea una cuenta gratuita en Cloudflare (o usa la que tienes).
2. Abre la página del token. Todo está ya rellenado: “Continue to summary”, después “Create Token”, y cópialo.
3. Pégalo aquí y configura. El programa usa el token una sola vez y no lo guarda.
4. Después vincula tu celular con el código QR. Basta una vez, para casa y para fuera.

- **Tu PC al alcance desde cualquier lugar:** el celular y la PC se encuentran en un pequeño buzón de tu propia cuenta gratuita de Cloudflare. Se configura una vez con pocos clics en los ajustes, grupo del control remoto. Las apps aprenden el camino solas la próxima vez que las abras en casa, sin nuevo código QR. En casa siguen hablando directamente con la PC.
- **Nadie lee nada:** cada mensaje se sella con AES-256 antes de salir de la PC o del celular. Cloudflare solo transporta sobres cerrados. No se abre ningún puerto en tu router y tú decides si fuera de casa el celular puede controlar, iniciar sesión en Steam y ver el registro, o solo mirar.
- **Probado con un iPhone real:** el camino por Cloudflare funciona con datos móviles, incluso con la PC y el celular cada uno en su propia VPN (Proton VPN). La VPN puede quedar activa en ambos dispositivos.
- **Una tarjeta en vez de dos:** el Wi-Fi en casa y Cloudflare fuera ahora están juntos, con explicaciones más sencillas. Cuando el buzón está configurado, los pasos de configuración desaparecen.
- **La dirección se queda:** el programa recuerda la dirección del código QR. Otra solo se usa cuando la confirmas. Los celulares ya vinculados no se ven afectados.
- **¿Por dónde funciona ahora?** La tarjeta muestra si el celular está conectado por Wi-Fi, Tailscale o Cloudflare, o cuándo lo estuvo por última vez. En las tres ventanas de la PC.
- Normalmente se deja así. Otra dirección solo hace falta para Tailscale o una segunda red, y el programa pregunta antes de cambiar. Cloudflare no está en la lista porque el celular encuentra ese camino solo. (2.2.3)

### Vincular un celular desde cualquier lugar (2.7.2)

- **Sin red doméstica:** *Ajustes → Control remoto → En casa y fuera* muestra un código QR. Escanéalo con la app, con datos móviles, en otra Wi-Fi o con una VPN activa. Hasta ahora el celular tenía que estar una vez en la misma Wi-Fi.
- **Una invitación, no una llave maestra:** el código QR deja entrar a un celular, durante 10 minutos, y no sirve para nada más. Ambos números se pueden ajustar. El código de vinculación común no está en él. El celular recibe enseguida su propia clave, así que puedes darle permisos y desconectarlo como a cualquier otro.
- **La VPN se llama por su nombre:** si la PC no responde y hay una VPN activa, la app lo dice y explica qué ayuda, en lugar de solo “no accesible”.
- **Qué necesita:** el buzón en tu propia cuenta de Cloudflare. Si el tuyo es demasiado antiguo y hay que configurarlo otra vez, la PC te lo dice.

### Un celular puede vincular otro celular (2.8.8)

- **Nadie tiene que estar en la PC:** un celular administrador muestra un código QR en *Gestionar celulares → Vincular otro celular*. El otro celular lo escanea, o se lo envías como enlace. Funciona desde cualquier lugar, por tu propio buzón de Cloudflare.
- **Tú decides qué puede hacer el nuevo:** solo mirar o controlar, cuánto vale el código QR y a cuántos celulares deja entrar. Nunca convierte a nadie en administrador; eso se hace después en la lista. Si el celular que invita pierde sus derechos de administrador, su código QR deja de valer al instante.
- **Qué hace falta:** esta versión en la PC y en el celular administrador, además del buzón. El celular nuevo necesita la versión 2.7.2 o posterior.

### Lista de celulares: ¿de cuándo es la actualización de seguridad de Android? (2.9.4)

- **La edad real de un celular Android:** un Pixel siempre dice solo “Android 17”, incluso tras grandes actualizaciones. La lista de celulares vinculados en la PC muestra ahora también la fecha de la actualización de seguridad. La app del celular la envía solo a tu PC, y de nuevo tras cada actualización.
- **Los rezagados saltan a la vista:** si la actualización tiene más de 90 días, aparece un ⚠. Puedes cambiar el número de días (“Marcar actualizaciones de seguridad con más de estos días”) u ocultar la fecha (“Mostrar la fecha de la actualización de seguridad en celulares Android”), en la parte avanzada de los ajustes del control por celular. La app del celular también necesita esta versión.

### El otro camino: Tailscale (VPN)

Instala [Tailscale](https://tailscale.com/) en la PC y el celular y usa la dirección marcada *Tailscale* (100.x.x.x). No abras puertos en el router.

**Proton VPN y similares no sirven aquí:** llevan el teléfono a internet, no a tus propios dispositivos, y Android solo permite una VPN a la vez. Tailscale (gratis para uso privado) conecta tus dispositivos directamente y cifrado.

Desarrolladores: la API está descrita en [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Una pequeña fiesta cuando tu tiempo total de juego llega a una meta, en la PC y en el celular (3.0.7)

- **20,000 horas solo se cumplen una vez:** cuando tu tiempo total de juego llega a una meta, la PC y la aplicación móvil te avisan. Cada meta se celebra exactamente una vez, también tras un reinicio. Si la superaste hasta 7 días antes de esta actualización, la fiesta se recupera.
- **No molesta:** un pequeño aviso con el botón “Ver imagen”, nada más. Espera mientras juegas tú mismo, y por la noche hasta la mañana.
- **Una imagen para compartir:** tus horas, los días seguidos, la fecha y el número de juegos, en formato ancho, cuadrado o vertical. En la PC la guardas o la copias, en el celular la compartes. Hasta entonces se queda en tu dispositivo. Todas las metas alcanzadas están en *Metas alcanzadas*.
