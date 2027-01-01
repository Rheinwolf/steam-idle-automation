# Tiempo de juego ⏱

## El tiempo de juego se arma con bloques, en su propia página (3.1.7)

Un plan se compone de bloques que van uno tras otro. Cada bloque dice qué juegos, cuánto tiempo y en qué orden.

- **¿Qué juegos?** Todos los juegos / Juegos de pago / Juegos gratuitos
- **¿Cuánto tiempo?** Fijo: hasta que cada juego tenga … horas / Al azar: cada juego sus horas, de … a … / Cada juego … horas, tenga lo que tenga / Hasta que el precio por hora sea bajo / Precio por hora, fijo para juegos sin precio / Lo que se tarda en acabar el juego / Solo unos minutos, para que ninguno quede “nunca jugado” / Hasta que lo detenga
- **¿Y después?** El siguiente bloque solo cuando todos acaben / El siguiente bloque usa ya las ranuras libres

- **Bloques en lugar de una larga lista de ajustes:** qué se ejecuta, cuánto tiempo y en qué orden se elige ahora en la propia página Tiempo de juego. Un plan se compone de bloques que van uno tras otro, por ejemplo: primero los juegos de pago hasta entre 36 y 384 horas, luego todos los gratuitos hasta 10 horas. Puedes guardar varios planes y cambiar entre ellos.
- **Horas al azar que parecen reales:** cada juego recibe su propio objetivo entre dos números que tú eliges, de 1 minuto a 1 millón de horas. Lo sortea una pequeña red neuronal que aprendió de tiempos de juego reales: la mayoría de los juegos se queda cerca del extremo inferior y unos pocos se vuelven favoritos. También conoce el tiempo de juego habitual de 4,623 juegos. Todo está dentro del programa, no se pregunta nada en Internet.
- **Orden nuevo:** más progreso primero, en porcentaje del objetivo.
- **Tus ajustes se mudan solos:** el primer arranque los convierte en un plan que hace lo mismo que antes. El archivo antiguo queda al lado como `config.before-plans.json`. Cada cuenta de Steam tiene sus propios dados.
- **Android y iPhone:** los mismos bloques se abren desde la página Tiempo de juego de la aplicación.

## Ocultar juegos sueltos en todas las listas (3.2.2)

- **Fuera de la vista:** haz clic derecho en un juego y elige “Ocultar juego”. Desaparece de las listas y, durante unos segundos, un clic lo recupera. Una línea bajo la lista dice cuántos juegos están ocultos y abre una página para ocultar o mostrar muchos a la vez.
- **Sigue en marcha:** un juego oculto sigue acumulando horas y contando en los totales. Esa es la diferencia con la lista de exclusión, que detiene un juego pero lo sigue mostrando.
- **Tú eliges:** ocultar solo en algunos lugares (tiempo de juego y logros; estadísticas, informes y herramientas; partidas guardadas, capturas y Workshop; celular, voz e IA), mostrar un juego oculto mientras se ejecuta, dejar los juegos ocultos totalmente en paz o sacarlos de los totales. Cada cuenta de Steam tiene sus propios juegos ocultos.
- **Android y iPhone:** toca un juego y luego “Ocultar juego”. La página *Listas* muestra cuántos están ocultos y recupera uno o todos.

## Cómo funciona

Para cada juego, el programa inicia un pequeño proceso invisible. Este le dice a Steam “soy el juego 12345” mediante la propia biblioteca de Steam – Steam muestra el juego como *en ejecución* y cuenta tiempo de juego. El juego real nunca se inicia, no se descarga nada, ni siquiera tiene que estar instalado.

Como una chaqueta en una silla de cafetería: el lugar cuenta como ocupado aunque nadie esté comiendo.

## ¿Qué juegos se ejecutan?

La cola contiene toda tu biblioteca – juegos comprados, licencias gratuitas, apps/herramientas instaladas y AppIDs añadidos a mano – **menos**:

- los juegos que ya alcanzaron el **tiempo objetivo**,
- los juegos de la **lista de exclusión** (antitrampas/multijugador por defecto),
- los juegos que aún podrían **reembolsarse** (protección de reembolso, ver abajo),
- los juegos omitidos con clic derecho.

- **Pestañas sobre la lista de tiempo de juego:** *Todos*, *Pendientes*, *Hechos* y *Omitidos*, cada una con su número de juegos, igual que en Logros y Free Packages.
- **Siempre en directo:** un juego que alcanza su objetivo pasa solo de *Pendientes* a *Hechos*. El orden elegido se mantiene, y el tiempo de juego y los logros recuerdan cada uno su propia pestaña.

## Objetivo y límites

