# Herramientas extra

Además del idle, el programa trae una pequeña caja de herramientas, sobre todo en **⚙ Ajustes** o en la pestaña **🎁 Free Packages**.

## 🃏 Tarjetas (0.7.1)
Deja en idle los juegos que aún sueltan tarjetas y revisa tu página de insignias cada 20 minutos (`cards_check_minutes`). 4 juegos a la vez por defecto (`cards_parallel`). Necesita el inicio de sesión de Free Packages.

1.6.1: **Consigue tarjetas en tu orden:** siete órdenes (menos tarjetas restantes, menos jugado, aleatorio …) y un calentamiento opcional que primero ejecuta muchos juegos a la vez hasta que puedan soltar tarjetas.

### Todas las tarjetas pendientes de una sola vez, con un aviso cuando llega una (3.0.4)

- **Uno tras otro:** el botón “Tarjetas” junto a la lista de tiempo de juego recorre todos los juegos que aún tienen tarjetas. Los juegos con menos de 3 horas calientan primero juntos, luego cada uno corre solo hasta su última tarjeta, se cierra y empieza el siguiente. Con varios juegos a la vez Steam apenas da tarjetas.
- **Ves cuándo llega una tarjeta:** cada juego muestra cuántas tarjetas faltan y cuándo llega más o menos la siguiente. Una lista guarda lo que llegó, con nombre y hora, y tu celular recibe un aviso: con cada tarjeta, con cada juego terminado, solo al final o nunca. La app del celular tiene una página para ello que también inicia y detiene.
- **El tiempo de juego y los logros esperan mientras tanto** y luego siguen solos, así que en ese tiempo no suman horas. Si no lo quieres, desactiva “Pausar Tiempo de juego y Logros mientras tanto”; entonces las tarjetas llegan más despacio.
- **Tus propios números se quedan:** si ya habías cambiado el número de juegos o el calentamiento, está elegido “Mis propios valores”. Los demás reciben “De una pasada (recomendado)” en lugar de cuatro juegos a la vez.

### Vigilancia de tarjetas (3.3.1)

- Un juego nuevo suele traer tarjetas, y nadie las recoge hasta que alguien presiona iniciar. La vigilancia lee tu página de insignias cada pocas horas y empieza a conseguirlas sola. Necesita el inicio de sesión web (sessionid y steamLoginSecure). Si la detienes a mano, esos juegos quedan en paz hasta que haya más tarjetas.
- **Desactivada hasta que la quieras:** elige cada cuánto mira, si consigue las tarjetas o solo avisa, si cuentan todas o solo las nuevas, cuántas debe haber y si el tiempo de juego en marcha va primero.
- Las tarjetas suelen necesitar más de dos horas de juego, y con eso se pierde la devolución. Con la protección de reembolso activa, la vigilancia espera; al empezar a mano entran siempre todos los juegos.
- **También en Android y iPhone:** la página de tarjetas dice cuándo miró la PC, cuándo volverá a mirar y a qué espera. Todos los ajustes están ahí también.

## 🛒 Inventario y mercado (1.6.1)
- **Inventario y mercado** (junto a las tarjetas): todos tus objetos de Steam con la oferta más barata, lo que recibes tras las comisiones de Steam, su valor en gemas y si rinde más vender o convertir en gemas. Las insignias muestran qué tarjetas faltan y cuánto cuestan. Tus propias ofertas se comparan con la más barata.
- **Tarjetas que faltan en el bot de intercambio:** la lista de insignias muestra qué tarjetas que faltan tiene el bot de SteamCardExchange. Al abrir un conjunto, cada tarjeta que falta muestra sus existencias y su precio en créditos. Solo se muestra y se enlaza, el programa nunca envía una oferta de intercambio. una sola consulta sirve para todos los juegos y vale 6 horas. Solo se hace cuando la pides, sin inicio de sesión ni datos de la cuenta. El filtro, los límites y la consulta automática se pueden ajustar (`market_trade_*`). (1.9.1)
- **Solo se vende tras tu sí:** está desactivado hasta que lo permitas. Después ves la lista exacta con precios y la confirmas, y Steam pregunta otra vez en su propia app del celular. Se queda una copia de cada objeto y todas las tarjetas reflectantes, los objetos caros solo se ofrecen de uno en uno, hay un límite diario y una venta cuya respuesta se perdió nunca se repite.
- **Ajustable:** regla de precio, precio mínimo, pausas, límites y más (`market_*`, `cards_order`, `cards_warmup_*` en `config.json`). Probado con datos de ejemplo, todavía no con una venta real en Steam.

### Más para tarjetas y mercado (1.8.9)
- **Orden de compra más alta:** el inventario muestra lo que alguien pagaría ahora mismo por un objeto. *Vender a órdenes de compra* vende al momento a ese precio, pero solo a partir de una parte de la oferta más barata que tú fijas (70 % de serie).
- **Precios nuevos para tus ofertas:** el programa calcula precios nuevos según tu regla y muestra el antiguo y el nuevo lado a lado. Solo cambia lo que confirmas. Tú fijas cuánto puede bajar un precio y desde qué antigüedad y qué diferencia se toca.
- **Sobres de tarjetas:** una pestaña nueva muestra para qué juegos puedes crear sobres, cuántas gemas cuestan y si compensa. Se crean y se abren allí mismo, tras una vista previa y tu sí. Como nada de eso se puede deshacer, está desactivado hasta que lo permitas.
- **Probado solo con datos de ejemplo:** nada de esto se ha probado aún en una cuenta real de Steam. Empieza con un objeto barato.
- **“Sin sesión” aunque la tengas:** Steam da una sesión propia para sus páginas de la comunidad. El programa la obtiene ahora por sí mismo con su ventana de inicio de sesión; antes enviaba la de la tienda, que Steam rechaza allí. Conseguir tarjetas y el recuento de objetos de las rebajas en el ayudante de eventos tenían la misma causa. Si el programa aún no tiene guardada una ventana de inicio de sesión, inicia sesión una vez más.

### El inventario tiene su propia página (1.9.3)
- **Todo en una lista:** la nueva página *Inventario* de la ventana principal reúne todos tus inventarios de Steam: tarjetas, fondos, emoticonos, sobres de tarjetas y los objetos de tus juegos. Con el valor tras las comisiones de Steam, como lista o sumado por juego, y con filtros por juego, tipo, estado y precio.
- **Vaciarlo todo:** *Vender todo lo mostrado* ofrece lo que deje tu filtro. Antes ves cada objeto, el número de piezas y lo que recibes tras las comisiones; sin tu sí no se vende nada. Según la cuenta, Steam pide después confirmar cada oferta en su aplicación móvil. El programa te avisa, pero no puede hacerlo por ti.
- **Tus favoritos se quedan:** *Proteger / desproteger* evita que un objeto se venda, se convierta en gemas o se abra. *No vender nunca objetos de este juego* excluye un juego entero. Lo que supere el precio que fijes (2 por defecto) solo se ofrece de uno en uno.
- **Reglas propias:** precio mínimo, copias que se quedan, tipos, límites diarios, pausas, columnas y doble clic se ajustan en la misma página. La ventana del mercado conserva sus propias reglas, más prudentes. La lista se puede guardar como archivo CSV.
- **Probado solo con datos de ejemplo:** nada de esto se ha probado aún en una cuenta real de Steam. Empieza con un objeto barato.

### El historial de precios de todo el mercado (2.4.4)
- **“Historial de precios de todo el mercado” (desactivado por defecto):** carga lo que costó cada uno de los cerca de 460,000 artículos desde que existe: los tuyos primero, despacio y sin tu sesión. Tarda entre seis y siete semanas de funcionamiento y ocupa medio gigabyte; el programa calcula ambas cosas antes de empezar. Sigue tras cada reinicio, se puede pausar y espera mientras se carga tu inventario o la lista del mercado. Alcance, orden, periodo, ritmo y tamaño se pueden ajustar.
- **“Con qué frecuencia actualizar”:** tus artículos (cada día) y todo el mercado (cada 7 días, antes 30) tienen ahora su propio intervalo, de cada día a cada año o solo a mano. Antes de cargar todo el mercado cada día, el programa avisa con cifras: unos 14 GB de descarga al mes.
- **Cargado una vez, continuado gratis:** después, cada actualización de la lista del mercado añade el precio nuevo. La vista del mercado tiene una columna de 30 días y un gráfico se abre sin volver a preguntar a Steam.

### Cambiar tarjetas repetidas con amigos (2.6.5)
- **“Cambio de tarjetas” en el inventario:** el programa compara tus tarjetas repetidas con los inventarios públicos de tus amigos y muestra cambios una por una, siempre del mismo juego y tipo. Puedes añadir a otras personas con su enlace de intercambio.
- **Solo mira:** el programa nunca envía, acepta ni confirma una oferta. Muestra la lista exacta y abre la página de intercambio de Steam en el navegador; tú preparas la oferta, la envías y la confirmas. Hay un mensaje para el chat listo para copiar.
- **“Cambiar tarjetas” en los ajustes:** qué puede recibir cada uno, cuántas copias se quedan, tarjetas brillantes, insignias terminadas, límite de precio, juegos omitidos y la pausa entre dos inventarios. En una ventana estrecha el inventario muestra ahora una lista en lugar de pestañas cortadas.

### Una lista de seguimiento con alarma de precio para el mercado de Steam (2.6.1)
- **“Lista de seguimiento” en el inventario:** añade artículos con clic derecho, desde tu inventario o todo el mercado, o con el enlace de una página del mercado. Para cada uno eliges un precio deseado mínimo y máximo, un cambio en porcentaje, el periodo y un intervalo propio.
- **Solo avisa:** la alarma nunca compra ni vende nada y pregunta a Steam sin tu sesión. Avisa una vez, vuelve a estar lista cuando el precio retrocedió y llega a la PC y al celular. En las horas de silencio espera a que terminen.
- **“Alarma de precio” en los ajustes:** cada cuánto comprueba, qué precio cuenta, cuántas comprobaciones seguidas hacen falta, recordatorios, horas de silencio y la pausa entre dos preguntas. Si es demasiado para Steam, va más despacio por sí sola.