| Ajuste | Significado |
|---|---|
| Tiempo objetivo (`skip_above_hours`) | cada juego se ejecuta hasta tener estas horas (más ~6 minutos de margen) y se detiene. `0` = sin objetivo |
| Horas por juego (`hours_per_game`) | límite de una sesión, `0` = sin límite |
| Juegos a la vez (`max_parallel`) | 1–32, por defecto 30 |
| Orden (`playtime_order`) | menos horas restantes primero (defecto), más, nombre A–Z / Z–A, aleatorio |
| Modo de objetivo (`target_mode`) | `hours` = un objetivo fijo, `price` = por juego hasta que su **precio por hora** alcance una meta (desde 0.8.3) |

**Precio por hora (0.8.3):** un juego de 0.49 € se ejecuta hasta que 0.49 € ÷ horas se redondee a 0.00 € → 98 h. Un límite superior (`price_max_hours`) evita que los juegos caros necesiten miles de horas. Fuentes de precio: precio normal de Steam, precio actual, precio más bajo histórico (IsThereAnyDeal, clave gratuita propia) o tus propios precios (clic derecho › *Fijar mi precio*, o importación CSV).

**Combinado (1.0.8):** `target_mode` = `combo` ejecuta los juegos con precio hasta el objetivo de precio por hora y todo lo que no tiene precio (juegos gratuitos, aplicaciones, herramientas) hasta el tiempo de juego objetivo fijo. Con tiempo objetivo 0 solo se ejecutan los juegos con precio.

**Idle durante lo que se tarda en terminar el juego (1.6.4, `target_mode` = `beat`):** Cada juego corre hasta alcanzar el tiempo que se tarda en terminarlo: historia, historia con extras o 100 %. Se ajusta con un porcentaje, horas extra y un límite inferior y superior. De IGDB, la base de datos de juegos de Twitch, con tu propia clave gratuita, o de ti: clic derecho en un juego o importación CSV. Tus propios tiempos siempre ganan. HowLongToBeat no deja que los programas lean sus tiempos, así que el menú del clic derecho solo abre su búsqueda en el navegador.

**Cambio en vivo (1.0.8):** los cuatro tipos de objetivo (tiempo fijo, sin fin con ambos valores en 0, precio por hora, combinado) se pueden cambiar mientras Playtime se ejecuta; el programa pregunta antes y solo reinicia los juegos en curso cuyo tiempo restante cambia.

## Ranuras compartidas (tiempo de juego + logros) (1.6.6)

El tiempo de juego ocupa todas las ranuras. Si esperan juegos con logros nuevos, se pausan los juegos necesarios, se desbloquean los logros y la ranura se devuelve. Ambos modos deben estar en marcha.

- **Desactivado por defecto, todo ajustable:** número de ranuras, qué juego deja lugar (por defecto el más lejos de su objetivo), a partir de cuántos juegos en espera, protección para juegos casi terminados, cuándo se devuelve la ranura y un límite propio para desbloqueos lentos. Varios juegos de logros a la vez toman prestadas otras tantas ranuras. Los juegos en pausa continúan primero (`slot_share*` en `config.json`).
- Si el juego en espera ya está en marcha, usa su propia ranura.
- Las 32 ranuras están ocupadas: un juego que inicies tú no contará tiempo. Baja el número o activa la pausa mientras juegas.

### El juego correcto deja lugar a los logros (2.2.7)

- **Un juego casi terminado ya no espera:** mientras el tiempo de juego presta ranuras a los logros, ahora siempre se pausa el juego más alejado de su objetivo. Tras un reinicio, por ejemplo por una actualización, un juego al que le quedaban unos minutos podía esperar mientras otro con muchas horas por delante seguía en marcha. Ahora los dos intercambian su lugar, y el juego en pausa continúa el primero en cuanto queda una ranura libre. Los juegos iniciados a mano conservan su ranura.
- **El valor predeterminado para todos:** *El más alejado de su objetivo* es el valor predeterminado para el juego que deja lugar, también en instalaciones nuevas. Si elegiste otro juego u otro orden en los ajustes, se queda así y no se intercambia nada.

## Listas de juegos y solo juegos de pago (2.0.8)

Una lista admite hasta 32 juegos favoritos. Un botón los inicia y funcionan hasta que los detengas. Steam no cuenta más de 32 juegos a la vez.

- **Listas de juegos:** mete hasta 32 juegos favoritos en una lista con nombre, presiona un botón y funcionan hasta que los detengas. Tantas listas como quieras; con un clic derecho en un juego lo añades a una.
- **Solo juegos de pago:** el tiempo de juego usa entonces solo los juegos que tienen precio, en Steam o puesto por ti. Los juegos gratis, los títulos sin precio y los prestados por la familia quedan fuera.
- **Tú decides:** en vez de funcionar hasta que la detengas, una lista también puede llegar a un número de horas por juego. El orden, los juegos a la vez y la lista de exclusión se ajustan en cada lista. Puedes cambiar mientras hay juegos en marcha.
- **Qué se ejecuta:** *Toda la biblioteca* / *Solo juegos de pago* / *Listas de juegos* → *Editar listas …* → *Iniciar esto ahora*
- **Cuánto tiempo:**
  - hasta que lo detengas
  - hasta que cada juego tenga X h
  - X h por juego y parar
  - objetivo de los ajustes