### El inventario lo recuerda todo (2.3.8)
- **El contenido y los precios se quedan:** la página Inventario se abre al instante con lo último que sabía, incluso sin internet o sin sesión. Los precios viejos se ven en gris en vez de desaparecer. Nunca se vende según un precio viejo; antes se vuelve a preguntar a Steam.
- **“Historial de precios”:** el clic derecho en un artículo muestra su gráfico con las unidades vendidas; además hay una columna con la tendencia de 30 días y exportación a CSV. “Valor en el tiempo” muestra cuánto valía tu inventario día a día.
- **“Todo el mercado” (desactivado por defecto):** guarda unos 460,000 artículos con precio y ofertas en la caché y permite buscarlos. Pregunta despacio y sin tu sesión, recuerda por dónde iba y se puede pausar. Todos los límites se pueden ajustar.

### Un cuaderno de bitácora para el inventario (2.4.0)
- **Cada objeto tiene un historial (desactivado por defecto):** una vez activado, cada lectura del inventario anota con fecha y hora qué es nuevo, qué ya no está, qué hay de más o de menos y qué es más caro o más barato. Si Steam no entrega el inventario de un juego, no cuenta como desaparecido. Lo anterior no se puede recuperar.
- **“Historial”:** una vista nueva enumera todos los cambios; “Qué había un día” muestra qué tenías cualquier día y cuánto valía entonces. Clic derecho en un objeto y “Cantidad y precio en el tiempo” muestra su gráfico, la lista y la exportación a CSV.
- **Tú eliges cuánto tiempo:** 3, 7, 14 o 30 días, 3 o 6 meses, 1 año, todo o un número de días propio; para todos los objetos o para uno solo. Con un tiempo más corto se pregunta antes de borrar entradas antiguas. El inventario se puede leer solo cada 24 horas para que no falte ningún día.
- **Los gráficos** de precios y valor ofrecen ahora también 3, 7 y 14 días y 6 meses.

### Vender todo el inventario a tu ritmo (3.2.5)

- **Tú marcas el ritmo:** antes de una venta, la vista previa pregunta cada cuánto se pone un artículo a la venta: cada 5, 10, 15, 30 o 60 segundos, o cualquier número entre 2 segundos y 1 hora (10 por defecto). Enseguida ves cuánto tarda todo y cuándo termina.
- **Para que Steam Guard no se quede atrás:** si quieres, un descanso más largo tras cierto número de artículos, una espera mientras haya demasiadas ofertas sin confirmar, y el orden que elijas (como en la lista, primero lo más caro o lo más barato, juego por juego). Confirmar sigue siendo cosa tuya, en la aplicación de Steam.
- **Pausa en cualquier momento:** una barra muestra lo que ya está a la venta, cuándo sigue el próximo artículo y cuánto falta. Puedes pausar, continuar, detener o cambiar el ritmo a mitad. Lo que ya está a la venta se queda así.
- **Android y iPhone:** mientras la PC vende, la página de inicio muestra lo mismo con pausa, detener y ritmo. El teléfono nunca inicia una venta ni la confirma.

## 🧩 Comprar las tarjetas que faltan (3.2.7)
Calcula cuántas tarjetas de cada tipo te faltan hasta el nivel de insignia elegido y abre la página de Steam con las cantidades correctas. El botón de allí lo presionas tú; el programa nunca compra nada.

- **La cantidad justa de cada tarjeta:** una insignia de nivel 5 pide cinco de cada una. Con 5 de 10 tarjetas necesitas cinco de cada una que falta y cuatro de cada una que ya tienes. Se descuentan las repetidas y los niveles que tu insignia ya tiene.
- **Un set o muchos a la vez:** elige sets a mano o acepta la sugerencia, por ejemplo solo sets empezados, solo juegos con cierto número de horas, solo unos cuantos sets o solo hasta un presupuesto. Puedes omitir los sets con una tarjeta muy cara.
- En Steam, revisa los precios y presiona allí el botón. Steam crea órdenes de compra y necesita saldo suficiente en tu cartera de Steam. Las tarjetas compradas no se pueden vender ni intercambiar durante una semana. Las órdenes de compra aún abiertas no se cuentan aquí.
- **Dónde está:** el botón “Comprar las tarjetas que faltan” en el inventario, entre las herramientas gratuitas y en la ventana *Inventario, insignias y mercado*. “Al carrito en Steam” abre la página de Steam ya rellenada; si no cabe todo en una página, van una tras otra.
- **También en Android y iPhone:** “Comprar las tarjetas que faltan” en las estadísticas y en la página de las tarjetas. La PC calcula y el celular abre la página de Steam en su navegador, donde debes haber iniciado sesión.
- **Todas, no solo las diez primeras:** la PC lee ahora poco a poco los precios de todas las colecciones que coinciden, esté o no abierto el celular. Pregunta lo bastante despacio para Steam, así que una lista larga tarda unas horas. Después de un reinicio sigue donde se quedó. (3.9.8)
- **Un precio antiguo sigue visible, con su fecha:** antes desaparecía a las seis horas y volvía a ser “precio desconocido”. El carrito sigue sin llenarse nunca con precios antiguos: la PC le pregunta antes a Steam otra vez. (3.9.8)
- **Ves por dónde va:** la PC y el celular muestran, por ejemplo, “120 de 507” y dicen por qué todavía falta un precio. (3.9.8)
- **Primero, terminar lo empezado:** la lista muestra ahora solo lo que le falta a la próxima insignia de cada colección, así que 22 tarjetas por colección se reducen a unas pocas. El cálculo hasta el nivel de insignia elegido está a un toque. (4.0.1)
- **Ordena como quieras:** menos tarjetas que faltan, más baratas, más jugadas o por nombre, ahora también en el celular. (4.0.1)
- **Lo que aporta:** la página dice cuántas insignias, y más o menos cuánto dinero, pide el próximo nivel de Steam, y cuántos XP dan juntas todas las colecciones abiertas. Las colecciones completas y las tarjetas que todavía caen gratis se cuentan aparte. (4.0.1)

## 🏅 Tu nivel de Steam y el camino más barato para subir (3.3.5)

- **Dónde estás:** la ventana “Nivel de Steam” de la pestaña Free Packages muestra tu nivel, tus XP y cuántos faltan. También dice de dónde vienen tus XP y qué aporta un nivel más alto: más lugar en la lista de amigos, un expositor nuevo cada diez niveles y sobres de tarjetas más a menudo.
- **El camino más barato:** elige el siguiente nivel, la próxima decena o un nivel propio. El programa escoge las insignias cuyas cartas que faltan cuestan menos, empieza por las que puedes crear gratis con las cartas que ya tienes y suma el precio.
- **Tus reglas:** un límite de precio por nivel de insignia y otro para todo junto, hasta qué nivel puede llegar una insignia, con o sin cartas reflectantes. Los juegos que aún te dan cartas quedan fuera, salvo que quieras incluirlos.
- **Nada se compra solo:** se abre la página de Steam con las cartas que faltan y tú presionas el botón allí. Antes de la siguiente compra se vuelve a leer ese set, para no comprar nada dos veces.
- **También en Android y iPhone:** la página “Nivel de Steam” de la biblioteca muestra nivel, objetivo y lista. Los teléfonos que pueden controlar la PC pueden hacer que pregunte de nuevo a Steam y busque sets más baratos. En la PC eliges qué teléfonos la ven.
- Hace falta tu clave de Steam Web API y un perfil público, y para el camino con cartas tu inicio de sesión en la web de Steam. Si quieres, el programa mira con regularidad y te avisa de cada nivel nuevo; viene desactivado.
- **Se acabó la lista vacía sin una palabra (3.7.5):** si el camino al siguiente nivel no ofrece nada, la aplicación de escritorio y la aplicación móvil dicen ahora por qué y qué ayuda, por ejemplo porque tus insignias están terminadas o porque hay juegos que aún sueltan tarjetas gratis. Si Steam vuelve a rehacer la página, también lo dicen.

## 🩺 La comprobación de Steam nota cuando Steam cambia algo (3.3.7)

- **Qué hace:** Steam a veces rehace sus páginas sin decir nada, y entonces una lista de este programa se queda vacía. La ventana “Revisión de Steam” de la pestaña Free Packages le hace a Steam las 26 preguntas que el programa también hace normalmente y muestra en cada una si la respuesta es la esperada y quién la necesita.
- **Te dice qué pasa de verdad:** ¿Steam cambió algo, tu sesión caducó, no se acepta tu clave Web API, tu perfil es privado o Steam está caído un momento? Cada línea tiene una explicación sencilla y lo que puedes hacer.
- **Un informe para copiar:** un botón copia el resultado como texto, para que un arreglo empiece en el lugar correcto. No contiene ninguna clave, ningún nombre de cuenta ni nada de tus respuestas.
- **Por sí solo, si quieres:** el programa mira con regularidad y avisa cuando Steam responde de otra manera, y otra vez cuando vuelve a funcionar. Solo avisa si una segunda comprobación encuentra lo mismo; un pequeño hipo se queda en silencio. Viene desactivado.
- **También en Android y iPhone:** la página “Revisión de Steam” de la biblioteca muestra cada línea, con lo que necesita atención primero. Los teléfonos que pueden controlar la PC pueden iniciar una comprobación. En la PC eliges qué teléfonos la ven.
- Solo lee: no se compra, vende ni cambia nada. Las preguntas que necesitan tu clave o tu sesión se omiten si no las hay, y puedes desmarcar cualquiera.

## 💖 Lista de deseados y alarma de ofertas (0.7.5)
*Lista de deseados …* en la pestaña Free Packages: tu lista con precios de hoy, descuentos y fin de la oferta. La **alarma de ofertas** revisa cada N horas (`wishlist_check_hours`) y escribe una línea en el registro cuando un juego llega a tu descuento mínimo (`wishlist_min_discount`, 50 % por defecto) o a tu precio máximo (`wishlist_max_price`). Cada precio se avisa una vez.

### Precios deseados para tu lista de deseados (3.3.3)

- **Di cuánto puede costar:** cada juego de tu lista de deseados puede tener su propio precio, un descuento mínimo o “solo a su precio más bajo”. Cuando se cumple, te enteras. Los demás juegos siguen tus reglas generales, y puedes silenciar juegos sueltos.
- **¿Es barato de verdad?** La lista muestra el precio más bajo junto al de hoy. Con tu propia clave gratuita de IsThereAnyDeal es el precio más bajo que hubo en Steam; sin ella, el programa usa los precios que vio él mismo.
- **Avisado una vez y a tiempo:** un mensaje en la PC, en el teléfono y, si quieres, en Discord y similares, una sola vez por oferta. Si lo deseas, también te lo recuerda unas horas antes de que acabe. Hasta ahora solo había una línea en el registro. El programa nunca compra nada.
- **También en Android y iPhone:** la página “Lista de deseos y alarma de ofertas” de la biblioteca muestra precios, precios más bajos y el final de las ofertas, con búsqueda y filtros. Los teléfonos que pueden controlar la PC pueden poner precios deseados allí. En la PC eliges qué teléfonos ven la lista, y el teléfono no guarda nada.

## 📅 Calendario de lanzamientos (2.8.1)
Muestra cuándo salen los juegos de tu lista de deseados de Steam y te avisa antes. De algunos juegos Steam indica el día exacto y de otros solo el mes, el trimestre o el año; esos aparecen debajo del mes, porque el calendario nunca inventa un día. No hace falta iniciar sesión, pero la lista debe ser pública o debe haber una clave de Web API.

- **Tu lista de deseos como calendario:** *Paquetes gratis → Calendario de lanzamientos* muestra cada juego con su imagen el día en que sale, mes a mes o como lista con cuenta atrás. Un clic abre la página de la tienda.
- **Avisa a tiempo:** recibes un aviso el día antes, cuando un juego salió, cuando se anuncia una fecha y cuando se cambia. En la PC, en el celular y, si quieres, en Discord y similares. Puedes silenciar juegos sueltos.
- **Nunca se inventa un día:** si Steam solo da un mes, un trimestre o un año, el juego aparece debajo del mes y no en una fecha imaginaria.
- **Para llevar:** todos los días exactos se pueden guardar como archivo de calendario para Google Calendar, Outlook o el celular. No hace falta iniciar sesión, pero la lista debe ser pública o haber una clave Web API.

## 📰 Novedades de tus juegos (3.2.4)
Notas del parche y novedades de los creadores de tus juegos, tal como Steam las publica. No hacen falta ni inicio de sesión ni clave. A Steam se le pregunta juego por juego: a menudo por lo que juegas, rara vez por el resto.

- **Una lista para todos tus juegos:** el botón “Novedades de tus juegos” de la página *Estadísticas* muestra las notas del parche y los anuncios de los juegos que tienes, lo más nuevo primero. Solo notas del parche, solo lo no leído, solo juegos con estrella o con búsqueda. El texto se lee directamente en la aplicación, en tu idioma si los creadores lo han traducido. Un clic derecho en un juego en marcha abre sus propias novedades.
- **Te avisa si quieres:** pon una estrella a tus juegos favoritos y recibirás un mensaje cuando haya algo nuevo, en la PC, en el celular y, si quieres, en Discord y similares. Varias publicaciones se reúnen en un solo mensaje.
- **Con cuidado hacia Steam:** sin iniciar sesión y sin clave. La aplicación pregunta juego por juego, como mucho 240 veces por hora: a menudo por lo que juegas, rara vez por el resto. Con una biblioteca grande tarda uno o dos días en preguntar una vez por cada juego. Se puede ajustar con qué frecuencia y para qué juegos.
- **Android y iPhone:** la misma lista se abre desde la página *Biblioteca* de la aplicación, y cada página de juego lleva a sus propias novedades. Lo que lees en un dispositivo queda leído en todos.

## 🔑 Activar claves (0.7.4)
Pega muchas claves de Steam a la vez; el programa las activa una a una respetando el límite de Steam. La lista de resultados (`keys_redeemed.json`) guarda las claves solo **enmascaradas**.

## 💾 Partidas guardadas (0.7.8)
Lista cada juego con partidas en Steam Cloud en esta PC. Haz copia de juegos elegidos o de todos en ZIP, conserva las N más recientes por juego (`savegame_keep`) y restaura cualquier copia. Antes de cada restauración se copian primero los archivos actuales. Para llevar partidas a otra PC: copia la carpeta de copias, elígela allí y restaura.

**Partidas fuera de Steam Cloud (1.3.9):** con la base Ludusavi (manifiesto abierto, descargado bajo demanda, en caché, actualizado cada semana por ETag) la ventana también encuentra partidas en AppData, Documentos, la carpeta del juego y el registro. Cada lugar se guarda de forma portable (`<winAppData>/…`). Opciones: juegos, lugares, otros sistemas, Proton, registro, frenos de seguridad – vista básica más “Avanzado”. Licencia: Ludusavi Manifest MIT, datos PCGamingWiki CC BY-NC-SA 3.0.

**Editor de partidas (1.4.1):** *✏ Editar partida…* abre los archivos de guardado del juego elegido y cambia valores sueltos: JSON, INI/CFG, XML, plist, SQLite, PlayerPrefs de Unity en el registro y partidas gzip/zlib en su formato, lo demás en hexadecimal (búsqueda de números y texto, cambiar bytes). Solo se escriben los valores cambiados, el resto queda byte a byte. Antes de cada guardado el archivo se copia a `savegames/editor/<AppID>/` (*Deshacer* lo recupera); si el juego cambió el archivo mientras tanto, no se escribe nada. Cierra el juego antes. 22 opciones (`save_editor_*`).

**Nueva pestaña principal *💾 Partidas* (1.4.7):** cada juego de tu biblioteca en una lista, junto a las partidas encontradas en esta PC (carpetas de Steam Cloud y ubicaciones de Ludusavi): origen, archivos, tamaño, último cambio y copias hechas. Busca por nombre o AppID, muestra todos los juegos, solo los que tienen partidas o solo los que no, y ordena por nombre, último cambio, tamaño o AppID, se esté idleando lo que sea. *✏ Editar partida…*, *💾 Hacer copia ahora*, *📂 Abrir carpeta* y *Mostrar ubicaciones* actúan sobre el juego elegido; *📄 Abrir cualquier archivo…* abre una partida que la búsqueda no encontró. Antes el editor estaba a cuatro clics bajo *Ajustes → Extras → Partidas*. *✏ Editar partida…* abre el editor de ese juego directamente, *🗂 Partidas …* abre la ventana de copias con el juego ya seleccionado. buscar automáticamente al abrir la pestaña, mostrar también partidas de juegos fuera de la biblioteca, mostrar copias y qué hace el doble clic (editar, ubicaciones, carpeta, copia). Se guardan en `config.json` (`savetab_*`).

**Partidas guardadas en texto claro, menú de trucos y mods (1.5.7):**
- **Dinero en vez de jeroglíficos:** dinero, experiencia, galletas u orbes aparecen como valores sencillos, con botones rápidos (+1,000,000, ×10, Máx.) y trucos listos como “reparar todo” o “todas las habilidades”. Primeros juegos: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Trucos y texto claro:** este botón nuevo de la pestaña de partidas guardadas muestra también los códigos, comandos de consola y opciones de lanzamiento de los propios juegos (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 juegos en total) y coloca una partida terminada (Tomb Raider 2013, Just Cause 2).
- **Mods desde su propio repositorio de GitHub:** se instalan, actualizan y quitan con un clic, primero el Buckshot Mod Menu. Un instalador solo se inicia si su suma de verificación coincide con la de GitHub.
- **Solo sin conexión:** los juegos en línea o con antitrampas quedan bloqueados. Cada partida se copia antes de un cambio y se vuelve a leer después. Los valores de los camiones se comprobaron con partidas reales, pero todavía no dentro del juego en marcha. Opciones: `cheats_*` en `config.json`, incluidas descripciones de juegos propias.

**Partidas de juegos que no son de Steam, registro más seguro (2.5.5):**
- **Juegos que no son de Steam:** La pestaña de partidas guardadas encuentra ahora también las de juegos que añadiste tú a Steam y las de juegos en las carpetas que indiques. Los busca en la base de datos Ludusavi (unos 2,700 juegos que no están en Steam, más los que también existen en otros lugares).
- **Juegos propios:** Para todo lo que ninguna lista conoce, escribe un nombre y elige las carpetas o archivos. Copiar y restaurar funcionan como en cualquier otro juego. Se rechazan unidades enteras y carpetas como Documentos.
- **Registro restaurado con seguridad:** Antes de restaurar se copian ahora también las claves actuales del registro, y la pregunta muestra las claves. Solo se escriben las que la base de datos asigna a este juego; todo lo demás de una copia queda fuera. Si una parte de la copia está dañada, no se cambia nada.
- **Sin valores a medias:** Los juegos de Unity guardan algunos números de una forma poco común que las copias cortaban por la mitad. Ahora se conservan byte a byte. Opciones nuevas: claves de todos los usuarios, conservar valores más nuevos o restaurar con exactitud, límite de tamaño. Todavía no se incluyen las partidas en el registro de juegos que funcionan con Proton en Linux.