- **Ejecutar también juegos de la lista de exclusión:** Cuidado: esa lista contiene juegos en línea con antitrampas, como Counter-Strike 2. Quedan fuera salvo que quieras lo contrario.

## Juegos gratuitos y de pago uno tras otro, y tú eliges la primera lista (3.0.3)

- **Dos tablas, una encima de otra:** en “Qué se ejecuta” ahora hay “Primero los gratuitos, luego los de pago” y “Primero los de pago, luego los gratuitos”. Cada tipo tiene su propia tabla y nunca se mezclan. La de abajo empieza solo cuando la de arriba terminó. El orden elegido, por ejemplo primero lo más cercano al objetivo, vale dentro de cada tabla.
- **Solo un tipo:** “Solo juegos gratuitos” es nuevo, junto a “Solo juegos de pago”.
- **Jugar unos minutos a cada juego:** ningún juego queda como “nunca jugado”. Cada uno funciona hasta tener 5 minutos y luego sigue el siguiente. Tú ajustas los minutos (de 1 a 600) en Ajustes → Tiempo de juego, y también vale solo para gratuitos o de pago, o un tipo tras otro.
- **La lista correcta desde el principio:** Ajustes → General → “Primera lista de una vista” decide qué pestaña está seleccionada al cambiar a tiempo de juego, logros o paquetes gratis. De fábrica es “Todos”; con “Pendientes” ya no tienes que cambiar. Cada vista puede ser distinta y la aplicación móvil lo sigue.
- **Tus propias reglas:** decide a dónde van los juegos sin precio y los prestados por la familia, y si la tabla de abajo puede usar los puestos que deje libres la de arriba. La línea entre las tablas se puede arrastrar.

## ¿A qué juego hoy? (2.8.0)

El dado elige algo de tu propia biblioteca, para que por una vez juegues en lugar de solo acumular horas. Tú decides qué puede salir.

- **El dado decide:** el nuevo botón de la página Tiempo de juego saca al azar de uno a seis juegos y muestra imagen, horas propias, duración y reseñas. Desde ahí juegas o instalas, abres la tienda, haces idle o lo añades a una playlist. “Nunca más” deja un juego fuera para siempre.
- **Solo cuenta el juego real:** se resta el tiempo que acumuló este programa. Un juego con 100 horas de idle que nunca viste sigue contando como “nunca jugado de verdad”.
- **Tú trucas el dado:** juegos nuevos, empezados u olvidados, en solitario o juntos, género, duración, reseñas, instalado o no. En “Avanzado” está qué sale más a menudo, cuánto tarda en repetirse una sugerencia y condiciones propias como en las reglas de colecciones.
- **Conviene saberlo:** las duraciones necesitan tu propia clave gratuita de IGDB. Los juegos sin datos solo participan si quieres. Solo se restan las sesiones registradas por este programa, no las de otras herramientas.

## Modo autodestrucción (2.6.6)

- **Toda la biblioteca de golpe, y de verdad:** *Tiempo de juego → Qué se ejecuta → Modo autodestrucción*, o el botón rojo en la primera página de la app del celular. Un aviso rojo fuego muestra cuántos juegos son en tu caso, e “Iniciar” queda bloqueado al menos 120 segundos, en la PC y en el celular. El tiempo lo mide la propia PC.
- **Un registro que sobrevive al fallo:** cada línea va directa al disco: cada juego que se inicia y, cada segundo, memoria, procesador y handles. Tras un fallo, la app muestra cuánto aguantó tu PC, cuántos juegos corrían y cuál fue el último.
- **La red de seguridad:** antes de empezar, la app copia ajustes, listas y bases de datos. “Detener todo” funciona siempre, también desde el celular. El modo nunca se inicia ni continúa solo tras un fallo, un reinicio o una actualización, y no desbloquea logros.
- Esto no es una simulación. Puede que se guarde tu tiempo de juego, pero la PC puede congelarse o caer con una pantalla azul. Guarda todo y cierra los demás programas ANTES de empezar. Se sabe que Steam cuenta 32 juegos a la vez. No está demostrado que cuente más. Los juegos excluidos, prestados o aún reembolsables quedan fuera.

### Modo autodestrucción: los juegos instalados de verdad, y ningún celular puede iniciarlo (3.0.2)