### Las partidas guardadas se copian solas (3.3.4)

- **Juegas, paras, guardado:** cuando dejas de jugar, el programa copia las partidas guardadas del juego. Antes las compara con la última copia, para no copiar nada dos veces si no ha cambiado nada.
- **Recoge lo suyo:** se conservan cinco copias automáticas por juego, o las que quieras. También puedes fijar una antigüedad máxima y un límite de espacio. La más reciente se queda siempre, y las copias hechas a mano nunca se borran por esto.
- **Tus reglas:** todos los juegos, solo algunos o todos menos algunos. Si quieres, también copia al iniciar un juego o cada pocos minutos mientras juegas. El botón “Copiar lo que cambió” lo hace al momento para todos los juegos. Te avisa solo si algo sale mal, después de cada copia o nunca.
- **También en Android y iPhone:** la página “Partidas” de la biblioteca muestra qué juegos tienen copias, de cuándo son y cuánto ocupan. Los teléfonos que pueden controlar la PC pueden iniciar una copia allí. Al teléfono nunca llega ningún archivo, y las copias solo se restauran en la PC.
- Funciona mientras el programa está en marcha, con juegos iniciados desde Steam. En Mac, Steam no dice qué juego está abierto, así que allí solo funciona el botón. Viene desactivado; se activa en los ajustes.

## 💽 Espacio en disco e instalaciones (0.7.6)
Cada carpeta de biblioteca de Steam con espacio libre, cada juego instalado por tamaño y última partida, *Abrir carpeta*, *Desinstalar en Steam*. Los **restos** (caché de sombreadores, archivos del workshop, descargas abandonadas de juegos que ya no están) van solo a la **papelera** – nunca se borran definitivamente, nunca una carpeta de juego.

### Qué juegos pueden irse cuando una unidad está llena (3.4.0)

- **Dejarlo en marcha no es jugar:** Steam apunta “última partida: hoy” en cada juego que se dejó en marcha. El programa descuenta antes su propio tiempo, y ves lo que de verdad no tocaste en años.
- **Solo los necesarios:** dices cuántos GB deben quedar libres. El programa marca justo los juegos que hacen falta, primero los grandes que llevas mucho sin jugar, y antes cuenta lo que Steam olvidó borrar.
- **Desinstala Steam:** tú eliges y Steam vuelve a preguntar por cada juego. La lista muestra qué juegos tienen copia de sus partidas, y un botón crea antes las que faltan. Un juego no tiene que estar instalado para dejarlo en marcha.
- **Tus reglas:** avisar por debajo de un número de GB o de una parte de la unidad; primero los más grandes, los más abandonados o los menos jugados; los recientes, nuevos o muy jugados se quedan; puedes excluir juegos y unidades para siempre.
- **También en Android y iPhone:** la página “Hacer espacio” de la biblioteca muestra cada unidad y la misma lista. Los celulares que pueden controlar la PC pueden proteger un juego. Desde el celular no se puede desinstalar nada.
- La lista está en la ventana “Instalación y espacio en disco”, pestaña “Hacer espacio”. El aviso de unidad casi llena está desactivado hasta que lo actives en “Hacer espacio en unidades llenas”, en los ajustes. Solo se puede descontar el tiempo que este programa apuntó.

## 🗂 Ordenar colecciones (0.8.0, opcional)
Crea colecciones de Steam adicionales según reglas que marques: género, grupos de tiempo de juego, instalados, licencias gratuitas, logros al 100 %. **Por defecto no pasa nada.** Tus colecciones nunca se tocan – el programa solo escribe colecciones con su prefijo (`SIA · `). Steam debe estar cerrado; antes se hace una copia, *Restaurar copia* lo deshace.

### Colecciones que se llenan solas según reglas (1.5.3)
- **“Todas las demos”, “todos con el 100 % de logros”, “todo con un 90 % o más de reseñas positivas”:** en *🏷 Ordenar colecciones* cada regla mantiene llena una colección de Steam, o una por género, etiqueta principal, valoración, tipo, año de lanzamiento o desarrollador.
- **Plantillas y editor de reglas:** 16 reglas listas en *Desde plantilla* o las tuyas con 28 condiciones (tipo, género, etiquetas, valoración, logros, tiempo de juego, precio, Steam Deck, colecciones propias …), unidas con “todas” o “al menos una”. El tamaño mínimo, “solo los 20 mejores” y las excepciones están en *Avanzado*; el número de juegos que encajan se muestra en directo.
- **Nada sin vista previa ni copia de seguridad:** la vista previa nombra cada juego que entra (＋) o sale (−), solo se escriben las colecciones que cambian y la copia se compara antes con el original. Mientras falten datos de la tienda, la escritura está bloqueada. Tus propias colecciones nunca se tocan.
- **En las reglas de colecciones (1.9.0):** la duración, la parte ya jugada, los días desde la última partida y ProtonDB son condiciones nuevas, así que “verificado en Steam Deck y menos de 10 horas” es una sola regla. Entre las plantillas nuevas están *Dominados* (100 % de logros y más tiempo jugado del que hace falta para terminarlo) y *Abandonados* (empezado, sin terminar y sin tocar durante meses). a ProtonDB se le pregunta juego por juego y solo por los que cumplen todas las demás condiciones. Las respuestas se guardan. Mientras falte una nota, la escritura de colecciones queda bloqueada para que ningún juego salga por error. Las duraciones vienen de IGDB con tu propia clave gratuita o de los tiempos que hayas escrito.

## 🧹 Restos de Steam
Elimina carpetas `shadercache` vacías y claves de registro huérfanas de juegos desinstalados (activado por defecto, `cleanup_steam_leftovers`). Botones *Limpiar restos de Steam* y *Reiniciar Steam*.

## 👥 Cuentas de Steam (1.5.9)
- **Un clic en lugar de iniciar sesión:** *Ajustes → Cuentas de Steam* muestra las cuentas que Steam ya recuerda en esta PC. El programa detiene lo que está en marcha, cierra Steam, pone la otra cuenta y vuelve a abrir Steam. Las contraseñas nunca se leen, se piden ni se guardan.
- **Cada cuenta conserva lo suyo:** juegos terminados, historial de Free Packages, ajustes de tiempo de juego y logros, exclusiones, clave Web API e inicio de sesión de la tienda pertenecen a una cuenta y vuelven con ella. Tú eliges qué se separa. Si un programa cambia de cuenta, el otro lo sigue.
- **No se pierde nada:** los dos ajustes de Steam se guardan antes de cada cambio y se restauran si algo falla, un cambio interrumpido por un cierre inesperado se termina en el siguiente inicio, y después el programa comprueba quién inició sesión de verdad.
- **Después del cambio** no se inicia nada por defecto; si quieres, lo que estaba en marcha antes o lo último que funcionó en esa cuenta. En *Avanzado*: tiempos de espera, número de copias, modo sin conexión, abrir Steam minimizado, mostrar nombres de usuario (`account_*` en `config.json`).
- Añadir una cuenta: en Steam elige “Cambiar de cuenta” (no “Cerrar sesión”), inicia sesión una vez y marca “Recordarme”.

## 🎪 Eventos de Steam (1.6.2)
- **Qué hay y qué falta:** *Ajustes → Eventos de Steam* muestra las rebajas actuales de Steam, cuántos de sus objetos gratuitos ya tienes, lo que se hizo hoy y las fechas de las próximas rebajas, festivales y del Next Fest.
- **Primero, solo un aviso:** por defecto el programa solo te avisa, en esta PC y en el celular, y cada mensaje llega una vez. Si lo permites, recorre cada día tu lista de descubrimientos, pero solo mientras las rebajas den algo por ello y con una pausa después de cada juego. También recoge la calcomanía gratis del día si la hay.
- **Nunca dinero, puntos ni votos:** no se compra nada, no se gastan puntos y tu voto en los Steam Awards sigue siendo tuyo. Los juegos de la lista cuentan después como vistos. Si Steam cambia algo, el programa lo dice y se detiene en lugar de adivinar.
- **Muchas opciones** en *Avanzado*: qué lista, cuántas al día, pausa, hora, qué avisos, cuántos días antes (`event_*` en `config.json`). Los dos programas comparten el progreso, nada se hace dos veces. Comprobado con un Steam simulado; los pasos con inicio de sesión aún no se han ejecutado en una cuenta real.
- El celular necesita la app 1.6.2 y muestra el mensaje en el idioma del programa de la PC. El ayudante funciona en las ventanas de ambos programas, no en el modo servidor.

## 📸 Capturas de pantalla y archivos de Workshop en una sola ventana (1.6.3)
- **Todas las capturas de esta PC:** ordenadas por juego, con vista previa, búsqueda, filtros y tamaño. Los nombres de los juegos salen de tu PC, así que también funciona sin conexión.
- **Borrar con red de seguridad:** Steam debe estar cerrado, el programa pregunta antes y cada imagen va a una copia ZIP. Un clic lo devuelve todo, incluida la entrada en la lista de Steam.
- **Exportar y añadir:** guarda imágenes como ZIP o carpeta con nombres legibles, o pon tus propias imágenes PNG y JPG en la lista de capturas de Steam. El programa no sube ni publica nada, eso lo haces tú en Steam.
- **Workshop:** cada elemento descargado con nombre, tamaño y estado: actualizado, versión más nueva pendiente, falta, retirado de Workshop. Los restos de juegos que ya no están instalados van a la papelera tras preguntar.
- **Opciones:** `shots_*` y `workshop_*` en `config.json`. Hasta ahora solo probado con carpetas de Steam inventadas, no con una real.

### Las capturas se copian solas en tu propia carpeta (3.3.8)

- **Presiona F12, sigue jugando y encuéntrala después:** Steam esconde las capturas en carpetas que solo tienen números por nombre. Cuando dejas de jugar, el programa pone una copia de cada captura nueva en tu carpeta, con un nombre legible como “Half-Life 2 2026-12-28 21-04-10.jpg” y una carpeta por juego.
- **De paso, una copia en tu nube:** elige una carpeta que sincronice Proton Drive, OneDrive u otro servicio y las imágenes llegarán también allí. El programa en sí no sube nada.
- **Tus originales no se tocan:** la carpeta de Steam solo se lee, y en la tuya nunca se borra ni se sustituye nada. Una imagen que ya está no se copia dos veces, y una copia que tires no vuelve.
- **Tus reglas:** todos los juegos, solo algunos o todos menos algunos; ordenadas por juego, año o mes; también las imágenes que ya tienes o solo las nuevas. El programa deja lugar libre en la unidad, 1000 MB si no eliges otra cosa, y solo avisa cuando algo sale mal.
- **También en Android y iPhone:** la página “Capturas” de la biblioteca muestra cuántas imágenes tiene cada juego y cuántas están copiadas. Los celulares que pueden controlar la PC pueden mandar copiar las nuevas. Las miniaturas en el celular están desactivadas hasta que las permitas en la PC, porque en las capturas pueden verse chats o nombres.
- Funciona mientras el programa está en marcha y está desactivado hasta que lo actives, en “Copiar capturas automáticamente” en los ajustes o en la ventana “Capturas y Workshop”. Las imágenes de juegos ocultos se dejan fuera, salvo que las quieras.

## 🖼️ Las imágenes de toda la tienda de Steam por adelantado (1.7.4)
- **Toda la tienda en tu disco:** una opción de los ajustes carga las imágenes de todas las páginas de la tienda de Steam en un solo archivo. La búsqueda de la tienda y Free Packages muestran entonces sus imágenes al instante, incluso sin internet. Desactivado de fábrica.
- **Conoces el tamaño antes de empezar:** el programa carga unas cuantas imágenes reales y dice cuánto espacio y tiempo necesita el resto. Medido en diciembre de 2026 para toda la tienda: unos 12 GB en tamaño normal, 3 GB en pequeño, 25 GB en grande, varias horas en segundo plano.
- **Tú eliges:** toda la tienda, solo tu biblioteca o solo tu lista de deseados; juegos, DLC, demos y más; tamaño de imagen, carpeta, límite en GB, velocidad y horario (`spic_*`). Hace una pausa mientras juegas tú.
- **Parar y seguir:** pausa cuando quieras, tras un reinicio continúa donde se quedó. Los dos programas comparten el archivo y nunca cargan dos veces la misma imagen. Antes de borrar siempre se pregunta.
- **Más memoria para imágenes:** 256 MB en lugar de 64, hasta 8 GB (`qt_pic_memory_mb`).

## 🗃️ Resumen del año (1.9.8)
- **El expediente laboral de tu PC:** el botón *Resumen del año* de la página de estadísticas abre un expediente con cinco hojas: Entradas y salidas, Turnos, Tareas, Méritos, Informe. Cada hoja se puede guardar como imagen.
- **Solo lo demostrado:** cuenta las sesiones registradas y las horas de desbloqueo de Steam, no estima nada e indica desde qué día hay datos. En el primer inicio lee sesiones anteriores del propio registro del programa. Con varias cuentas de Steam lo omite, porque el registro no dice de quién era cada sesión.
- **Ambos programas toman nota:** qué juego funcionó y cuándo, y cuándo se obtuvo un paquete gratuito, ahora se guarda para siempre en un pequeño archivo por año en la carpeta de datos (`play_history_2026.json`). Se queda en tu computadora.
- **Seis opciones:** por ejemplo, el número de juegos de la lista, ocultar los nombres de los juegos o frases sobrias en lugar del guiño.

**Steam Replay (2.6.8)**

- **Una sexta página, “Steam Replay”:** el resumen del año muestra también lo que contó Steam: horas, juegos, logros, días seguidos, horas por mes y los juegos más jugados, junto a lo que registró la app.
- **Nada estimado:** Steam cuenta del 1 de enero al 14 de diciembre en todos tus dispositivos, la app solo lo que inició en esta PC. La página lo indica. Si Steam no da números, explica por qué, y un botón abre el Replay en la página de Steam.
- **Nota sincera:** la lectura se probó con Replays públicos reales. Un Replay privado necesita tu sesión de Steam o tu clave Web API; eso solo se probó con un Steam simulado.

## 🏆 Una vitrina con tus logros más raros (3.4.3)

- **Lo más raro primero:** Steam solo muestra juego por juego lo raro que es un logro. “Vitrina de trofeos” reúne los logros desbloqueados de toda tu biblioteca en una lista, con la parte de jugadores que tiene cada uno.
- **Puntos:** cuanto más raro, más: 1 punto por lo que tiene todo el mundo, 100 puntos con un 1 %, 1000 puntos con un 0.1 % o menos. También ves cuántos tienes hasta el 1 %, 5 %, 10 %, 25 % y 100 %.
- **Tres listas:** los logros, los juegos con sus puntos y su logro más raro, y lo último que se añadió. Puedes buscar en ellas y guardarlas como tabla CSV.
- **Sin ayuda de este programa, si quieres:** el interruptor “Solo juegos sin ayuda de este programa” deja fuera cada juego en el que funcionó el modo de logros. Lo que queda lo conseguiste de verdad.
- **Un aviso por un logro raro, si quieres:** eliges a partir de qué porcentaje, y si para todos los juegos o solo los que no tuvieron ayuda. Está apagado hasta que lo actives.
- **También en Android y iPhone:** la página “Vitrina de trofeos” de la biblioteca muestra las mismas listas y el interruptor. El celular no guarda nada.
- Se abre con el botón “Vitrina de trofeos” de la página “Estadísticas”. Necesita tu clave Web API, y los “detalles de los juegos” deben ser públicos en Steam. Una biblioteca grande se consulta poco a poco y con pausas; después solo los juegos con logros nuevos. Puedes dejar fuera juegos sueltos y los que tienen miles de logros.

## 📚 Acabar con la pila de la vergüenza (3.4.4)

- **Lo que aún espera:** “Pila de la vergüenza” ordena toda tu biblioteca en estos grupos: Sin tocar, Jugando, A medias, Acabado, Dominado, Abandonado, Sin final.
- **Solo cuenta lo que jugaste de verdad:** el idling se descuenta y los logros desbloqueados por este programa no cuentan. Un juego al 100 % que nadie jugó sigue en la pila.
- **Qué acabar después:** los juegos en el orden que elijas, cada uno con el tiempo que le queda. También ves cuántas horas pide toda la pila y cuándo desaparece a tu ritmo.
- **Tu palabra cuenta:** puedes fijar a mano el estado y la duración de un juego, dejar fuera juegos sueltos y guardar las listas como tabla CSV.
- **Mensajes solo si quieres:** cuando hayas acabado un juego, y una vez por semana o por mes cómo va la pila. Ambos están desactivados hasta que los actives.
- **También en Android y iPhone:** la página “Pila de la vergüenza” de la biblioteca muestra las mismas listas. Un celular que puede controlar también puede fijar el estado de un juego. El celular no guarda nada de eso.
- Se abre con el botón “Pila de la vergüenza” de la página “Estadísticas”. No se pregunta nada a Steam. Las duraciones vienen de IGDB con tu propia clave gratuita, o de ti; sin ellas también ves lo que nunca has tocado.

## 📥 Las descargas de Steam de un vistazo (3.4.6)

- **Qué se descarga, qué espera y por qué:** “Descargas de Steam” muestra cada juego que no está al día con su avance, la velocidad y el tiempo restante, y guarda una lista de lo que terminó.
- **El idle ya no bloquea tus actualizaciones:** si no lo permites en Steam, no descarga mientras hay un juego en marcha, y para Steam un juego en idle está en marcha. Con “El idle se aparta para las descargas”, el tiempo de juego, los logros y las tarjetas se pausan hasta que todo está descargado y luego siguen solos. Está desactivado hasta que lo actives; el botón “Apartarse ahora” lo hace una vez.
- **La PC sigue despierta para ello:** no se duerme antes de que Steam acabe. Lo que pasa después lo decides en “Suspensión de la PC”; si quieres, las descargas por sí solas también pueden apagarla.
- **Mensajes solo si quieres:** por cada juego terminado o una vez cuando está todo, y cuando Steam retiene una descarga.
- **También en Android y iPhone:** la página “Descargas de Steam” de la biblioteca muestra lo mismo. Un celular que puede controlar puede hacer que el idle se aparte o siga. El celular no guarda nada de eso.
- Se abre con el botón “Descargas de Steam” de la página “Estadísticas”. Los archivos de Steam solo se leen, sus ajustes no se cambian nunca y no se pregunta nada a Steam por internet. Lo de cerca que lo siga depende de cada cuánto escribe Steam esos archivos.

## 🪦 Ver cuáles de tus juegos ya no se pueden comprar (3.4.7)

- **Lo que desapareció de la tienda:** “Ya no se vende” muestra los juegos de tu biblioteca que Steam ya no vende, en tres grupos: Ya no se vende, Página desaparecida, No en tu país. Los conservas y puedes seguir jugando.
- **Desde cuándo:** Steam no dice cuándo desapareció un juego. Por eso el programa mira por sí solo una vez al día y anota el día. En lo que ya faltaba antes de la primera consulta, la lista dice “antes” de ese día.
- **Sin falsas alarmas:** un juego solo cuenta si sigue faltando en una segunda consulta 12 horas después. Si la tienda afirma que la mayoría de tus juegos desaparecieron de golpe, no se anota nada.
- **Mensajes solo si quieres:** cuando desaparece un juego, o también cuando vuelve uno. También se puede vigilar tu lista de deseados, porque lo que desaparece de ahí ya no se puede comprar en Steam. Ambas cosas están desactivadas hasta que las actives.
- **También en Android y iPhone:** la página “Ya no se vende” de la biblioteca muestra la misma lista. El celular no guarda nada de eso.
- Se abre con el botón “Ya no se vende” de la página “Estadísticas”. Cuesta una pregunta a Steam por cada 200 juegos, sin clave y sin iniciar sesión. Las demos, versiones de prueba y herramientas quedan fuera salvo que quieras verlas. La lista se puede guardar como tabla CSV.