- **Ahora también de verdad:** en “Tipo de autodestrucción” eliges qué se inicia: “Toda la biblioteca en idle” (como antes), “Todos los juegos instalados, de verdad” o “Ambos: los instalados de verdad, el resto en idle”. Los juegos reales se abren con ventanas, gráficos y sonido. Al parar se cierran, a la fuerza si hace falta: el progreso no guardado se pierde.
- **Ningún celular puede iniciarlo, ni siquiera uno de administrador:** así viene de fábrica. En lugar del aviso rojo, el celular muestra una página verde: “¡Uf, qué suerte! No puedes iniciar este modo a distancia. Tu PC sigue viva.” Solo la PC puede permitirlo, con “Los celulares pueden iniciar este modo”. Parar siempre funciona.
- **Si lo permites, avisan los dos:** el aviso rojo del celular sigue igual. La PC también lo muestra, con el nombre del celular, el temporizador y un botón “Desactivar”.
- “De verdad” significa: Steam inicia el juego como si hubieras presionado Jugar. Quedan fuera los programas, las herramientas, los juegos pendientes de actualizar y todo lo que excluyen las protecciones. Los juegos con otro lanzador quizá tengas que cerrarlos tú.

## Inicias tú mismo un juego número 33 (1.9.9)

- **Inicias tú mismo un juego número 33:** Steam cuenta como máximo 32 juegos a la vez. Si el idle los ocupa todos e inicias uno más, ahora te avisan una notificación de Windows, la app del celular y el registro, porque tu propio juego podría no sumar tiempo.
- **Dejar lugar (opcional):** si quieres, el juego en idle más alejado de su objetivo deja lugar. Conserva sus horas y sigue en cuanto cierras tu juego. Qué juego se va, a partir de cuántos juegos, con qué rapidez y con qué frecuencia se te avisa: todo se puede ajustar.
- Steam cuenta como máximo 32 juegos a la vez, así que tu propio juego podría no sumar tiempo. Con juegos a pantalla completa Windows puede retener los avisos; los encontrarás en el centro de notificaciones.
- “Pausar mientras juego yo” está activado: entonces se pausan de todos modos todos los juegos en idle.

### Siguen siendo 32 juegos cuando inicias uno tú mismo (2.1.7)

- **Lugar sin hacer nada:** si inicias un juego con las 32 ranuras ocupadas, el juego en idle más alejado de su objetivo deja lugar por sí solo, normalmente en unos segundos. Tu juego y los juegos en idle vuelven a sumar 32, y la lista lo muestra. Cuando cierras tu juego, el juego en idle sigue con sus horas. Si “Pausar mientras juego yo” está activado, se pausan todos los juegos en idle como hasta ahora.
- **Tus ajustes también cambian:** hasta ahora el programa solo avisaba, salvo que lo hubieras cambiado. En el primer inicio, cada instalación pasa una sola vez a dejar lugar. Si prefieres solo el aviso, elige *Solo avisarme* en los ajustes; esa elección se mantiene.
- **Sin 33 tras una actualización:** al reiniciar por una actualización, el tiempo de juego daba a otro juego la ranura de un juego de logros que seguía en marcha, y durante un rato corrían 33. Los juegos que siguen durante una actualización conservan ahora su ranura.

## Juegos de la familia de Steam (1.6.9)

- **Ver de quién es un juego:** los juegos que te presta tu familia de Steam aparecen ahora en la biblioteca con su propietario. Una tabla muestra cuánto posee, comparte y toma prestado cada uno, y qué juegos tuyos no puede jugar la familia y por qué.
- **El idle de juegos prestados está desactivado de fábrica:** un juego prestado en marcha ocupa una copia de la familia. Al activarlo, el programa deja en paz los juegos que otros jugaron en los últimos 14 días, salvo que haya una copia libre. Días, copias, juegos a la vez y miembros excluidos son ajustables, y los logros tienen su propio interruptor (`family_*` en `config.json`).
- **Comportamiento cambiado:** hasta ahora los juegos prestados instalados se ejecutaban sin que se notara. Ahora esperan a que lo permitas. Iniciar un solo juego a mano siempre funciona.
- **Solo lectura:** el programa no invita ni expulsa a nadie y no aprueba nada. Necesita el inicio de sesión de Steam, y Steam no dice quién está jugando ahora. Por ahora probado solo con respuestas simuladas, no con una familia real.
- Los logros y el tiempo de juego cuentan para tu cuenta, no para el propietario. Evita los juegos multijugador con antitrampas: una expulsión por trampas también afecta al propietario.
- Cuentan las copias: si la familia tiene más de las que otros han usado últimamente, una está libre y el juego puede correr.

## Mientras se ejecuta

- La lista muestra cada juego con *horas actuales / objetivo*, tiempo restante y estado (en marcha, esperando, terminado).
- **Actualización automática** (cada 3 minutos por defecto): recarga la biblioteca, los juegos nuevos se añaden solos.
- **Espera:** cuando todo termina, el programa espera nuevos juegos en lugar de finalizar (`watch_for_new_games`).
- **Pausa mientras juegas** (0.7.2): si abres un juego real, el idle se pausa y luego continúa.
- **Jugar en otro dispositivo** (1.5.2): El idle se pausa cuando un juego se ejecuta en tu Steam Deck, laptop o segunda PC y continúa dos minutos después de cerrarlo. Los juegos que este programa mantiene en idle nunca cuentan, aunque Steam también los muestre como “jugando”.
- **Clic derecho** en un juego: iniciar solo este, omitir, abrir la tienda, copiar el AppID, fijar un precio propio.