## 🧩 Ver qué DLC les faltan a tus juegos y cuánto cuestan (3.4.9)

- **Lo que falta:** “DLC de tus juegos” muestra los DLC de tus juegos que no están en tu cuenta, con el precio de hoy, el descuento y el día en que acaba la oferta. Puedes cambiar entre: Todos los que faltan, En oferta, Gratis, Nuevos, Juegos.
- **Lo completo que está cada juego:** en los juegos ves cuántos de sus DLC tienes y cuánto cuestan juntos los que faltan, hoy y sin descuentos.
- **No se adivina nada:** lo que tienes está en la lista de licencias de Steam de esta PC. Si falta, la página lo dice en vez de darlo todo por ausente.
- **Avisos solo si quieres:** cuando sale un DLC nuevo para uno de tus juegos o cuando hay uno en oferta, desde el descuento y hasta el precio que elijas. Cada oferta se avisa una vez. Desactivado hasta que lo actives.
- **También en Android y iPhone:** la página “DLC de tus juegos” de la biblioteca muestra las mismas listas. El celular no guarda nada.
- Se abre con el botón “DLC de tus juegos” de la página “Estadísticas”. Hace una consulta a Steam por cada 200 juegos y cada 200 DLC, sin clave ni inicio de sesión. El programa nunca compra nada: un doble clic solo abre la página de la tienda. Las listas se pueden guardar como tabla CSV.

## 🚀 Ver, cambiar y recuperar los parámetros de lanzamiento de todos tus juegos (3.5.0)

- **Todo en una lista:** Steam esconde los parámetros de lanzamiento como `-novid` en las propiedades de cada juego. “Parámetros de lanzamiento” los muestra para toda tu biblioteca, con búsqueda y como tabla CSV.
- **Solo se cambia con Steam cerrado:** Steam escribe su archivo al cerrarse y desharía cualquier cambio. Por eso un cambio espera y se escribe en cuanto Steam está cerrado. El programa nunca cierra Steam para eso y antes hace una copia del archivo.
- **Ya no se pierde nada:** los parámetros de lanzamiento no están en Steam Cloud. Si desaparecen de esta PC, por ejemplo tras reinstalar Steam, “Recuperar lo perdido” los devuelve. El programa anota cada cambio con su día.
- **Muchos juegos a la vez:** elige varios juegos para añadir algo, quitar algo o usar una plantilla tuya. Lo que parece un descuido se marca: una comilla abierta, una palabra repetida, un `%command%` que falta.
- **En Android y iPhone, solo para leer:** un parámetro de lanzamiento puede iniciar cualquier programa, así que ningún celular puede cambiarlos. La PC tacha las contraseñas y claves antes de enviarlos.
- Lo abres con el botón “Parámetros de lanzamiento” en la página “Estadísticas”. No se pregunta nada a Steam, todo ocurre en un archivo de esta PC.

## 👥 Cuántas personas juegan ahora mismo a tus juegos (3.5.2)

- **Un vistazo a cada sala:** “Número de jugadores” muestra para toda tu biblioteca cuántas personas tienen abierto cada juego en este momento, con búsqueda, filtro y como tabla CSV.
- **De abarrotado a desierto:** cada juego dice lo vivo que está. Los juegos sin un alma están marcados, y también aquellos en los que tu PC es toda la comunidad. Si Steam no cuenta un juego, lo pone así en lugar de un cero.
- **Lo habitual:** Steam solo dice el número actual. Por eso el programa anota el mejor número de cada día y, tras tres días, muestra si juega más o menos gente de lo normal, además del máximo que vio.
- **Cuando un juego despierta o se duerme:** si quieres, recibes un aviso en la PC, el celular o Discord. Solo cuenta si una segunda consulta horas después dice lo mismo, porque a las cuatro de la mañana todos los juegos están tranquilos. Desactivado de fábrica.
- **En Android y iPhone:** la misma lista con búsqueda y filtro, también en la demo. Los juegos ocultos no aparecen.
- Lo abres con el botón “Número de jugadores” en la página “Estadísticas”. No hace falta clave ni inicio de sesión. Steam responde sobre un solo juego por pregunta, así que una biblioteca grande se consulta en pequeñas tandas a lo largo del día; tú decides cada cuánto y a qué ritmo.

## ☁️ Ver las partidas de tu Steam Cloud y copiarlas a tu PC (3.5.3)

- **Un vistazo a la nube:** “Partidas en Steam Cloud” muestra de qué juegos guarda Steam archivos tuyos, cuántos y de qué tamaño, también de juegos no instalados. Con búsqueda, filtro y como tabla CSV, y para cada juego la lista de sus archivos.
- **Copias en casa:** un botón deja copias en una carpeta de tu PC, cada juego en la suya. Después solo se traen los archivos nuevos o cambiados. Si quieres, el programa lo hace solo; de fábrica está desactivado.
- **Las versiones anteriores se quedan:** cuando cambia una partida, tus copias anteriores se conservan, de fábrica tres por archivo. Lo que desaparece de la nube sigue en tu PC.
- **Solo lee:** en la nube no se cambia, borra ni sube nada. Si la unidad se llena demasiado, la copia se detiene a tiempo y te avisa.
- **En Android y iPhone:** la misma lista con búsqueda y filtro, también en la demo, y un botón para que la PC copie un juego o todos. Las copias siempre quedan en la PC, y el celular no ve nombres de archivo.
- Lo abres con el botón “Partidas en Steam Cloud” en la página “Estadísticas”. Usa el inicio de sesión web que ya configuraste para los paquetes gratuitos. Mirar cuesta una consulta a Steam; copiar, una más por cada juego con novedades.

## 📌 Tus propias notas, valoraciones y estados para cada juego (3.5.5)

- **¿Por dónde iba?** “Notas de juegos” guarda una nota para cada juego: dónde lo dejaste, qué viene después y qué puerta no deberías volver a abrir. Con búsqueda en nombres y textos, filtros, juegos fijados arriba y como tabla CSV.
- **Tu valoración, tu veredicto:** cinco estrellas con medias, de 1 a 10 o de 1 a 100; puedes cambiar la escala cuando quieras sin perder nada. En el mismo lugar dices si un juego está terminado, en pausa o abandonado, y “Pila de la vergüenza” lo sabe al instante. Una lista muestra lo que terminaste pero nunca valoraste.
- **Un recordatorio en el momento justo:** si quieres, la nota aparece al iniciar un juego y al final se te pregunta dónde lo dejaste. Los juegos en idle no cuentan. Desactivado de fábrica.
- **Privado:** las notas se quedan en la carpeta del programa. Steam nunca las ve, no aparecen en el registro y los avisos al celular solo dicen que hay una nota, no lo que pone.
- **En Android y iPhone:** leer, escribir, valorar y fijar desde el sofá, también en la demo. Si la nota se cambió mientras tanto en la PC, no se sobrescribe nada y se te avisa. El celular no guarda ninguna copia y tú decides qué celulares ven las notas.
- Lo abres con el botón “Notas de juegos” en la página “Estadísticas” o con “Nota y puntuación” en el menú de un juego. Para los recordatorios hay que saber qué juego está en marcha; donde Steam no lo dice, las notas funcionan igual.

## 🛍️ Tus juegos de otras tiendas, comparados con Steam (3.5.6)

- **¿Qué tengo y dónde?** “Juegos de otras tiendas” muestra lo que tienes en Epic, GOG y Amazon, leído de Epic Games Launcher, GOG Galaxy, Heroic y Amazon Games. Si has vinculado Xbox, Ubisoft u otras cuentas en GOG Galaxy, sus juegos también están. Con búsqueda, filtros, tus horas y como tabla CSV.
- **No comprar dos veces:** la lista marca lo que también tienes en Steam y lo que está en tu lista de deseados de Steam aunque ya lo tengas en otra tienda.
- **Sincero con los nombres:** se compara por el nombre. Si solo cambia la edición, como “Ultimate Edition”, pone “probablemente”, y las remasterizaciones siguen siendo juegos propios. Si dos juegos solo comparten nombre por casualidad, un clic derecho termina la comparación.
- **Un aviso si quieres:** cuando tienes un juego por duplicado o cuando ya tienes un deseado en otra tienda. Desactivado de fábrica.
- **En Android y iPhone:** la misma lista con búsqueda y filtros, también en la demo. Nunca se envían carpetas, los juegos ocultos quedan fuera y tú decides qué celulares la ven.
- Se abre con el botón “Juegos de otras tiendas” de la página “Estadísticas”. Solo se leen archivos que los lanzadores guardan en esta PC: sin iniciar sesión, sin internet y sin cambiar nada allí. Un lanzador que no está instalado simplemente se omite.

## 🤝 Programas que empiezan y terminan con tus juegos (3.5.8)

- **Tus ayudantes te acompañan:** OBS, Discord, un gestor de mods o tu propio script se inician solos cuando empiezas a jugar y se cierran cuando terminas. Tras el juego hay una breve espera, para que un cuelgue no lo cierre todo.
- **Un plan para cada programa:** para todos los juegos, todos menos algunos o solo ciertos; junto con el juego o después (ideal para una copia de seguridad); con retraso, opciones de inicio, su propia carpeta y minimizado (Windows).
- **Cierra con educación:** dejarlo abierto, pedirle que se cierre o forzarlo si hace falta. Un programa que ya estaba abierto antes nunca se cierra.
- **Solo cuenta jugar de verdad:** los juegos que solo están en idle no inician nada.
- **En Android y iPhone:** ves qué programas están abiertos y qué pasó por último, también en la demo, y puedes activar o desactivar cada uno. Un celular no puede añadir ni iniciar programas y nunca ve archivos ni carpetas.
- Se abre con el botón “Programas para tus juegos” de la página “Estadísticas”; “Iniciar con este juego” en el menú de un juego asigna uno rápidamente. Un programa que pide permisos de administrador no se inicia; el historial lo indica.

## 🧩 Vigilar y guardar tus mods del Workshop (3.5.9)

- **Mira qué pasa con tus mods:** “Mods de Workshop” muestra cada mod del Workshop de Steam en esta PC: cuál tiene una actualización, cuál cambió desde tu última partida y cuál desapareció del Workshop. Con búsqueda, filtros, tamaño y como tabla CSV.
- **Conserva lo que se perdería:** cuando un autor borra un mod, Steam tarde o temprano también lo quita de tu PC. Si quieres, el programa copia antes tus mods en la carpeta que elijas: todos, solo los de ciertos juegos o solo los que acaban de desaparecer.
- **El camino de vuelta tras una mala actualización:** guarda hasta 20 versiones anteriores de cada mod, para el día en que una actualización rompa tu partida guardada.
- **Sin falsas alarmas:** un mod desaparecido solo se avisa tras una segunda comprobación, y si Steam dice que varios mods, es decir, todos los que tienes, desaparecieron de golpe, el programa no se lo cree. Los avisos sobre mods desaparecidos o actualizaciones están desactivados hasta que los actives.
- **En Android y iPhone:** la misma lista con búsqueda y filtros, también en la demo. Desde ahí puedes iniciar otra comprobación o una copia; los archivos se quedan siempre en la PC y nunca se envían carpetas.
- Se abre con el botón “Mods de Workshop” de la página “Estadísticas”. No hace falta clave ni inicio de sesión. El programa solo copia lo que Steam ya ha descargado y no cambia nada en las carpetas de Steam.

## 📔 Un diario de lo que jugaste de verdad (3.4.1)

- **Sin el idle:** Steam suma el juego y el idle, así que sus horas dicen poco aquí. El diario anota cada juego que está en marcha sin que lo haya iniciado este programa, con su comienzo y su final.
- **Tus horas reales, desde el primer día:** la lista “Horas reales de la biblioteca” resta de las horas de Steam el idle que este programa conoce, en cada juego y en toda tu biblioteca.
- **Cuatro listas y un gráfico:** juegos, días, sesiones y horas reales, de hoy, 7 días, 30 días, un año o todo, junto al mismo periodo anterior. Puedes buscar en ellas y guardarlas como tabla CSV.
- **Tus reglas:** no cuentan las sesiones demasiado cortas ni las tan largas que seguramente olvidaste cerrar el juego; las pausas cortas son parte de la sesión; una noche de juego puede pertenecer al día anterior; puedes dejar juegos fuera. Puedes borrar sesiones o hacer que las antiguas se olviden.
- **Avisos, si quieres:** un recordatorio de descanso, un aviso al llegar a tu límite del día y un resumen cada semana o cada mes. Están desactivados hasta que los actives.
- **También en Android y iPhone:** la página “Diario de juego” de la biblioteca muestra las mismas listas. El celular no guarda nada y no puede borrar nada.
- Se abre con el botón “Diario de juego” de la página “Estadísticas”; las opciones están en los ajustes, en “Diario de juego”. Las sesiones se anotan en Windows y Linux mientras el programa está abierto. En Mac Steam no dice qué juego está en marcha, así que allí solo funcionan las horas reales. El idle anterior a las notas del programa no se conoce y cuenta como jugado.

## 👥 Comparar con amigos (3.1.2)
Tu tiempo de juego junto al de tus amigos de Steam: todas las horas, las dos últimas semanas y cada juego en común. La aplicación solo ve lo que Steam muestra a todos; los perfiles cerrados aparecen como privados. Lo que lee se queda en esta PC.

- **Tres vistas:** “Amigos” ordena a todos por horas, con tu puesto y quién va justo delante y detrás de ti. “Un amigo” te pone junto a una persona, juego por juego. “Juego por juego” muestra tu puesto entre todos los amigos que tienen el mismo juego.
- **La misma regla para todos:** tus propias horas se consultan igual que las de tus amigos, así nadie parte con ventaja. Mientras hay juegos en marcha, tus horas siguen creciendo en la lista.
- **Dónde está:** el botón “Comparar con amigos” de la página *Estadísticas*. La aplicación consulta a un amigo tras otro, como mucho una vez al día salvo que lo quieras antes. Se pueden excluir personas y juegos concretos.

## 🏅 Comparar logros (3.2.6)
Tus logros junto a los de tus amigos de Steam: todos juntos, amigo por amigo y juego por juego, hasta cada logro. La aplicación solo ve lo que Steam muestra a todos. Lo que lee se queda en esta PC; aparte de él, solo tus celulares vinculados pueden mostrarlo.

- **Tres vistas:** “Amigos” ordena a todos por logros desbloqueados, por juegos al 100 % o por progreso medio. “Un amigo” te pone junto a una persona, juego por juego, y puede mostrar solo los juegos en los que uno tiene más. “Juego por juego” muestra tu puesto en cada juego y quién tiene más.
- **Hasta cada logro:** haz doble clic en un juego para ver cada logro, qué hay que hacer, lo raro que es en el mundo y desde cuándo lo tiene cada uno. Lo que solo tiene tu amigo va primero. El texto de los logros ocultos sigue oculto hasta que quieras verlo.
- **Suave con Steam:** una consulta cubre hasta 100 juegos, y después solo se vuelve a preguntar por juegos con nuevo tiempo de juego, como mucho cada tres días salvo que lo quieras antes. La pausa, el número de amigos y la antigüedad se pueden ajustar.
- **Dónde está:** el botón “Comparar logros” en la página *Estadísticas*. Los amigos y juegos que dejaste fuera de la comparación de horas también faltan aquí.
- **También en Android y iPhone:** “Comparar logros” en la página de estadísticas de la aplicación y en la página de cada juego: la clasificación, un amigo y cada logro de un juego con su fecha. En la PC decides qué celulares pueden verlo (`remote_friend_achievements`): como con las horas, todos, los que tienen “Control”, solo los de administrador o ninguno. Va cifrado por el camino y el celular no guarda nada.

## 🎲 Una noche de juegos con tus amigos de Steam (3.6.7)

- **¿A qué podemos jugar todos esta noche?** Marca quién se apunta y “Noche de juegos” muestra los juegos multijugador de todo el grupo: quién los tiene, cuántas horas suman, las reseñas y el precio. Guarda el grupo y la próxima vez bastará un clic.
- **No solo lo que tienen todos:** con Remote Play Together basta una copia para todos. Los juegos gratuitos y los que solo le faltan a uno también están en la lista, con el nombre y el precio. El programa nunca compra nada.
- **A la medida de su noche:** en línea, cooperativo, unos contra otros, en un sofá o en la red local; nuevo para todos o conocido por todos; por horas, reseñas, nombre o precio. Si aun así no se ponen de acuerdo, decide el sorteo, y la lista va como texto a su chat.
- **Nada de adivinar:** a quien oculta sus juegos en Steam se le nombra, pero no se le cuenta. A la tienda se le pregunta por juegos, nunca por personas. Steam no dice cuánta gente cabe en un juego, así que mira la página de la tienda antes de que todos lo instalen.
- **En Android y iPhone:** los mismos grupos, filtros y sorteo, también en la demo. En la PC decides qué celulares pueden verlo (`remote_night`): como con las horas, todos, los que tienen “Control”, solo los de administrador o ninguno. Los nombres viajan cifrados y el celular no guarda nada.
- Se abre con el botón “Noche de juegos” de la página “Estadísticas”. Usa tu clave gratuita de la Steam Web API. Las personas y los juegos que dejaste fuera de la comparación con amigos también quedan fuera aquí.

## 🔎 Búsqueda en la tienda (1.4.9)
Pestaña principal tras **📊 Estadísticas**: busca sin conexión en todo el catálogo de Steam en caché (~200 000 apps). Filtros por tipo, precio, descuento, logros, reseñas, fecha de lanzamiento, plataformas, Steam Deck, etiquetas, categorías, desarrollador y editor, o una línea de búsqueda como `trofeos>=5000 precio<=2`. **Ocultar juegos de la biblioteca** está activado por defecto. Plantillas: *5000+ logros*, *juegos más baratos para el contador de juegos* (juegos de pago reales, sin free-to-play, ordenados por precio), *bien valorados y baratos* y más; puedes guardar las tuyas. Columnas, orden y límite en *Opciones de visualización*; exportación CSV. La primera vez el catálogo obtiene una sola vez los campos extra (unos 25 minutos en segundo plano).

**En la búsqueda de la tienda (1.9.0):** dos columnas nuevas, la duración para terminar un juego y *ProtonDB* (lo bien que funciona un juego en Linux y Steam Deck). Ambas se pueden ordenar, filtrar en el formulario y escribir en la línea de búsqueda, por ejemplo `deck:verified beat<=10` o `proton:gold`. El botón *Cargar tiempos y ProtonDB* consulta los juegos de la búsqueda actual.