## Alarma: vigilar el tiempo de juego (1.9.4)

- **Se da cuenta sola:** cada 10 minutos la aplicación pregunta a Steam por sus propias horas. Avisa si durante dos horas no se suma nada aunque haya juegos en marcha, si algunos juegos se quedan sin tiempo o si la diferencia con Steam supera las 3 horas. El aviso llega al registro, a la PC y al celular, y después el fin de la alarma.
- **Casi sin falsas alarmas:** Steam suele informar tarde. Por eso solo cuenta el tiempo real de ejecución, hacen falta varias comprobaciones seguidas, una pausa, una PC en suspensión o la falta de respuesta de Steam reinician la espera, y la aplicación aprende cuánto suele tardar Steam.
- **Tú decides:** todos los límites están en los ajustes, en “Alarma”. Hace falta la clave de la Steam Web API; los juegos prestados de la familia no se pueden comprobar.

### Alarma: cuánto falta, por qué y cómo arreglarlo (2.8.6)

- **Se acabó el “algo va mal”:** la alarma nombra cada juego afectado, con las horas en la aplicación, las horas en Steam, la diferencia entre ambas y el momento desde el que Steam ya no cuenta. Debajo aparece la causa probable, por ejemplo un corte de internet con sus horas, en la PC y en el celular.
- **Reparar con un toque:** “Reiniciar el juego” cierra el juego, lo vuelve a iniciar y recupera el tiempo que falta. Con “Reparar automáticamente”, la aplicación lo hace sola, como mucho dos veces por juego; después dice qué más puede ayudar. Ambas cosas se pueden desactivar, y la página muestra qué se reparó y si Steam vuelve a contar.
- **Alarma más temprana:** una actualización de la aplicación ya no hace empezar la espera desde cero. En un juego ya terminado bastan 30 minutos de menos para un aviso, en lugar de tres horas. Ambos límites están en los ajustes.

## Corte de internet: seguir y comparar después (2.5.1)

- **Mantiene la calma:** Cuando se cae internet, la aplicación lo nota en vez de quejarse. Los juegos y los logros siguen, solo Free Packages espera. Una vez por minuto (ajustable, 1–60) mira si internet ha vuelto.
- **Lista de comprobación después:** Cuando la PC vuelve a estar en línea, la aplicación compara con Steam si han llegado el tiempo de juego y los logros, y recupera lo que falta. Mide en lugar de prometer: Valve documenta que los logros se envían más tarde, pero no dice nada del tiempo de juego.
- **Panel en el celular:** La próxima vez que abras la aplicación móvil aparece un panel una sola vez: cuánto tiempo estuvo fuera la PC, qué siguió en marcha y qué llegó. Un mensaje avisa cuando la PC volvió y cómo terminó la comparación.
- **Falsa alarma eliminada:** Durante un corte, la aplicación tomaba su propia conexión de prueba por un juego iniciado por ti (“Spacewar”) y reiniciaba otro juego cada minuto.

### Marcar los cortes de internet, consultarlos después y ver todas las direcciones IP (2.8.5)

- **Marcado, y desaparece:** el aviso sobre un corte tiene un botón “Marcar como leído”. Después desaparece del resumen, en la PC y en cada celular. Antes se quedaba un día entero.
- **Historial de los cortes:** la PC anota cuándo faltó internet, cuánto tiempo y si después llegó todo a Steam. La PC y el celular lo muestran en “Internet y direcciones IP”, con la cantidad, el tiempo total y el más largo. Tú decides cuánto se guarda, si cuentan los cortes breves y si se anota algo (*Ajustes → Caché*).
- **Qué dispositivo tiene qué IP:** la misma página muestra las direcciones de la PC y de tus celulares: red doméstica, red móvil, VPN y la dirección que ve internet, con su país. Un toque la copia. La dirección en internet viene de Cloudflare; se puede desactivar.

## Protección

- **Protección de reembolso** (0.6.3): los juegos comprados hace menos de 14 días **y** jugados menos de 2 horas no se tocan, para que nunca pierdas tu derecho a reembolso.
- **Lista de exclusión:** los juegos con antitrampas nunca se inician.
- Steam permite 32 juegos a la vez por cuenta; el programa nunca lo supera.

## Suspensión de la PC (2.7.9)

La PC no se duerme sola mientras algo esté en marcha. Cuando todo termina, puede irse a dormir si quieres.