- **Packs junto a Juegos en la búsqueda de la tienda:** todos los bundles y paquetes de Steam (unos 49,500) con su número de juegos, cuántos son nuevos para ti y el precio por juego nuevo. Con búsquedas ya preparadas como *Lo más barato por juego* o *Todo hasta 1 €*, filtros y orden. La primera carga tarda unos diez minutos; después la lista aparece al instante. (2.1.1)
- **Marcar y reunir:** marca juegos y paquetes en las dos listas, por ejemplo todos los de 49 centavos, y *Poner en el carrito* los pone juntos en tu carrito de Steam. Antes ves la lista con los precios de hoy. Lo que ya tienes, lo que ya está en el carrito o en un paquete marcado se deja fuera.
- **El programa nunca paga:** solo llena el carrito. La compra la terminas tú en la página de Steam.
- **Nota honesta:** la carga de paquetes y precios se probó con el Steam real. Llenar el carrito de una cuenta con sesión iniciada solo se probó por ahora con un Steam simulado.

- **Catálogo de paquetes:** las opciones de caché tienen un bloque nuevo debajo del catálogo de Steam. *Guardar en caché todo el catálogo de paquetes* pregunta a Steam por cada número de paquete que existe y guarda las respuestas en `steam_cache.db`: nombre, precio, contenido y descuento de todo lo que hay en la tienda, y lo que Steam revela de los paquetes fuera de la tienda. De muchos de ellos Steam solo dice que existen. (2.1.9)
- **A tu ritmo:** lo inicias, lo pausas y lo actualizas por separado de todo lo demás. La primera pasada dura unas cinco o seis horas; tras una pausa o un reinicio sigue en el mismo punto. Está apagado hasta que lo enciendas, y tú eliges cuánto se carga.
- **Se mantiene al día solo:** los paquetes que nombra la lista de cambios de Steam se vuelven a consultar en pocos minutos. Además hay pasadas cortas según la regla de la tabla de cachés y una completa cada 30 días. Actualizar nunca borra nada.
- **Búsqueda de paquetes incluida:** mientras el catálogo está encendido, la búsqueda de paquetes usa su lista y ya no carga una propia.

## 🔎 Búsqueda en cada columna (0.5.9)
Cada tabla tiene un buscador por columna: texto, `!palabra` (sin), `>20`, `<5`, `5..10`, `a | b` (o).

## Avisos a Discord, Telegram y más (2.6.0)

Todo está desactivado hasta que lo actives, y usas tus propios accesos; no hay ningún servicio común de por medio. Discord y Telegram pueden leer lo que se envía allí. Las direcciones y los tokens se guardan cifrados y nunca aparecen en el registro.

- **Cuatro lugares nuevos para los avisos:** Discord, Telegram, Home Assistant y cualquier webhook propio (n8n, Node-RED, Slack …). Allí llegan juegos terminados, paradas, paquetes gratis, eventos de Steam, cortes de internet y el informe de la mañana, también sin celular.
- **Cada uno usa sus propios accesos:** no hay ningún servicio común de por medio y todo está desactivado hasta que lo actives. Las direcciones y los tokens se guardan cifrados y se tachan en el registro.
- **Cada lugar tiene sus reglas:** qué mensajes, con o sin nombres de juegos, en silencio o no. Las horas de silencio, la agrupación y el límite diario valen para todos. Home Assistant y tu propia dirección también pueden recibir una señal de vida periódica.
- **Probar antes de confiar:** cada lugar tiene un botón de prueba y dice con claridad qué falla. El chat de Telegram se encuentra con un clic. Si un servicio se cuelga, los demás y los juegos siguen.

### Discord

1. En Discord: clic derecho en tu canal → Editar canal → Integraciones → Webhooks → Nuevo webhook.
2. Copia la URL del webhook y pégala arriba.
3. Envía una prueba y luego actívalo.

### Telegram

1. En Telegram, escribe /newbot a @BotFather, elige un nombre y pega el token arriba.
2. Abre tu bot nuevo, toca Iniciar y escríbele cualquier cosa.
3. Presiona “Buscar mi chat”, envía una prueba y luego actívalo.

### Home Assistant

1. En Home Assistant, abre tu perfil → Seguridad → crea un token de acceso de larga duración y pégalo arriba. La vía “webhook” no necesita token, solo el ID del disparador webhook.
2. Envía una prueba y luego actívalo.
Como evento (steam_idle_message) o webhook, tus automatizaciones pueden reaccionar a kind, title y text.

### Tu propia dirección (webhook)

Para todo lo demás que acepte un webhook, como n8n, Node-RED, Slack, Mattermost o un script propio. Fuera de tu red doméstica, la dirección debe empezar por https.

## 🌐 Una extensión del navegador muestra en las páginas de Steam cómo va un juego aquí (2.7.8)

- **Un cuadro en la página del juego:** en la tienda, en la comunidad y en las tarjetas ves horas, objetivo, logros y si el juego está en marcha. Un clic lo inicia o lo detiene. Si está en tu lista gratuita, el cuadro también lo dice.
- **Pequeñas marcas en las imágenes:** en la búsqueda, las listas y la portada, cada juego de tu biblioteca lleva sus horas. ▶ = en marcha, ✓ = objetivo alcanzado.
- **Precio y precio más bajo (3.2.3):** en la página de la tienda de un juego que aún no tienes, el recuadro muestra el precio de hoy, el más bajo de la historia con su fecha y la diferencia. En el precio más bajo se pone verde. Para ello necesitas tu propia clave gratuita de IsThereAnyDeal en los ajustes de precios del programa.
- **Sin clave:** el recuadro muestra el precio más bajo que vio el propio programa y desde cuándo lo observa. No afirma que sea el más bajo de la historia.
- **Ajustable:** desactívalo en el programa o en la extensión, muéstralo también en tus juegos y elige a qué distancia del precio más bajo se pone verde.
- **Cuánto valen las cosas (3.6.4):** en la búsqueda del mercado y en tu inventario, una pequeña etiqueta en cada artículo muestra lo que recibirías tras las comisiones y cuántos tienes. Los valores salen de lo que el programa ya sabe, así que una página llena no le cuesta a Steam ni una consulta. “≈” indica un valor aproximado de la lista de todo el mercado.
- **El artículo cuya página está abierta:** precio, lo que recibes tras las comisiones, cuántos tienes, el cambio en 30 días y en un año, el rango del último año y las ventas de las últimas 24 horas.
- **Tu inventario:** la página del inventario muestra cuántos artículos tienes y cuánto dan tras las comisiones.
- **Insignias:** en la página de una insignia, un clic obtiene lo que cuestan las tarjetas que faltan para el siguiente nivel y para el nivel máximo. El botón siguiente abre la página de compra de Steam con esas tarjetas.
- **Solo mirar:** la extensión nunca compra, vende ni confirma nada; eso lo haces tú en Steam. Cada parte se puede desactivar, y tú eliges qué importe muestran las etiquetas y a partir de qué importe aparecen.
- **El ícono del navegador:** muestra cuántos juegos están en marcha. Al hacer clic los ves, detienes uno suelto e inicias o detienes el tiempo de juego.
- **Cómo conseguirla:** Ajustes → Extensión del navegador → “Configurar la extensión” muestra los tres pasos. Funciona en Chrome, Edge, Brave, Opera, Vivaldi y Firefox. Aún no está en las tiendas de los navegadores, así que la cargas desde una carpeta; tras una actualización del programa se renueva sola. Firefox la olvida al cerrarse.
- **Privada:** solo habla con el programa de la misma PC, con su propia clave. No ve contraseñas ni tu sesión de Steam y no puede desbloquear logros. Si quieres, solo mira.

## 🔤 La letra que quieras: 60 incluidas y más de 1800 a un clic (3.6.1)

- **Cada parte con su letra:** en “Aspecto” → “Fuentes” eliges con qué se escriben el texto, los títulos, las listas y el código. La ventana cambia al momento, y un clic devuelve la letra habitual.
- **Una lista que aguanta miles:** cada nombre está escrito con su propia letra, incluso antes de cargarla. Busca, filtra por tipo, origen y escritura, y prueba tu propia frase en cualquier tamaño.
- **Carga solo lo que te guste:** vienen 60 familias incluidas. Más de 1800 libres de Google Fonts se cargan una a una con “Cargar”, siempre comprobadas y con su licencia.
- **Tu propia colección:** con “Carpetas propias” le enseñas al programa tus carpetas de fuentes. Solo se leen, no se cambia ni se copia nada en ellas.
- **Sin cuadros vacíos:** lo que una fuente no sabe escribir, como árabe, hindi o japonés, lo escribe otra adecuada. Para 19 escrituras vienen pequeñas fuentes Noto por si tu sistema no tiene ninguna.

## 🎲 El dado de fuentes: otra letra cada pocos minutos, horas, días, semanas o meses (3.6.6)

- **Una sorpresa programada:** con “Cambiar la fuente al azar” en “Fuentes”, la ventana sortea una fuente nueva cada 20 minutos, cada 3 días o una vez al mes, como quieras. De fábrica está apagado.
- **Tus reglas:** eliges qué fuentes participan (incluidas, favoritas, las de esta PC o todas), qué tipos, y si cambia todo, solo los títulos o cada parte por separado. Ninguna se repite hasta que hayan salido todas.
- **Siempre hay vuelta atrás:** “Recuperar mi fuente” en el aviso, en el menú de la bandeja o Ctrl+Mayús+F recupera tu fuente al momento. Esos botones siempre se escriben con la letra habitual, aunque el dado saque jeroglíficos.
- **No molesta:** solo participan fuentes que saben escribir tu idioma, no se carga nada de internet, y un cambio espera mientras escribes, te desplazas o respondes a una pregunta. El idling ni se entera.
- **Prueba fuentes con tu propio texto:** en “Fuentes”, tu texto de prueba puede aparecer en cada fila de la lista (“También en la lista”), con muestras listas para letras y parecidos como 0 y O. Las mejores reciben una estrella.
- **Páginas propias:** los ajustes terminan ahora con “Fuentes” y, debajo, “Idiomas”. Allí mismo añades y quitas idiomas, sin otra ventana, y los dialectos tendrán su propia lista.