- **Se acabaron las siestas:** mientras funcionen el tiempo de juego, los logros, los paquetes gratuitos o las tarjetas, la PC no se duerme sola. La pantalla sí puede apagarse y, en cuanto acaba el trabajo, la PC puede dormir como siempre. Con batería está desactivado.
- **Una venta también cuenta (3.2.8):** mientras tu inventario se pone a la venta en el mercado, la PC tampoco se duerme ni se apaga.
- **Y después, si quieres, luces fuera:** cuando todo termina, la PC puede suspenderse, hibernar o apagarse. Desactivado de fábrica (*Ajustes → Suspensión de la PC*); tras una vez se desactiva solo, salvo que lo quieras siempre.
- **No se pierde nada:** primero nadie debe tocar mouse ni teclado durante 10 minutos, luego una ventana delante de todo cuenta 2 minutos: cancelar, más tarde o ahora. Ningún programa se cierra a la fuerza; si queda algo sin guardar, Windows pregunta y la PC sigue encendida.
- **Considerado:** espera mientras juegas, mientras otro programa mantiene activa la PC (película, descarga) y, si quieres, a ciertas horas. Lo que detienes tú no cuenta como terminado. “Detener todo” en el celular también lo cancela.
- **Conviene saberlo:** cerrar la tapa o suspender a mano funciona siempre. En Linux el apagado solo va con GNOME y KDE, porque otros escritorios no preguntan antes a los programas abiertos; macOS no tiene hibernación.

## Invisible para los amigos (3.2.9)

- Mientras los juegos corren, Steam te muestra desconectado ante tus amigos. Después vuelve tu estado anterior. Tu perfil no cambia: las horas y los juegos recientes siguen visibles allí, según tus ajustes de privacidad.
- **Oculto antes de que empiece el primer juego:** primero cambia tu estado y después arrancan los juegos. Tras el último juego vuelve tu estado anterior, aunque el programa se haya bloqueado o cerrado entretanto.
- **Desactivado hasta que lo actives:** *Ajustes → Invisible para los amigos*. Eliges invisible o desconectado, el estado de después, para qué modos y entre qué horas. Un estado que cambies tú se queda.
- “Como antes” solo funciona si Steam le dice tu estado al programa. Si no, no se oculta nada y el registro lo indica. Un estado fijo funciona siempre.
- **También en Android y iPhone:** las páginas de tiempo de juego y logros muestran si estás oculto, y “Mostrarme ahora” o “Ocultarme de nuevo” lo cambia para esta sesión. Todos los ajustes están también en el celular.
- Si no, el primer juego espera 12 segundos como máximo y empieza aunque Steam no colabore. (*Iniciar juegos solo cuando esté oculto*)

## Precios pagados (3.3.0)

- Lee tu propio historial de compras de Steam para que el precio por hora cuente con lo que pagaste de verdad. Necesita el inicio de sesión web (sessionid y steamLoginSecure). El programa solo lee: no compra ni devuelve nada, y la lista se queda en esta PC.
- **El precio por hora por fin cuenta con tu dinero:** elige “Lo que pagué de verdad (historial de compras)” como fuente de precios, y el objetivo y las estadísticas usan lo que pagaste en las rebajas en lugar del precio completo. Si el programa no reconoce un nombre, le dices una vez qué juego es.
- Steam solo muestra el total de un carrito. El programa lo reparte y marca esos precios como estimación (≈).
- **Los reembolsos a la vista:** Steam acepta la devolución de un juego en 14 días y con menos de 2 horas jugadas. La lista muestra el último día, y el programa te avisa antes de que pase o cuando un juego así bajó mucho de precio. Decides y haces clic tú en Steam.
- **También en Android y iPhone:** la página “Precios pagados” de la biblioteca muestra sumas, compras y plazos, con búsqueda y filtros. Solo la ven los teléfonos de administrador mientras no elijas otra cosa en la PC, y el teléfono no guarda nada.

## Lo que cuesta el idle en electricidad (3.0.9)

- **Una cantidad sencilla en vez de una sensación:** la página de estadísticas en la PC y la de tiempo de juego en el celular muestran lo que cuesta el idle hoy, en 7 días, este mes, este año y en total. Las horas ya registradas también cuentan. Muchos juegos a la vez siguen siendo una sola PC, así que su electricidad se cuenta una sola vez.
- **Una estimación, y así se indica:** el programa no puede medir el consumo. Empieza con valores típicos (60 W, 0.373 € por kWh) y lo dice hasta que pongas los tuyos. Si cambias un valor, se recalcula el pasado.
- **Si la PC está encendida de todos modos:** entonces solo cuentan los pocos vatios de más del idle, siempre o a las horas y días que elijas. También puedes poner un segundo precio para la tarifa nocturna, y hay 30 monedas.

## Un solo botón lo detiene todo (1.9.7)

- **Detener todo:** termina con un clic todo lo que está en marcha: juegos, logros, Free Packages, tarjetas, búsquedas y descargas. El programa sigue abierto y los inicios automáticos descansan hasta que inicies algo tú mismo.
- **Detener todo y salir:** lo termina todo limpiamente, guarda y luego cierra el programa de verdad, con todo lo que hay en segundo plano. A diferencia de la X, nunca se queda sin más junto al reloj.
- **Tú eliges:** qué se detiene, si pregunta antes, cuánto descansan los inicios automáticos y cuánto tiempo tienen los juegos para cerrarse. Los dos botones están también en el menú del ícono junto al reloj.

## 🏆 Cazador de puestos (1.9.5)

- **Tiempo de juego total con cuenta atrás en directo:** la página de estadísticas suma sin conexión las horas de toda tu biblioteca y cuenta al segundo lo que falta para la próxima meta: 10,000, 20,000, 50,000 … o una cada 2,000 horas, como prefieras. La cuenta atrás solo avanza mientras hay juegos en marcha.
- **Tu ritmo real:** el programa mide cuántas horas al día se reúnen de verdad en lugar de suponer 32 juegos día y noche. Si tu objetivo de tiempo de juego se alcanza antes de la próxima meta, te lo dice. También hay un título, desde “Recién llegado” hasta “Señor de los relojes”.
- **Tu puesto en Steam Ladder (2.1.2):** con tu propia clave de Steam Ladder ves también tu puesto en el mundo, la región y el país, y a quién adelantarás después y cuándo. Sin clave, todo lo demás funciona igual. La clave viene de tu cuenta en steamladder.com, se guarda cifrada y no va a ningún otro lugar. Por sí solo el programa pregunta cada 10 minutos (ajustable, 3.0.0), más a menudo solo con el botón, y junto a los números hay un enlace a steamladder.com.
- **Cazador de rangos: cada puesto siguiente, también muy por debajo del top 100 (2.9.2):** Progreso cada día: la aplicación recuerda tu puesto en Steam Ladder en cada consulta. Junto a país, región y mundo ves cuántos puestos has ganado desde el día anterior (o una semana, un mes, la primera consulta). Los próximos puestos: una tabla muestra los puestos justo por encima del tuyo, cuántas horas cuestan y cuándo llegarás más o menos. Los pasos, el número de filas y la comparación se pueden ajustar, hasta cada puesto uno por uno. Números en vez de nombres: Steam Ladder solo da a la aplicación los nombres de los 100 mejores. Las horas de los puestos inferiores se estiman al principio y siguen tu avance real después de un día aproximadamente. Para que tu puesto se mueva de verdad, la aplicación pide a Steam Ladder que vuelva a leer tu perfil antes de consultar, como máximo cada 4 horas; se puede desactivar.
- **Una pequeña fiesta cuando tu tiempo total de juego llega a una meta, en la PC y en el celular (3.0.7):** 20,000 horas solo se cumplen una vez: cuando tu tiempo total de juego llega a una meta, la PC y la aplicación móvil te avisan. Cada meta se celebra exactamente una vez, también tras un reinicio. Si la superaste hasta 7 días antes de esta actualización, la fiesta se recupera. No molesta: un pequeño aviso con el botón “Ver imagen”, nada más. Espera mientras juegas tú mismo, y por la noche hasta la mañana. Una imagen para compartir: tus horas, los días seguidos, la fecha y el número de juegos, en formato ancho, cuadrado o vertical. En la PC la guardas o la copias, en el celular la compartes. Hasta entonces se queda en tu dispositivo. Todas las metas alcanzadas están en Metas alcanzadas. Tus metas: 20,000 horas son solo el principio. En Ajustes → Cazador de puestos → Fiesta al llegar a una meta escribes todas las que quieras, también con nombre, o celebras las etapas de la cuenta atrás. El confeti, las horas de silencio, los colores y el contenido de la imagen también se pueden ajustar.
- **Volver a consultar Steam Ladder con un toque, en el celular y en la PC (3.0.0):** Un botón justo junto a los números: “Volver a preguntar a Steam Ladder” está en el celular en Horas totales y en la ventana de la PC debajo de tus puestos. El celular pasa el encargo a la PC, la clave se queda allí. País, región y mundo a la vez: cada 10 minutos la PC carga los tres. En los próximos puestos cambias entre ellos sin una nueva consulta. Horas nuevas a horas fijas: a las 0, 4, 8, 12, 16 y 20 h la aplicación pide a Steam Ladder que vuelva a leer tu perfil. Si se niega, lo intenta cada minuto. La primera vez espera a la siguiente de esas horas. Ambos intervalos se pueden ajustar. El límite a la vista: abajo ves cuántas de las 1,000 consultas por hora ha usado esta aplicación y desde cuándo Steam Ladder puede leer horas nuevas. La aplicación cuenta sus propias consultas, porque Steam Ladder no lo dice. Tras “demasiadas consultas” hace una pausa de una hora.
- **Calculadora para alcanzar a otros en la clasificación de horas de un juego (3.0.8):** Cuándo adelantas a quién: escribe las horas de otros jugadores, varias a la vez si quieres. La aplicación muestra cuánto tardas y qué día te pones delante: si el otro se detiene, si sigue igual y si juega las 24 horas. Tus propias horas ya están puestas. Un enlace en vez de escribir: pega el enlace a un perfil público de Steam y la PC obtiene las horas y el ritmo de las últimas dos semanas directamente de Steam. Con horas escritas a mano, la aplicación calcula el ritmo en cuanto las escribas otra vez un día después. También dice “nunca”: un juego cuenta como máximo 24 horas al día, así que no se puede alcanzar a quien lo tiene en marcha sin parar. La aplicación avisa además si tu tiempo de juego objetivo detendría el juego antes. Dónde está: clic derecho en un juego de la lista de tiempo de juego → “Alcanzar en la clasificación …”, o el botón “Calculadora de alcance” en la página de estadísticas. El celular muestra el resultado en la página del juego. La aplicación no lee las clasificaciones de cada juego en steamladder.com; un enlace las abre.
- **Cazador de puestos: puestos y horas en una sola lista, tarjetas de números arriba (3.0.1):** Una lista en vez de dos: los próximos puestos y las metas en horas están en una lista ordenada por horas. Cada fila muestra el puesto y las horas uno al lado de las otras. En una meta como 20,000 h también ves a qué puesto te lleva (≈ = estimado). Más fácil de leer hasta el final: una de cada dos filas está sombreada y la fila bajo el mouse destaca. Ajustes → Cazador de puestos → Sombrear alternamente la lista de puestos y metas ofrece filas, columnas, ambas o nada. Primero el resumen: las tarjetas con títulos, tiempo total, valor de la cuenta y logros están ahora encima del cazador de puestos. Se puede desactivar (Mostrar las tarjetas de números encima del cazador de puestos). Mejor estimación: un avance rápido o lento ya no distorsiona los puestos cercanos al top 100, y cada fila usa el ritmo que aparece encima de la lista.

### Comparar solo juegos de pago, horas en directo en el iPhone (2.4.9)

- **Dos totales uno debajo del otro:** El cazador de rankings muestra una tabla con toda la biblioteca y con solo los juegos de pago: horas, juegos, lo que está en marcha, ritmo y la próxima meta. Ambos avanzan cada segundo.
- **Un interruptor para todo:** El número grande, la cuenta atrás y la tabla de metas cambian entre *Todo* y *Solo juegos de pago*. Tú decides si los juegos que ya no se venden cuentan como de pago.
- **(2.7.3) Nueva vista del tiempo de juego total: “Cuenta para Steam”.** Deja fuera los juegos que Steam aún está conociendo, en la PC y en las apps móviles, con su propia cuenta atrás y sus metas. En el celular se cambia tocando una línea.
- **(2.7.6) Tiempo de juego total con hasta 20 decimales:** a partir del cuarto se divide en horas, minutos, segundos, milisegundos, etc. hasta el attosegundo. Cuenta en directo, en la PC y en las apps móviles.
- **Una broma honesta:** Steam solo cuenta minutos y el programa sigue contando desde ahí. Su reloj termina en los nanosegundos. Los tres niveles inferiores son puro espectáculo, y el ajuste lo dice.
- **(2.8.4) Cuenta atrás sin recuadros:** el tiempo hasta la próxima etapa se escribe ahora como el tiempo de juego total, en una línea sencilla: 3 días · 21 h · 47 min · 49 s. Toda la zona es más compacta.
- **(2.8.4) Dos objetivos a la vez:** junto a la próxima etapa, una segunda cuenta atrás corre hacia un objetivo lejano, 100 000 horas si no lo cambias (*Ajustes → Cazador de puestos → Segundo objetivo al lado, en horas*, 0 = desactivado). En una ventana estrecha van una debajo de la otra.
- **(2.8.4) El total en días:** bajo el tiempo de juego total se lee “= 730.4 días en total”. Es el mismo tiempo convertido, no hay nada que sumar. Si quieres, se divide en días, horas, minutos y segundos, o se desactiva (*Convertir debajo el tiempo de juego total en días*).
- **App de iPhone:** Las horas totales tienen dos decimales y avanzan en directo, con el mismo interruptor para juegos de pago.

## Tiempo estimado (ETA)

El programa aprende lo rápido que trabaja de verdad y cuándo suele estar encendida tu PC. La hora de fin es una fecha real. Pasa el mouse sobre la tarjeta ETA para ver el cálculo.

**Tiempo restante total (todos los modos)** (1.0.7): la franja arriba en el resumen combina Free Packages, Logros y Tiempo de juego. Funcionan a la vez, así que el total es el momento en que termina el modo más lento –el *cuello de botella*–, no la suma. Los juegos reclamados se desbloquean primero y luego se idlean; Logros y Tiempo de juego comparten los 32 puestos de Steam. Si no hay nada en marcha, muestra una vista previa de los pasos de Free Packages marcados.
