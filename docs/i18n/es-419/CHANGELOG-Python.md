# Registro de cambios – Steam Idle Automation (Aplicación de escritorio)

> 🌍 [English](../../CHANGELOG-Python.md) · Español (Latinoamérica)

Una versión que falta aquí no contiene cambios en este programa.

## [4.1.4] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Nuevo – Las demos se quedan fuera y tienen su propia casilla
- **Apps, herramientas y demos por separado:** ahora cada una tiene su propia casilla donde antes se elegían juntas. Las demos vienen desactivadas, y aparece una pequeña nota cuando algo las activa.
- **Una comprobación de verdad:** son los datos de Steam los que dicen qué es una demo, no el nombre. Mientras las demos estén desactivadas, ninguna recibe tiempo de juego, se inicie como se inicie. Los títulos que Steam no clasifica también esperan, y ves cuántos son.
- **Paquetes gratuitos:** antes de agregar un paquete se comprueba si es una demo.
- **Tests:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Corregido – El programa ya no se congela
- **Se acabó el bloqueo:** desde la v4.0.0, el nudo vivo y la carga de las imágenes de los juegos podían esperarse el uno al otro para siempre. La ventana se congelaba, el procesador trabajaba casi al 100 % y la aplicación móvil daba la PC por desconectada. Ahora ninguno espera al otro.
- **¿Desactivaste el nudo por eso?** Ya puedes volver a activarlo.
- **Tests:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Nuevo – Comprar las tarjetas que faltan: termina las colecciones empezadas y mira qué aporta a tu nivel de Steam
- **Primero, terminar lo empezado:** la lista muestra ahora solo lo que le falta a la próxima insignia de cada colección, así que 22 tarjetas por colección se reducen a unas pocas. El cálculo hasta el nivel de insignia elegido está a un toque.
- **Ordena como quieras:** menos tarjetas que faltan, más baratas, más jugadas o por nombre, ahora también en el celular.
- **Lo que aporta:** la página dice cuántas insignias, y más o menos cuánto dinero, pide el próximo nivel de Steam, y cuántos XP dan juntas todas las colecciones abiertas. Las colecciones completas y las tarjetas que todavía caen gratis se cuentan aparte.
- **Tests:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Nuevo – Nudo vivo en la vista general
- **Un vistazo dice qué está en marcha:** cada juego en marcha es un punto de luz que recorre los alambres de acero, naranja para las horas y azul para los logros. Un punto verde está en camino mientras se agregan paquetes gratuitos. Mientras haya algo en marcha, el propio nudo se mece en el espacio; si no, queda quieto como acero frío y no consume cálculo.
- **Las novedades como luz:** cada logro nuevo lanza un anillo de luz azul por todo el nudo, cada paquete gratuito nuevo uno verde.
- **Tú eliges:** en la configuración, en “Diseño”, el nudo puede moverse, quedarse quieto o desactivarse. En una ventana pequeña pasa a la tarjeta “En marcha ahora”, así la lista no pierde ninguna fila.
- **Tests:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Corregido – Comprar las tarjetas que faltan: la PC lee los precios de todas las colecciones
- **Todas, no solo las diez primeras:** la PC lee ahora poco a poco los precios de todas las colecciones que coinciden, esté o no abierto el celular. Pregunta lo bastante despacio para Steam, así que una lista larga tarda unas horas. Después de un reinicio sigue donde se quedó.
- **Un precio antiguo sigue visible, con su fecha:** antes desaparecía a las seis horas y volvía a ser “precio desconocido”. El carrito sigue sin llenarse nunca con precios antiguos: la PC le pregunta antes a Steam otra vez.
- **Ves por dónde va:** la PC y el celular muestran, por ejemplo, “120 de 507” y dicen por qué todavía falta un precio.
- **Tests:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Corregido – La ventana sigue al alcance cuando se apagan y encienden los monitores
- **De vuelta a su lugar:** cuando se apagan o encienden monitores, Windows lanza la ventana de un lado a otro. Unos tres segundos después de que todo se calma, el programa la regresa a donde estaba, en el mismo monitor.
- **La barra de título se queda en la pantalla:** algunas páginas hacían la ventana más alta que el monitor, y crecía hacia arriba hasta que nadie podía alcanzar la barra de título. Ahora ninguna página puede hacerlo.
- **F11 presionada cuenta una vez:** antes cambiaba hasta 31 veces por segundo entre pantalla completa y ventana, y la barra de tareas parpadeaba a la vez.
- **Tests:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Nuevo – Vuelven doce detalles de la ventana antigua
- **Primero pregunta:** “Borrar perfil de inicio de sesión” ahora pregunta antes. Y si borras el catálogo de Steam, la pregunta avisa de que volver a cargarlo tarda una media hora.
- **Ya no se calla:** si no se pueden guardar los ajustes, un aviso se queda hasta que funcione y el programa lo intenta de nuevo cada minuto. El registro dice ahora cuándo una ejecución pasa a espera y por qué un inicio aún espera precios o tiempos para terminar.
- **Paquetes gratis:** desactiva “Usar la búsqueda de la Steam Store” en “Tipos” y solo se procesará tu lista de SteamDB pegada. Debajo de la lista ves qué filas están en pantalla.
- **Explicaciones y una tecla:** vuelven las ayudas en los botones de inicio, las copias de seguridad, la búsqueda en la tienda y sobre el icono de la bandeja. La tecla Suprimir quita un juego de una lista, y el registro vuelve a anotar más cambios.
- **Tests:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Nuevo – Tú eliges cuántos paquetes al azar se prueban después de un rechazo
- **Paquetes al azar para probar después de un rechazo:** después de un rechazo deciden 1, 2, 3, 5 o 10 paquetes al azar, o los que hagan falta hasta que uno funcione. De fábrica son 2. Está en la configuración de paquetes gratuitos.
- **Una opción en lugar de tres:** “Hasta que uno funcione” también sigue probando durante la pausa, con intervalos cada vez más largos, de 1 a 10 minutos, y siempre con otro paquete. Reemplaza a la antigua prueba durante la espera, a su intervalo y a la omisión automática después de fallas.
- **Tests:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Corregido – Un paquete rechazado ya no frena a todos los demás paquetes gratuitos
- **La fila vuelve a avanzar:** si Steam rechazaba un paquete, el programa preguntaba el motivo por segunda vez, terminaba en una página de inicio de sesión y lo tomaba por el límite de activaciones de Steam. Ahora cuenta la primera respuesta de Steam. Después de un rechazo deciden dos paquetes al azar: si uno pasa, solo se descarta el rechazado; si no, el programa hace una pausa. Cada comprobación elige otros distintos.
- **Vuelven las palabras de Steam:** el paquete muestra lo que Steam dijo de verdad. Si falta el producto base, el paquete pasa enseguida a los omitidos, sin pausa.
- **Tests:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Corregido – La pantalla completa tiene una salida visible, y un segundo inicio no abre un segundo programa
- **Una puerta con manilla:** tras F11, el botón de maximizar solo alternaba entre pantalla completa y maximizada. Ahora la barra de título muestra “Salir de pantalla completa”. También Esc, un doble clic, el botón de maximizar y arrastrar la barra de título llevan fuera, al tamaño de antes.
- **Con uno basta:** si el programa ya está abierto, otro inicio trae su ventana al frente en lugar de abrir un segundo programa que inicie los mismos juegos otra vez. Si se está cerrando, el nuevo espera. El registro dice ahora quién lo inició y cómo cambia la ventana.
- **Ya no encoge:** una ventana cerrada maximizada perdía unos 16 píxeles en cada inicio. Ahora conserva su tamaño.
- **Tests:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Cambiado – Cada lista llena la ventana, sea cual sea su tamaño
- **Se acabó el espacio muerto:** cada lista grande llega ahora hasta el borde inferior, en Tiempo de juego, Logros, Free Packages y en todas las demás páginas, con cualquier tamaño de ventana. Hasta ahora la página más llena fijaba la altura de las demás, y debajo quedaba un solar vacío.
- **El zoom se queda dentro:** más grande o más pequeño solo cambia filas, texto e imágenes. El marco de la lista no se mueve. Las filas siguen sin cortarse nunca.
- **Tres opciones menos:** la misma altura, qué listas la comparten y el número fijo de filas desaparecieron. Los valores antiguos de tus ajustes ya no hacen nada.
- **Tests:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Corregido – Las actualizaciones silenciosas conservan el acceso directo y un Setup fallido lo dice
- **Tu escritorio se queda como está:** cuando el Setup de Windows se ejecuta sin ventana, por ejemplo desde un script o un gestor de paquetes, una actualización ya no borra el acceso directo del escritorio. Uno que hayas borrado tú tampoco vuelve. Las actualizaciones desde el propio programa nunca tuvieron este fallo.
- **Un fallo se llama fallo:** si la instalación no funciona, el Setup de Windows sin ventana termina ahora con un código de error en lugar de anunciar éxito. La ventana del Setup en Linux hace lo mismo.

- **Tests:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Nuevo – El dado de fuentes: otra letra cada pocos minutos, horas, días, semanas o meses
- **Una sorpresa programada:** con “Cambiar la fuente al azar” en “Fuentes”, la ventana sortea una fuente nueva cada 20 minutos, cada 3 días o una vez al mes, como quieras. De fábrica está apagado.
- **Tus reglas:** eliges qué fuentes participan (incluidas, favoritas, las de esta PC o todas), qué tipos, y si cambia todo, solo los títulos o cada parte por separado. Ninguna se repite hasta que hayan salido todas.
- **Siempre hay vuelta atrás:** “Recuperar mi fuente” en el aviso, en el menú de la bandeja o Ctrl+Mayús+F recupera tu fuente al momento. Esos botones siempre se escriben con la letra habitual, aunque el dado saque jeroglíficos.
- **No molesta:** solo participan fuentes que saben escribir tu idioma, no se carga nada de internet, y un cambio espera mientras escribes, te desplazas o respondes a una pregunta. El idling ni se entera.
- **Prueba fuentes con tu propio texto:** en “Fuentes”, tu texto de prueba puede aparecer en cada fila de la lista (“También en la lista”), con muestras listas para letras y parecidos como 0 y O. Las mejores reciben una estrella.
- **Páginas propias:** los ajustes terminan ahora con “Fuentes” y, debajo, “Idiomas”. Allí mismo añades y quitas idiomas, sin otra ventana, y los dialectos tendrán su propia lista.

- **Tests:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Nuevo – Los idiomas y las fuentes dependen solo de sus carpetas
- **Lo pones y ya está:** deja un archivo de idioma en `languages` o una fuente en `fonts` y podrás elegirlos en el próximo inicio. Si lo borras, desaparece. No hay que cambiar nada más.
- **Que falte algo no es un drama:** lo dañado o ausente se omite sin decir nada, solo lo anota el registro. Si falta el idioma elegido, el programa habla inglés o, si no, cualquiera que encuentre; si falta la fuente, usa la estándar. Arranca incluso con las dos carpetas vacías.
- **Cada archivo habla por sí mismo:** un archivo de idioma dice su nombre, su dirección de escritura y su forma de escribir los números. La lista central ya no existe, así que un archivo no puede hacer tropezar a los demás.
- **Tus archivos se quedan:** el Setup, las actualizaciones y las descargas no los tocan. Si has cambiado un archivo de idioma del programa, tu versión se guarda en la carpeta de datos antes de que una actualización la sustituya.
- **Directo a la carpeta:** “Gestionar idiomas” tiene el nuevo botón “Abrir carpeta”. Los idiomas están ahora por orden alfabético, con el inglés primero.

- **Tests:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Añadido – Extensión del navegador: valores del mercado en las páginas de Steam
- **Cuánto valen las cosas:** en la búsqueda del mercado y en tu inventario, una pequeña etiqueta en cada artículo muestra lo que recibirías tras las comisiones y cuántos tienes. Los valores salen de lo que el programa ya sabe, así que una página llena no le cuesta a Steam ni una consulta. “≈” indica un valor aproximado de la lista de todo el mercado.
- **El artículo cuya página está abierta:** precio, lo que recibes tras las comisiones, cuántos tienes, el cambio en 30 días y en un año, el rango del último año y las ventas de las últimas 24 horas.
- **Tu inventario:** la página del inventario muestra cuántos artículos tienes y cuánto dan tras las comisiones.
- **Insignias:** en la página de una insignia, un clic obtiene lo que cuestan las tarjetas que faltan para el siguiente nivel y para el nivel máximo. El botón siguiente abre la página de compra de Steam con esas tarjetas.
- **Solo mirar:** la extensión nunca compra, vende ni confirma nada; eso lo haces tú en Steam. Cada parte se puede desactivar, y tú eliges qué importe muestran las etiquetas y a partir de qué importe aparecen.

- **Tests:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Corregido – Los idiomas se quedan, los mods desconectados no se pierden y los programas arrancan siempre
- **Un archivo de idioma dañado cede su lugar:** el programa usa entonces el siguiente que esté bien en lugar de mostrar huecos. Una descarga fallida ya no frena a las demás, un error se avisa una vez y no sin parar, y quitar el idioma que se está mostrando ya no cierra la ventana de golpe.
- **“Programas para tus juegos” no se atasca:** un programa que no quiere arrancar ya no detiene a los demás, y uno que se está cerrando vuelve a arrancar para el siguiente juego. Un historial vaciado sigue vacío. En Linux también arrancan los accesos directos y los scripts sencillos.
- **Desconectado no es desaparecido:** “Mods de Workshop” ya no da tus mods por perdidos solo porque falte una unidad. Un mod que no cabe o no se puede leer ya no interrumpe la copia del resto.
- **“Fuentes” no olvida nada:** las fuentes con apóstrofo en el nombre funcionan, una fuente en una unidad desconectada sigue elegida, y un disco lleno ya no te cuesta la lista de fuentes cargadas.
- **Ocupado solo significa ocupado:** si “Pila de la vergüenza”, “Diario de juego”, “Descargas de Steam” o el historial de juego no pueden leer su archivo un momento, ya no ponen en su lugar una copia más antigua. En Windows, la ventana espera menos veces mientras se guarda algo.

- **Tests:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Nuevo – La letra que quieras: 60 incluidas y más de 1800 a un clic
- **Cada parte con su letra:** en “Aspecto” → “Fuentes” eliges con qué se escriben el texto, los títulos, las listas y el código. La ventana cambia al momento, y un clic devuelve la letra habitual.
- **Una lista que aguanta miles:** cada nombre está escrito con su propia letra, incluso antes de cargarla. Busca, filtra por tipo, origen y escritura, y prueba tu propia frase en cualquier tamaño.
- **Carga solo lo que te guste:** vienen 60 familias incluidas. Más de 1800 libres de Google Fonts se cargan una a una con “Cargar”, siempre comprobadas y con su licencia.
- **Tu propia colección:** con “Carpetas propias” le enseñas al programa tus carpetas de fuentes. Solo se leen, no se cambia ni se copia nada en ellas.
- **Sin cuadros vacíos:** lo que una fuente no sabe escribir, como árabe, hindi o japonés, lo escribe otra adecuada. Para 19 escrituras vienen pequeñas fuentes Noto por si tu sistema no tiene ninguna.

- **Tests:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Corregido – Las notas nunca se sobrescriben y ningún lanzador pierde sus juegos
- **Nadie sobrescribe tu nota:** antes de guardar, “Notas de juegos” mira qué hay ahora en el archivo. Si otra PC o tu celular ha cambiado la nota mientras tanto, el programa te avisa y tu texto se queda en la ventana.
- **Cerrado significa guardado:** la ventana de una nota solo se cierra cuando la nota está guardada de verdad. Un archivo ocupado un momento u otra cuenta de Steam ya no te cuestan el texto, y nunca acaba en la cuenta equivocada.
- **Los recordatorios cuentan bien:** la suspensión y un reloj cambiado ya no falsean el tiempo de juego, y una nota reescrita se vuelve a mostrar.
- **Un archivo dañado no detiene a nadie:** si un archivo de un lanzador no se puede leer, “Juegos de otras tiendas” muestra igualmente todo lo de los demás y conserva el resto de la última vez. Hasta ahora podían faltar todos los juegos de ese lanzador.
- **Solo lo nuevo es nuevo:** un lanzador leído por primera vez, otra forma de comparar o una segunda PC con la misma carpeta ya no traen mensajes sobre juegos que tienes desde hace años.
- **Oculto sigue oculto:** un juego oculto ya no aparece en “Juegos de otras tiendas” cuando solo viene de la biblioteca familiar o tu biblioteca aún se está cargando. Las horas llevan un decimal, así que media hora ya no es “0 h”.

- **Tests:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Corregido – Steam Cloud se copia de verdad y el número de jugadores sabe qué es lo habitual
- **Las copias llegan solas de verdad:** quien abría “Partidas en Steam Cloud” cada pocos días aplazaba siempre la copia automática. Y tras un error, una parada o el cierre del programa sigue a las pocas horas o en el siguiente inicio, no días después.
- **Una página rota no detiene a nadie:** si Steam no puede mostrar los archivos de un juego, los demás se copian igual. Y si Steam rehace su página, el programa ya no afirma que la copia está completa.
- **Dos cuentas, dos carpetas:** si dos cuentas de una PC tienen el mismo juego, cada una recibe su propia carpeta. Hasta ahora una podía expulsar las partidas de la otra de las versiones anteriores.
- **Nombres raros, carpetas profundas:** llegan los archivos con acentos o espacios en su dirección, y también las rutas muy largas en Windows.
- **Sin esperas infinitas:** una unidad de red que nunca responde ya no mantiene la PC encendida. Y un juego que abres mientras aún se consulta a Steam muestra ahora sus archivos en vez de una lista vacía.
- **“Número de jugadores” aprende aunque mire pocas veces:** con una consulta cada cinco días o menos, nunca se conocía lo habitual. Los juegos sin respuesta ya no frenan a los demás, y un juego que despierta desde cero está arriba del todo.
- **Apagado es apagado:** si desactivas “Número de jugadores” durante una consulta, termina al momento. Las bibliotecas grandes ya no paran la ventana al guardar, y al salir no se pierde nada.

- **Tests:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Corregido – Los parámetros de lanzamiento quedan intactos, las contraseñas ocultas y no falta ningún DLC
- **Las contraseñas se quedan en la PC:** “Parámetros de lanzamiento” ahora también las oculta para el celular cuando están entre comillas simples, tras un punto y coma o dentro de una dirección web.
- **Solo se añade lo que falta:** una plantilla con `-novid -nojoy` ya no escribe `-novid` dos veces. Las variables como `PROTON_LOG=1` se quedan al principio, si no el juego no habría arrancado.
- **Nada se borra por error:** si editas varios juegos con parámetros distintos y presionas OK en la línea vacía, todo queda como está. Quitar algo ya no toca los juegos que nunca lo tuvieron.
- **Listo al momento:** los parámetros de lanzamiento se abren también antes de cargar tu biblioteca. Lo que cambias en Steam se nota aunque otro cambio siga esperando.
- **“DLC de tus juegos” en un servidor:** sin ventana, la página siempre decía que no había conexión con Steam. Ahora también muestra allí tus DLC.
- **Cada DLC cuenta:** los juegos con más de 500 DLC se cortaban, Train Simulator tiene casi 900. Y con miles de ofertas la ventana ya no se queda parada varios segundos.
- **Sin falsas alarmas:** si cambias el país de la tienda, ya no se avisa de cada DLC como oferta nueva. Una opción que cambias durante una consulta ya no se olvida.

- **Tests:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Corregido – El idle siempre vuelve tras una descarga, y “Detener todo” llega a cada pregunta a Steam
- **Apartarse siempre termina:** si una carpeta de Steam dejaba de responder, por ejemplo una unidad de red apagada, el idle podía quedar en pausa para siempre. Ahora la duración máxima que ajustas vale en todos los casos.
- **“Descargas de Steam” pasa menos por alto:** una actualización pequeña que empezó y acabó entre dos consultas aparece ahora en la lista. Los juegos ignorados cuentan igualmente al comprobar si Steam está ocupado, y un reloj atrasado ya no confunde la velocidad.
- **Las opciones actúan al momento:** si desactivas la vigilancia, también termina la pausa del idle y la PC ya no se mantiene despierta por ello. El tiempo que se guarda la lista se aplica enseguida, y una consulta a mano muestra su resultado aunque la vigilancia esté apagada.
- **“Detener todo” llega a todo:** también se detienen las preguntas de “Ya no se vende”. Cambiar otra opción ya no reinicia las de tu nivel de Steam. Mientras cambias de cuenta o estás sin conexión, se deja en paz la tienda.
- **“Ya no se vende” pregunta menos:** si la tienda omite un juego en su respuesta, se vuelve a preguntar como pronto una hora después, no cada 30 segundos. Una tienda que conoce pocos de tus juegos ya no se toma por una tienda cambiada.
- **Las notas se quedan:** si un juego falta un tiempo en tu biblioteca, el día en que desapareció de la tienda se conserva 90 días.

- **Tests:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Corregido – “Vitrina de trofeos” se llena sin el modo de logros, y “Pila de la vergüenza” conoce tu ritmo real
- **“Vitrina de trofeos” ya no se queda vacía:** solo conocía los juegos cuyos logros había contado antes el modo de logros. Ahora pregunta por todos los juegos, y en cada consulta vuelve a preguntar por los jugados hace poco.
- **El primero también cuenta:** el primer logro de un juego, y todo lo de un juego recién empezado, aparece ahora entre los últimos y en los avisos. Antes solo pasaba con juegos que ya tenían uno.
- **Menos falsas alarmas:** un solo juego del que Steam no dice nada ya no hace que tu perfil parezca privado. Una biblioteca vacía ya no vacía la vitrina, y un juego con cincuenta logros al 0.0 % ya no oculta los demás.
- **“Detener todo” se respeta:** cambiar una opción ya no reinicia las preguntas a Steam. Lo que se leyó antes de parar se avisa igualmente.
- **“Pila de la vergüenza” separa las cuentas:** si cambias el SteamID mientras se lee la lista, las horas de una cuenta ya no acaban en las notas de la otra.
- **Un ritmo más fiel:** lo que jugaste en una Steam Deck o en otra PC cuenta ahora para “Pila de la vergüenza”. Los juegos recién incluidos reciben su duración al momento, y una duración que escribes durante la lectura ya no se pierde.

- **Tests:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Corregido – “Hacer espacio” y “Diario de juego” dicen lo mismo, y nada se va sin preguntar
- **Las mismas horas reales en todas partes:** “Hacer espacio”, “Diario de juego” y “¿A qué juego hoy?” descuentan ahora el idling de la misma manera. Un juego con idling desde que se cargó la biblioteca tenía antes muy pocas horas reales, o parecía recién jugado.
- **Primero jugado, después idling:** Steam solo guarda la última fecha. “Hacer espacio” pregunta ahora al diario cuándo jugaste de verdad, y ese juego ya no se propone como olvidado.
- **Siempre una pregunta antes:** las dos listas de juegos instalados preguntan antes de pasar nada a Steam, aunque haya una copia. Una copia incompleta de las partidas ya no cuenta. Steam sigue preguntando después.
- **“Detener todo” se respeta:** una página abierta en el celular ya no vuelve a iniciar la lectura enseguida. Una lista de más de diez minutos se lee de nuevo al mirarla, y una biblioteca que Steam conoce con dos nombres cuenta una vez.
- **El diario** encuentra tu cuenta aunque se conozca más tarde, quita al momento las sesiones demasiado antiguas y se llena en cuanto se carga la biblioteca.
- **Celulares:** un celular que no puede ver una página tampoco puede presionar ya sus botones. Vale para “Hacer espacio”, “Diario de juego”, partidas, capturas, nivel de Steam, revisión de Steam, precios y lista de deseados.

- **Tests:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Corregido – Copias de capturas más seguras y una revisión de Steam más discreta
- **Nunca se sustituye nada:** la copia se escribe junto a su lugar, se compara con el original y solo entonces recibe su nombre. Si otro programa pone allí en ese momento un archivo con ese nombre, se quedan los dos.
- **Una imagen dañada no detiene nada:** una captura que no se puede leer, o un juego cuya carpeta rechaza archivos, ya no retiene las imágenes de los demás juegos. Un disco lleno se indica ahora como motivo.
- **La carpeta:** “Volver a copiar lo que falta” primero comprueba que se puede llegar a la carpeta antes de olvidar nada. Una carpeta dentro de la de Steam se reconoce también con otro nombre, por ejemplo a través de un enlace.
- **La revisión de Steam pregunta con cuidado:** entre dos peticiones hay siempre una pausa. Si Steam dice que es demasiado, esa dirección se deja en paz durante 15 minutos, aunque inicies la revisión a mano.
- **La segunda mirada** solo pregunta lo dudoso, no todo otra vez. Una pregunta interrumpida a medias ya no cuenta como “Steam ha cambiado algo”.
- **“Detener todo”** mantiene parada la revisión de Steam aunque cambies una de sus opciones justo después.

- **Tests:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Corregido – Partidas que siguen a salvo
- **Comprobada antes de contar:** cada copia terminada se vuelve a leer antes de conservarla. Una vacía o dañada ya no pasa por copia, y se nombran los archivos que no se pudieron leer.
- **Restaurar todo o nada:** primero se comprueba la copia, y tus partidas solo se sustituyen cuando todos los archivos están listos. Un disco lleno ya no deja media partida.
- **Limpieza:** la copia recién hecha se queda siempre, las incompletas ya no desplazan a las completas y dos cuentas de Steam en una misma PC ya no se desplazan entre sí.
- **Apagar y mover:** la PC solo se suspende o se apaga cuando el juego que acabas de dejar está guardado. Mientras la carpeta de las copias cambia de lugar, las nuevas esperan.
- **“Detener todo”** ahora también termina una copia iniciada a mano, después del juego en el que está. Una consulta detenida de tu nivel de Steam ya no vuelve a empezar medio minuto después.
- **Precios deseados:** se avisa de los juegos regalados, un deseo puesto antes del primer precio conocido conserva su valor y, tras cambiar de país, vuelves a recibir avisos de ofertas. Las listas largas reciben el precio más bajo de cada juego.
- **Nivel de Steam:** si en la web de Steam ha iniciado sesión otra cuenta, sus tarjetas ya no se mezclan con tu nivel.

- **Tests:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Corregido – Lo parado se queda parado
- **Vigilancia de tarjetas:** los juegos que paraste a mano o con “Detener todo” descansan de verdad hasta que lleguen más tarjetas. Antes podía volver a iniciarlos enseguida.
- **“Detener todo” y salir** ahora también detienen la comprobación de los 100 % perdidos y la lectura de los precios pagados. Una pasada interrumpida se recupera más tarde en vez de darse por hecha, y el aviso de un plazo de reembolso ya no se pierde.
- **Cambio de cuenta de Steam:** los precios pagados y las tarjetas de una cuenta ya no aparecen en la otra, y tu estado ante los amigos se restaura antes de que Steam se cierre.
- **Protección del reembolso:** si la vigilancia sigue después de un cambio de cuenta, continúa sin tocar los juegos que aún puedes devolver.
- **Un aviso honesto:** si la vigilancia dejó juegos fuera, ya no dice que se han conseguido todas las tarjetas.

- **Tests:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Corregido – Una venta ya no se corta
- **Vender el inventario:** mientras tus objetos se ponen a la venta, la PC sigue encendida, las actualizaciones esperan y al salir se pregunta antes. Antes de cambiar de cuenta de Steam, la venta se termina correctamente.
- **Tiempo restante de una venta:** se detiene mientras pausas la venta o tienes que confirmar anuncios. Antes seguía bajando.
- **Los juegos ocultos no salen en los avisos:** las noticias y los 100 % perdidos ya no los nombran, y los números de los botones coinciden con las listas.
- **Logros de amigos:** los amigos que ocultan sus horas se vuelven a leer por completo, así aparecen los logros nuevos. Una respuesta vacía de Steam ya no cuenta como “sin logros”.
- **Noticias:** una publicación antigua se puede volver a marcar como no leída, también con miles de publicaciones.

- **Tests:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Corregido – El registro de cambios vuelve a mostrar los textos correctos
- **Tras pasar desde una 5.x antigua:** la ventana mostraba los textos de versiones anteriores que antes tenían el mismo número. Ahora el programa reconoce esos restos por sí solo y carga los textos correctos. Las actualizaciones automáticas tampoco se quedan desactivadas por una nota antigua.
- **El aviso “se muestra en inglés”** solo aparece en las versiones donde algo está realmente en inglés.
- **Nuevo botón “Borrar y volver a crear”** debajo de la lista de versiones: borra solo los textos guardados del registro y los vuelve a cargar. No toca los ajustes ni los tiempos de juego, y sin Internet se conservan los textos antiguos.
- **Tests:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Añadido – Extensión del navegador: precio y precio más bajo en la tienda
- **Precio y precio más bajo:** en la página de la tienda de un juego que aún no tienes, el recuadro muestra el precio de hoy, el más bajo de la historia con su fecha y la diferencia. En el precio más bajo se pone verde. Para ello necesitas tu propia clave gratuita de IsThereAnyDeal en los ajustes de precios del programa.
- **Sin clave:** el recuadro muestra el precio más bajo que vio el propio programa y desde cuándo lo observa. No afirma que sea el más bajo de la historia.
- **Ajustable:** desactívalo en el programa o en la extensión, muéstralo también en tus juegos y elige a qué distancia del precio más bajo se pone verde.
- **Monedas:** los precios en eslotis, francos, dólares canadienses y muchas más se reconocen ahora bien, en lugar de tomarse por euros o dólares estadounidenses.
- **Tests:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Corregido – Los planes de tiempo de juego ya no se atascan
- **Bloques con “Como dice la lista”:** si la lista tenía como objetivo un precio por hora o acabar el juego, el bloque esperaba para siempre y no se iniciaba nada. Ahora funciona y los ajustes muestran las opciones correspondientes.
- **Un objetivo nuevo vale para cada juego:** tras subir las horas, cambiar de plan o volver a tirar los dados, los juegos ya superados seguían “terminados”. Ahora continúan hasta el nuevo objetivo.
- **Apps móviles antiguas y línea de comandos:** cambiar las horas solo cambia las horas. Antes el bloque podía convertirse en otro tipo.
- **Sin ventana (servidor):** un plan enviado desde el celular con un precio como objetivo ahora carga sus precios enseguida.
- **Calculadora para alcanzar a otros:** se aceptan los enlaces de Steam que contienen “=”.

- **Tests:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Seguridad – Avisos de seguridad revisados y fallos corregidos
- **Carpetas (Linux):** ahora se ignora una ruta relativa en `XDG_CONFIG_HOME` o `XDG_DATA_HOME`, como indica el estándar. Antes, los ajustes y la clave podían acabar en la carpeta desde la que se iniciaba el programa.
- **Rutas externas:** las carpetas de las variables del sistema, la carpeta de Steam y la biblioteca de Steam pasan ahora por una comprobación común que solo acepta rutas completas. Tus datos se quedan donde están.
- **Navegador de inicio de sesión (Linux, macOS):** antes de iniciar sesión solo se cierra un navegador de inicio de sesión que este programa dejó abierto. Antes podía afectar también a otro programa con una ruta parecida en su comando.
- **AppImage:** la línea de comandos solo se vuelve a iniciar desde un archivo `.AppImage` real.
- **Plugin de Steam Deck:** se corregieron dos fallos notificados en una herramienta de compilación. El plugin en sí no cambia.

- **Tests:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Nuevo – Listas del mismo tamaño en todos los modos, y solo filas completas
- **Un solo tamaño:** las listas de tiempo de juego, logros y paquetes gratis tienen ahora exactamente la misma altura, y nada salta al cambiar de modo. Si quieres, vale para todas las páginas con una lista grande.
- **Zoom que encaja:** cada paso muestra exactamente una fila más o una menos, y las filas llenan la lista. Ya no se corta ninguna fila abajo, sea cual sea el tamaño de la ventana.
- **Fila a fila:** el desplazamiento siempre se detiene en una fila completa, ahora también tras arrastrar la barra. El final de la lista también es una fila completa.
- **En un solo lugar:** *Ajustes → Aspecto → Tamaño de las listas y filas completas*. Allí eliges también un número fijo de filas para todos los modos, las filas por paso de zoom y las filas por paso de rueda.
- **Tests:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Cambiado – Cazador de puestos: puestos y horas en una sola lista, tarjetas de números arriba
- **Una lista en vez de dos:** los próximos puestos y las metas en horas están en una lista ordenada por horas. Cada fila muestra el puesto y las horas uno al lado de las otras. En una meta como 20,000 h también ves a qué puesto te lleva (≈ = estimado).
- **Más fácil de leer hasta el final:** una de cada dos filas está sombreada y la fila bajo el mouse destaca. *Ajustes → Cazador de puestos → Sombrear alternamente la lista de puestos y metas* ofrece filas, columnas, ambas o nada.
- **Primero el resumen:** las tarjetas con títulos, tiempo total, valor de la cuenta y logros están ahora encima del cazador de puestos. Se puede desactivar (*Mostrar las tarjetas de números encima del cazador de puestos*).
- **Mejor estimación:** un avance rápido o lento ya no distorsiona los puestos cercanos al top 100, y cada fila usa el ritmo que aparece encima de la lista.
- **Tests:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Añadido – Asistente de configuración: los ajustes más importantes, paso a paso
- **En el primer inicio** hace una pregunta tras otra, en nueve pasos cortos: idioma, cuenta de Steam, tiempo de juego, aspecto, celular, IA, imágenes y qué ocurre al cerrar la ventana. Las buenas sugerencias ya están elegidas o marcadas como “recomendado”.
- **Nada es obligatorio:** “Omitir” lo cierra en cualquier momento y todo se puede cambiar después en los ajustes. A quien ya usa el programa no se le molesta. Lo encuentras de nuevo cuando quieras en los ajustes, en “General”.
- **Árabe:** los círculos de las opciones están ahora a la derecha y su texto ya no se corta.
- **Tests:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Cambiado – Control desde el celular: todo en una página clara, con un solo código QR
- **Tres pasos de arriba abajo:** activar, elegir dónde quieres usar el celular y vincularlo. Justo debajo están tus celulares vinculados. Todo lo poco habitual está ordenado en “Avanzado”.
- **“Solo en casa” o “En casa y fuera”:** Cloudflare ya no es un segundo mundo junto a tu Wi-Fi, sino que se suma a ella. En casa todo sigue yendo por la Wi-Fi.
- **Un código QR en lugar de dos:** la página muestra siempre el que corresponde a tu elección. Con “En casa y fuera” lo escaneas una vez y después el celular cambia por sí solo entre Wi-Fi y buzón.

## [2.8.8] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Cambiado – Cazador de rangos: cuentas atrás sencillas, un segundo objetivo y el total en días
- **Cuenta atrás sin recuadros:** el tiempo hasta la próxima etapa se escribe ahora como el tiempo de juego total, en una línea sencilla: 3 días · 21 h · 47 min · 49 s. Toda la zona es más compacta.
- **Dos objetivos a la vez:** junto a la próxima etapa, una segunda cuenta atrás corre hacia un objetivo lejano, 100 000 horas si no lo cambias (*Ajustes → Cazador de puestos → Segundo objetivo al lado, en horas*, 0 = desactivado). En una ventana estrecha van una debajo de la otra.
- **El total en días:** bajo el tiempo de juego total se lee “= 730.4 días en total”. Es el mismo tiempo convertido, no hay nada que sumar. Si quieres, se divide en días, horas, minutos y segundos, o se desactiva (*Convertir debajo el tiempo de juego total en días*).
- **Tests:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Añadido – Una extensión del navegador muestra en las páginas de Steam cómo va un juego aquí
- **Un cuadro en la página del juego:** en la tienda, en la comunidad y en las tarjetas ves horas, objetivo, logros y si el juego está en marcha. Un clic lo inicia o lo detiene. Si está en tu lista gratuita, el cuadro también lo dice.
- **Pequeñas marcas en las imágenes:** en la búsqueda, las listas y la portada, cada juego de tu biblioteca lleva sus horas. ▶ = en marcha, ✓ = objetivo alcanzado.
- **El ícono del navegador:** muestra cuántos juegos están en marcha. Al hacer clic los ves, detienes uno suelto e inicias o detienes el tiempo de juego.
- **Cómo conseguirla:** Ajustes → Extensión del navegador → “Configurar la extensión” muestra los tres pasos. Funciona en Chrome, Edge, Brave, Opera, Vivaldi y Firefox. Aún no está en las tiendas de los navegadores, así que la cargas desde una carpeta; tras una actualización del programa se renueva sola. Firefox la olvida al cerrarse.
- **Privada:** solo habla con el programa de la misma PC, con su propia clave. No ve contraseñas ni tu sesión de Steam y no puede desbloquear logros. Si quieres, solo mira.
- **Tests:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Corregido – El Setup ya no se rinde por un programa que ya ha terminado
- **Los restos ya no detienen el Setup:** a veces Windows mantiene en su lista un programa terminado hasta el siguiente reinicio. El Setup intentaba cerrarlo, no podía y se detenía sin cambiar nada. Ahora nota que el programa terminó y continúa.
- **Un fallo parece un fallo:** la última página muestra una cruz, dice “Error” en lugar de “Listo” e indica el motivo y qué hacer.
- **Nombres de archivo más cortos:** las descargas ya no llevan “Python-Tkinter” en el nombre. Solo lo conservan los dos archivos de actualización, porque las versiones antiguas lo buscan. La página de la versión los muestra sin él.
- **Las instalaciones nuevas** van a la carpeta “Steam Idle Automation”. Las existentes se quedan donde están.
- **Tests:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Corregido – Una sola entrada en la barra de tareas y el menú Inicio de Windows
- **Sin restos en la configuración de la barra de tareas:** se eliminan entradas como “SteamIdleAutomation.exe.sia-old7”. Venían de las actualizaciones de la ventana antigua. Las entradas de otros programas no se tocan.
- **El ícono sigue activado:** si lo activaste en la configuración de la barra de tareas y Windows lo olvida, el programa lo vuelve a activar. Si lo desactivas, se queda desactivado. Nuevo ajuste: “Mantener el ícono activado en la configuración de la barra de tareas”.
- **Un solo acceso directo llamado “Steam Idle Automation”:** ya no aparece “Python/Tkinter” en el menú Inicio, el escritorio ni “Aplicaciones instaladas”. Las copias instaladas se renombran solas. Se desinstala desde “Aplicaciones instaladas”.
- **Tests:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Corregido – Modo autodestrucción en Mac
- **La memoria del Mac ya aparece:** la advertencia roja y el registro muestran también en Mac la memoria libre y total y la carga del procesador. Antes solo había un guion, y el límite “Freno de emergencia” nunca actuaba.
- **Tras un fallo:** la app reconoce también en Mac si se reinició todo el equipo o si solo se cerró la app.
- **Tests:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Añadido – Steam Replay en el resumen del año
- **Una sexta página, “Steam Replay”:** el resumen del año muestra también lo que contó Steam: horas, juegos, logros, días seguidos, horas por mes y los juegos más jugados, junto a lo que registró la app.
- **Nada estimado:** Steam cuenta del 1 de enero al 14 de diciembre en todos tus dispositivos, la app solo lo que inició en esta PC. La página lo indica. Si Steam no da números, explica por qué, y un botón abre el Replay en la página de Steam.
- **Nota sincera:** la lectura se probó con Replays públicos reales. Un Replay privado necesita tu sesión de Steam o tu clave Web API; eso solo se probó con un Steam simulado.
- **Tests:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Corregido – Títulos equivocados en los ajustes
- **Vuelven los nombres correctos:** “Celulares vinculados” se llamaba “Historial de precios” y “Inicio de sesión en Steam con el celular” se llamaba “Listas de juegos”, con la explicación equivocada. Dos partes de la app usaban el mismo nombre interno para textos distintos.
- **No volverá a pasar:** una prueba nueva encuentra los nombres internos usados dos veces.
- **Modo autodestrucción:** al cerrar la advertencia roja, su clave de inicio se descarta al instante. Hasta ahora seguía siendo válida hasta que la ventana se desvanecía.
- **Tests:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Añadido – Cambiar tarjetas repetidas con amigos
- **“Cambio de tarjetas” en el inventario:** el programa compara tus tarjetas repetidas con los inventarios públicos de tus amigos y muestra cambios una por una, siempre del mismo juego y tipo. Puedes añadir a otras personas con su enlace de intercambio.
- **Solo mira:** el programa nunca envía, acepta ni confirma una oferta. Muestra la lista exacta y abre la página de intercambio de Steam en el navegador; tú preparas la oferta, la envías y la confirmas. Hay un mensaje para el chat listo para copiar.
- **“Cambiar tarjetas” en los ajustes:** qué puede recibir cada uno, cuántas copias se quedan, tarjetas brillantes, insignias terminadas, límite de precio, juegos omitidos y la pausa entre dos inventarios. En una ventana estrecha el inventario muestra ahora una lista en lugar de pestañas cortadas.
- **Tests:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Corregido – Fallo raro al abrir o cerrar la ventana
- **La memoria se limpia siempre en el lugar correcto:** Desde la 2.2.8, con la ventana abierta solo limpia la memoria el hilo que la dibuja. Al iniciar y al cerrar aún podía hacerlo otro hilo y desmontar una ventana que no es suya. Ahora la regla vale desde la primera ventana hasta el final.
- **Por qué importa para las actualizaciones:** Mientras la versión antigua se cierra, da paso a la nueva. Un fallo en ese momento habría podido impedirlo.
- **Tests:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Añadido – Una lista de seguimiento con alarma de precio para el mercado de Steam
- **“Lista de seguimiento” en el inventario:** añade artículos con clic derecho, desde tu inventario o todo el mercado, o con el enlace de una página del mercado. Para cada uno eliges un precio deseado mínimo y máximo, un cambio en porcentaje, el periodo y un intervalo propio.
- **Solo avisa:** la alarma nunca compra ni vende nada y pregunta a Steam sin tu sesión. Avisa una vez, vuelve a estar lista cuando el precio retrocedió y llega a la PC y al celular. En las horas de silencio espera a que terminen.
- **“Alarma de precio” en los ajustes:** cada cuánto comprueba, qué precio cuenta, cuántas comprobaciones seguidas hacen falta, recordatorios, horas de silencio y la pausa entre dos preguntas. Si es demasiado para Steam, va más despacio por sí sola.
- **Tests:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Conjuntos de logros con objetivos
- **Pestaña “Conjuntos”:** Clic derecho en un juego → logros → “Conjuntos”. Cada actualización, DLC o clase que Steam trata como conjunto tiene su fila con una barra, lo que falta y lo que es inalcanzable.
- **Un objetivo por conjunto:** 50%, un número o 0 para no tocarlo. “Desbloquear hasta el objetivo” desbloquea justo esa cantidad, por defecto primero los más comunes.
- **El modo automático lo respeta:** Cuando todos los conjuntos llegan a su objetivo, el juego se marca y su lugar pasa al siguiente. Un objetivo nuevo lo vuelve a abrir.
- **También a mano:** Los logros de un DLC que falta y los archivados llevan un 🧩 y se omiten al desbloquear a mano, como ya hacía el modo automático.
- **Un resultado honesto:** Tras guardar, el programa vuelve a mirar y dice cuántos omitió, rechazó o revirtió Steam.
- **Tests:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Añadido – Partidas de juegos que no son de Steam, registro más seguro
- **Juegos que no son de Steam:** La pestaña de partidas guardadas encuentra ahora también las de juegos que añadiste tú a Steam y las de juegos en las carpetas que indiques. Los busca en la base de datos Ludusavi (unos 2,700 juegos que no están en Steam, más los que también existen en otros lugares).
- **Juegos propios:** Para todo lo que ninguna lista conoce, escribe un nombre y elige las carpetas o archivos. Copiar y restaurar funcionan como en cualquier otro juego. Se rechazan unidades enteras y carpetas como Documentos.
- **Registro restaurado con seguridad:** Antes de restaurar se copian ahora también las claves actuales del registro, y la pregunta muestra las claves. Solo se escriben las que la base de datos asigna a este juego; todo lo demás de una copia queda fuera. Si una parte de la copia está dañada, no se cambia nada.
- **Sin valores a medias:** Los juegos de Unity guardan algunos números de una forma poco común que las copias cortaban por la mitad. Ahora se conservan byte a byte. Opciones nuevas: claves de todos los usuarios, conservar valores más nuevos o restaurar con exactitud, límite de tamaño. Todavía no se incluyen las partidas en el registro de juegos que funcionan con Proton en Linux.
- **Tests:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Corregido – La ventana se quedaba parada aunque solo trabajaba el segundo plano
- **Free Packages:** La página leía una y otra vez la larga lista de paquetes de Steam en la propia ventana. Ahora ocurre en segundo plano y solo cuando Steam cambió la lista.
- **Inventario y estadísticas:** Los precios tras las comisiones se calculan una vez por precio en lugar de una vez por línea. Las estadísticas se cuentan al margen de la ventana.
- **Ningún juego perdido al actualizar:** Si Windows o un programa de limpieza había vaciado la carpeta temporal, algunos juegos no podían pasarse a la nueva versión. Ahora la carpeta simplemente se vuelve a crear.
- **El registro nombra al culpable:** Si la ventana no responde durante más de 1.5 segundos, el registro anota también qué otra parte del programa estaba ocupada.
- **Tests:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Corregido – “19 sin cargar” aunque todo estaba ahí
- **Bien contado:** Los paquetes del flujo en directo y los DLC gratuitos estaban en la lista, pero no en el número de *cargados*. La página pedía paquetes que ningún clic podía cargar. Ahora cuenta todo lo que está en la lista, y solo falta algo mientras la búsqueda de verdad no terminó.
- ***Cargar TODO* responde:** Mientras se añadían paquetes o el programa esperaba a Steam, un clic no mostraba nada. Ahora un breve mensaje indica el resultado.
- **Tests:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nuevo – Cada juego trae consigo sus DLC gratis
- **Primero el juego, justo detrás sus DLC:** cada vez que se añade un juego, el programa pregunta a Steam cuáles de sus DLC son gratis y los pone a continuación. El juego base ya está ahí, y “necesita el juego base” deja de pasarles.
- **Juegos que ya tienes:** se repasan en segundo plano, y otra vez a los 14 días. Lo encontrado aparece en la lista con su número de logros. Lo que cuesta dinero se descarta.
- **Gratis, pero solo desde Steam:** algunos DLC gratis no tienen paquete en la web y solo Steam puede añadirlos. Quedan entre los omitidos, un clic derecho los abre en Steam y, si quieres, el programa lo hace solo.
- **Tú decides:** nueve opciones en el nuevo cuadro *DLC gratis de tus juegos*: qué juegos, qué va primero, qué se añade sin iniciar, avisos y cada cuánto se vuelve a mirar.
- **Tests:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Corregido – Atascado en 244 de 1001: el resto pertenece a un DLC
- **La sesión sigue:** Steam no desbloquea los logros de un DLC que no está en tu cuenta, y aun así el programa llamaba a cada puerta. Ahora pregunta antes a Steam, los omite, marca el juego en cuanto lo demás está listo y cede su lugar al siguiente. También se omiten los logros archivados por el desarrollador.
- **“DLC que faltan”:** un botón sobre la lista de logros muestra cada DLC con su juego, el número de logros y el precio. Uno gratis se abre en Steam con un clic; el programa nunca compra ni añade nada por su cuenta.
- **Vuelve solo:** en cuanto el DLC está en la cuenta, 10 minutos después de abrirlo en Steam o tras 7 días, el juego vuelve a estar abierto. Todo se puede ajustar o apagar.
- **Sin pausa tras un rechazo:** si Steam rechaza un logro, el programa ya no espera antes del siguiente.
- **Tests:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Añadido – El historial de precios de todo el mercado
- **“Historial de precios de todo el mercado” (desactivado por defecto):** carga lo que costó cada uno de los cerca de 460,000 artículos desde que existe: los tuyos primero, despacio y sin tu sesión. Tarda entre seis y siete semanas de funcionamiento y ocupa medio gigabyte; el programa calcula ambas cosas antes de empezar. Sigue tras cada reinicio, se puede pausar y espera mientras se carga tu inventario o la lista del mercado. Alcance, orden, periodo, ritmo y tamaño se pueden ajustar.
- **“Con qué frecuencia actualizar”:** tus artículos (cada día) y todo el mercado (cada 7 días, antes 30) tienen ahora su propio intervalo, de cada día a cada año o solo a mano. Antes de cargar todo el mercado cada día, el programa avisa con cifras: unos 14 GB de descarga al mes.
- **Cargado una vez, continuado gratis:** después, cada actualización de la lista del mercado añade el precio nuevo. La vista del mercado tiene una columna de 30 días y un gráfico se abre sin volver a preguntar a Steam.
- **Tests:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Cambiado – Todos los ajustes de caché en un solo lugar
- **Todo en Ajustes → “Caché y catálogo de Steam”:** las opciones de inventario, historial, precios del mercado, paquetes de juegos, ProtonDB, duración, porcentajes de logros, familia, clasificaciones, pings e imágenes estaban repartidas por otras páginas y ventanas. Ahora están aquí, ordenadas por tema; todos tus valores se conservan.
- **Rápido de encontrar:** los botones de arriba saltan a cada tema. La búsqueda también encuentra el historial de tus objetos, y un resultado lleva directamente a su lugar.
- **El historial es más fácil de cargar:** junto a sus opciones hay botones para verlo, leer el inventario ahora y cargar el historial de precios. En los lugares antiguos queda un botón que lleva a los ajustes de caché.
- **Tests:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Corregido – Bloqueos al cargar el inventario
- **Sin más paradas:** con un inventario grande, la ventana podía quedarse parada varios segundos una y otra vez mientras se cargaban precios o historiales. En nuestra medición con 1137 líneas, la lista se llena ahora unas 14 veces más rápido, y no se calcula nada mientras hay otra página abierta.
- **El mercado de Steam dice por qué espera:** hace una pausa mientras tu inventario consulta a Steam, pero solo mostraba que preguntaba qué juegos tienen mercado. Ahora dice que está esperando y que no se pierde nada.
- **Sigue enseguida tras un reinicio:** continúa al momento en el punto guardado, sin volver a pedir la lista de juegos.
- **Tests:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Ajustes más claros:** “Volver a cargarlo todo automáticamente” se llama ahora “Actualizar automáticamente”, en el mercado de Steam y en los packs. En el mercado de Steam no se borra nada. La tarjeta del mercado dice además qué juego está leyendo: empieza por el propio Steam.
- **Tests:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Añadido – Un cuaderno de bitácora para el inventario
- **Cada objeto tiene un historial (desactivado por defecto):** una vez activado, cada lectura del inventario anota con fecha y hora qué es nuevo, qué ya no está, qué hay de más o de menos y qué es más caro o más barato. Si Steam no entrega el inventario de un juego, no cuenta como desaparecido. Lo anterior no se puede recuperar.
- **“Historial”:** una vista nueva enumera todos los cambios; “Qué había un día” muestra qué tenías cualquier día y cuánto valía entonces. Clic derecho en un objeto y “Cantidad y precio en el tiempo” muestra su gráfico, la lista y la exportación a CSV.
- **Tú eliges cuánto tiempo:** 3, 7, 14 o 30 días, 3 o 6 meses, 1 año, todo o un número de días propio; para todos los objetos o para uno solo. Con un tiempo más corto se pregunta antes de borrar entradas antiguas. El inventario se puede leer solo cada 24 horas para que no falte ningún día.
- **Los gráficos** de precios y valor ofrecen ahora también 3, 7 y 14 días y 6 meses.

### Corregido – Un cierre inesperado poco frecuente
- **Buscar un bloqueo podía provocar un cierre inesperado:** Desde la v2.3.9, el registro anota dónde se quedó atascada la ventana. Al mirarlo, una parte de la ventana a medio dibujar podía seguir viva demasiado tiempo y el programa podía cerrarse. Ahora solo lee.
- **Tests:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Corregido – La ventana esperaba a la caché
- **Registro de cambios sin pausa:** ya estaba en la caché, pero al abrirlo había que esperar a que otra parte del programa terminara de guardar una lista grande, lo que podía tardar segundos poco después del inicio. Ahora se lee al margen de la ventana.
- **Leer ya no espera a guardar:** vale para todas las listas de la caché, como precios, paquetes y biblioteca.
- **El registro dice dónde se atascó:** si la ventana no responde durante más de 1.5 segundos, el registro anota qué estaba haciendo.
- **Tests:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Añadido – El inventario lo recuerda todo
- **El contenido y los precios se quedan:** la página Inventario se abre al instante con lo último que sabía, incluso sin internet o sin sesión. Los precios viejos se ven en gris en vez de desaparecer. Nunca se vende según un precio viejo; antes se vuelve a preguntar a Steam.
- **“Historial de precios”:** el clic derecho en un artículo muestra su gráfico con las unidades vendidas; además hay una columna con la tendencia de 30 días y exportación a CSV. “Valor en el tiempo” muestra cuánto valía tu inventario día a día.
- **“Todo el mercado” (desactivado por defecto):** guarda unos 460,000 artículos con precio y ofertas en la caché y permite buscarlos. Pregunta despacio y sin tu sesión, recuerda por dónde iba y se puede pausar. Todos los límites se pueden ajustar.
- **Tests:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Corregido – Encontrado en el registro del día a día
- **Un archivo en uso ya no cuenta como dañado:** cuando un antivirus o un programa de sincronización retenía un momento un archivo de ajustes, el programa usaba la copia de seguridad más antigua. Ahora espera un poco y vuelve a leer el archivo.
- **Juegos que Steam rechaza:** sin licencia en tu cuenta fallaban como error en cada ejecución. Si Steam rechaza uno dos veces aunque está en línea, ahora se deja fuera un tiempo y se vuelve a preguntar más tarde.
- **Inventario y mercado:** si la Comunidad de Steam no reconoce tu sesión, la página del inventario muestra ahora el botón que te lleva a iniciarla. El programa tampoco espera ya hasta 20 segundos una y otra vez.
- **Ayudante de eventos:** tras el último juego de la lista da a Steam un momento para añadir el objeto de las rebajas antes de parar por ese día.
- **Tests:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Cambiado – Una sola ventana
- **La ventana clásica desaparece:** se dibujaba con Tkinter y daba tirones. Quien la usaba obtiene la nueva ventana (Qt) tras la actualización sin hacer nada; los ajustes y los juegos en marcha se conservan. Se puede volver con las versiones anteriores en la ventana de actualización o con la versión de despedida.
- **Ahora también en la ventana nueva:** un botón para la clave gratuita de IsThereAnyDeal, “32/32 lleno” arriba, un aviso si una clave API tiene una longitud incorrecta, un mensaje si falla el guardado y más líneas en el registro.
- **Fallo raro justo tras el inicio:** la memoria solo se limpia ya en el hilo que dibuja la ventana, nunca en mitad del dibujo. Era la causa más probable.
- **Tests:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Corregido – Búsqueda de packs
- **Los packs antiguos desaparecen:** Cuando el catálogo de packs se completaba por primera vez, la búsqueda podía seguir mostrando packs obsoletos. Ahora desaparecen enseguida.
- **Tests:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Corregido
- **Ajustes en la ventana nueva:** las opciones situadas debajo de un bloque *Avanzado* plegado desaparecían con él, por ejemplo la tabla de cachés. Vuelven a verse.

- **Tests:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Nuevo – Filtrar la lista de tiempo de juego
- **Pestañas sobre la lista de tiempo de juego:** *Todos*, *Pendientes*, *Hechos* y *Omitidos*, cada una con su número de juegos, igual que en Logros y Free Packages. En la ventana clásica y en la nueva.
- **Siempre en directo:** un juego que alcanza su objetivo pasa solo de *Pendientes* a *Hechos*. El orden elegido se mantiene, y el tiempo de juego y los logros recuerdan cada uno su propia pestaña.
- **Tests:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Nuevo – La iluminación de la PC con los colores de la ventana
- **Teclado, mouse, ventiladores y memoria participan:** muestran los mismos colores en movimiento que la luz giratoria de la ventana, al mismo ritmo. Un cometa lento se desliza de lámpara en lámpara en vez de saltar.
- **Dos caminos, nada que instalar:** mediante OpenRGB si ya lo usas (activa allí “SDK Server”); si no, mediante la iluminación dinámica de Windows, que solo funciona mientras la ventana está delante.
- **Vuelve la iluminación anterior:** al desactivarlo, al cerrar el programa y, tras un fallo, en el siguiente inicio. Los colores nunca se escriben en la memoria de los dispositivos.
- **Desactivado de fábrica, con muchas opciones:** efecto, colores, dirección, velocidad, brillo, una luz por todos los dispositivos o una vuelta completa en cada uno, solo mientras hay juegos en marcha y una casilla por dispositivo. En ambas ventanas.
- Experimental: aún no se ha probado con dispositivos RGB reales. Te funcione o no, cuéntanoslo en un reporte (issue) de GitHub.
- **Tests:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Mejorado – La nueva ventana va fluida
- **Diseños y páginas:** un diseño nuevo ya no congela la ventana. Lo que ves cambia al instante y el resto le sigue. Las páginas y los menús se abren sin animación lenta, y los grupos grandes de ajustes se construyen poco a poco.
- **Luz giratoria:** un cometa lento ahora se desliza de forma uniforme en lugar de avanzar a tirones.
- **Listas:** todos los juegos en marcha se ven en verde. Un clic en un espacio vacío quita la selección, y esta sigue en su juego cuando la lista se acorta o se alarga. Intro abre el juego seleccionado, el menú del juego avisa si falta una licencia y se confirma la copia de un AppID.
- **Tests:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Mejorado – Primero la ventana, después el resto
- **La ventana ya no se queda colgada tras el inicio:** la página de ajustes, invisible, se construía en cada inicio y bloqueaba la ventana mientras se leía la biblioteca. Ahora eso ocurre al abrir la página. En una prueba con una biblioteca de 8 segundos, el bloqueo más largo bajó de 8 segundos a medio segundo (Linux).
- **Uno tras otro:** primero van los juegos en marcha y el resumen. El inicio de sesión de Steam, el catálogo de Steam y la comprobación del perfil siguen uno a uno. La biblioteca tampoco espera ya hasta 20 segundos al navegador invisible que renueva la sesión. En los ajustes generales puedes elegir *Todo a la vez* y cambiar las pausas.
- **Corregido – un inicio justo antes de una actualización se perdía:** si presionabas Iniciar y el programa se reiniciaba para actualizarse mientras aún leía la biblioteca, la nueva versión no lo sabía. Ahora ella inicia los juegos. Tras una actualización, la biblioteca se lee una vez en lugar de dos.
- **Corregido: la ventana cerrada ahora termina de verdad:** en una PC, el programa de la ventana clásica se quedaba invisible tras cerrarlo y mantenía 2 GB reservados durante horas. Ahora termina justo después de guardar, como la ventana nueva.
- **Tests:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Mejorado – Una cuarta parte de la memoria
- **Mucha menos RAM:** con todo el catálogo de Steam (317,000 apps) la ventana ocupaba 1,393 MB, ahora 331 MB (medido en Linux).
- **Tú eliges:** en “Caché y catálogo de Steam” hay *Automático*, *Todo en la RAM* y *Solo la parte activa* (210 MB en la misma prueba). *Automático* lo guarda todo a partir de 24 GB de RAM instalada; el límite y el número de apps que quedan se pueden ajustar. Con *Solo la parte activa*, una búsqueda con filtros en la tienda tarda unos segundos.
- **Procesos de juego más ligeros:** el pequeño proceso de cada juego ya no carga los ajustes. Con 32 juegos a la vez se nota.
- **Tests:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Corregido
- **Ventana nueva y modo servidor:** al responder “Sí” para terminar un modo servidor en marcha solo se afirmaba que había terminado. Ahora termina de verdad.

## [2.0.1] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Corregido – Qt
- **La ventana nueva (Qt) se bloquea mucho menos:** el trabajo en segundo plano cede el paso mientras la ventana se dibuja.
- **Tests:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Nuevo – Resumen del año
- **El expediente laboral de tu PC:** el botón *Resumen del año* de la página de estadísticas abre un expediente con cinco hojas: Entradas y salidas, Turnos, Tareas, Méritos, Informe. Cada hoja se puede guardar como imagen.
- **Solo lo demostrado:** cuenta las sesiones registradas y las horas de desbloqueo de Steam, no estima nada e indica desde qué día hay datos. En el primer inicio lee sesiones anteriores del propio registro del programa. Con varias cuentas de Steam lo omite, porque el registro no dice de quién era cada sesión.
- **Seis opciones:** por ejemplo, el número de juegos de la lista, ocultar los nombres de los juegos o frases sobrias en lugar del guiño.
- **Tests:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Corregido – Lista de cachés
- Un clic en los nombres de etiquetas o de Workshop en la lista de cachés vuelve a mostrar para qué sirve la caché, en lugar de nada.
- **Tests:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Corregido – La ventana se queda en su monitor
- **Tras una actualización con la ventana minimizada:** una ventana pequeña podía abrirse después en el monitor principal. Ahora se coloca en su lugar antes de minimizarse.
- **Movida u oculta:** una ventana maximizada que se movió a otro monitor con Win + Mayús + flecha se abre allí la próxima vez, y una ventana oculta junto al reloj conserva su último lugar.
- **Tests:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Corregido – El tiempo de juego se cuenta una sola vez
- **Tras detener o pausar:** una sesión ya no se suma a horas que Steam ya ha actualizado. Antes, esos juegos se daban por terminados y se omitían en el siguiente inicio, hasta reiniciar el programa.
- **Tests:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Cambiado – Una ventana nueva ordenada y con zoom
- **Cada tarea tiene su propia entrada en el menú:** el tiempo de juego, los logros y *Paquetes gratis* están ahora uno junto a otro, ordenados bajo *Idle*, *Juegos* y *Resultados*. El menú muestra sus nombres y cuántos juegos están en marcha.
- **Cambiar de vista cambia de verdad:** tras presionar en los logros ya no se queda la lista antigua del tiempo de juego mientras el programa está ocupado. Los campos de búsqueda vuelven a estar sobre sus columnas.
- **Zoom:** agranda o reduce las listas con los botones junto a la búsqueda, Ctrl + rueda o Ctrl + y Ctrl − (70–250 %). También se puede agrandar toda la ventana (80–200 %, tras reiniciar).
- **Ajustes como en Windows:** compactos, centrados y ordenados en cinco áreas en lugar de estirados por toda la pantalla. Las actualizaciones tienen su propia página.
- **Tests:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nuevo – Números de fila en todas las listas de juegos
- **Números a la izquierda del todo:** las listas *Tiempo de juego* y *Logros* ahora cuentan sus filas, como ya hacía Free Packages: números sencillos que muestran en qué lugar de la lista estás al desplazarte. Vuelven a empezar en 1 tras cada nuevo orden, pestaña o búsqueda.
- **Solo orientación:** los números no ordenan nada; el orden sigue viniendo del menú. Un clic en “#” no cambia nada, y el campo de búsqueda inútil que había encima en Free Packages desapareció.
- **Se puede desactivar:** nueva opción en los ajustes de ambas ventanas, guardada como `row_numbers` en `config.json`.
- **Tests:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).

- **Tests:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Corregido – La ventana nueva es fluida y muestra sus listas
- **Los filtros vuelven a mostrar sus juegos:** *Pendientes*, *Terminados* y los demás filtros de logros quedaban vacíos al hacer clic. *Free Packages*, el gestor de almacenamiento y el mercado tenían el mismo fallo. Un cambio tarda ahora unas centésimas de segundo.
- **Desplazamiento rehecho:** un solo deslizamiento que sigue la rueda al instante y no dura más cuando el programa está ocupado. Los paneles táctiles y las ruedas libres también se deslizan. Las filas se dibujan una vez y luego solo se mueven.
- **Las imágenes ya están ahí:** las imágenes guardadas de toda la biblioteca se cargan en la memoria tras el inicio. Las que faltan se traen de Steam en segundo plano.
- **Tiempo de juego y logros cambian al instante,** y una respuesta lenta de Steam tras un juego fallido ya no frena la ventana.
- **Ajustable:** sensación del deslizamiento, filas dibujadas, lectura anticipada, descarga anticipada y memoria para imágenes (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` en `config.json`).
- **Tests:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Corregido – Ventanas pequeñas
- **Ventana nueva:** en una ventana estrecha las filas de botones continúan en una segunda línea, el panel de filtros se pliega y los nombres de los juegos siguen siendo legibles en vez de encogerse a tres letras.
- **Ventana clásica:** la línea de estado de abajo y los botones de la importación de SteamDB quedaban fuera de la imagen y vuelven a verse. Las filas de botones continúan en una segunda línea, y los filtros de *Free Packages* se pliegan en una línea en una ventana baja (un clic en el título los abre).
- **Línea de comandos y servidor:** los ajustes de familia y de objetivo cambiados también se tienen en cuenta mientras carga la biblioteca.
- **Tests:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Cambiado – Ventana nueva (Qt)
- **Fluida y moderna:** el programa se abre con una ventana nueva. Las listas se desplazan con suavidad y se detienen en filas completas, y se ve igual en Windows, macOS y Linux. Se trasladaron todas las páginas y opciones.
- **Diseños y luz giratoria:** diseños listos o tus propios colores, y una luz de color que recorre la ventana, las tarjetas o la tabla. Todo se puede ajustar y desactivar.
- **Sin overlay gráfico:** la ventana se dibuja sin Direct3D ni OpenGL, así que MSI Afterburner y RivaTuner no aparecen en ella.
- **La ventana clásica se queda por ahora:** *Ventana clásica*, abajo a la izquierda, reinicia el programa con ella; *Ventana nueva (Qt)* en sus ajustes te lleva de vuelta. Los juegos en marcha siguen activos.
- **Bueno saberlo:** la descarga es mayor porque incluye Qt. Donde la ventana nueva no puede abrirse (por ejemplo, macOS anterior a 14), se abre sola la clásica.
- **Corregido – tras una pausa:** cuando el programa se había pausado porque estabas jugando, otro dispositivo estaba en uso o lo pedía un horario, los juegos pausados terminaban justo después de reiniciarse y salían de la sesión. Ahora continúan.
- **Tests:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Corregido – Reinicio tras una actualización
- **La ventana se puede usar enseguida:** el catálogo de la tienda y la lista de precios se leen en segundo plano. Antes, el programa podía mostrar “no responde” unos diez segundos tras el inicio.
- **Los juegos en marcha ya no aparecen como detenidos:** hasta que la nueva versión los asume, el programa lo indica. *Iniciar* queda bloqueado mientras tanto, para que ningún juego se ejecute dos veces.
- **Monitor correcto:** una ventana maximizada se abre en el monitor donde estaba, no en el principal.
- **Tests:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Añadido – Línea de comandos y modo servidor
- **Escribir en vez de hacer clic:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` y más controlan el programa en marcha, con `--json` y códigos de salida para scripts.
- **Modo servidor:** `steam-idle serve` funciona sin ninguna ventana, con los mismos ajustes, horarios, pausas, control remoto y acceso de IA. Espera a Steam, se pausa cuando Steam no está y termina limpiamente.
- **Imagen de Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` con Steam y una ventana de navegador para iniciar sesión. La sesión la inicias tú. Iniciar sesión y acumular tiempo en el contenedor aún no se ha probado con una cuenta real.
- **Ajustable:** nuevo grupo *Línea de comandos y modo servidor* (`cli_*`, `server_*` en `config.json`). Los logros exigen `--yes` cada vez.
- **Tests:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Corregido – La rueda del mouse desplazaba dos ventanas a la vez
- **Solo se desplaza la ventana bajo el mouse:** con la pestaña *Ajustes* abierta, girar la rueda en una segunda ventana (partidas guardadas, logros, listas, cualquier diálogo) también desplazaba la página de ajustes de detrás. La página escuchaba cada evento de rueda de todo el programa. Ahora solo se desplaza cuando el mouse está sobre ella; un cuadro de texto o una lista de la página que aún puede desplazarse se queda con la rueda, y una lista desplegable o un campo numérico ya no mueven la página al cambiar su valor.
- **Tests:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Corregido – La ventana se congelaba en “Buscar actualización”
- **Ya no se congela:** cuando Windows no deja al programa escribir en su propia carpeta (normalmente una instalación para todos los usuarios en Archivos de programa), *Buscar actualización* – y la comprobación automática cada 6 horas – congelaba toda la ventana en cuanto encontraba una versión nueva. Los juegos seguían en segundo plano hasta cerrar el programa. La causa era la prueba de escritura del actualizador integrado: Windows responde “acceso denegado” y la función de archivos temporales de Python lo entiende como “nombre ocupado” y prueba el siguiente nombre, hasta unos dos mil millones de veces. Ahora la prueba escribe un único archivo de prueba y responde al instante.
- **Importante para 1.3.8–1.4.3:** instala 1.4.4 una vez con el `…-Windows-Setup.exe` de la página de versiones; la ventana de actualización de la versión antigua se volvería a congelar.
- **Tests:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Añadido – El programa habla 17 idiomas
- **15 idiomas nuevos:** francés, español, italiano, portugués (Brasil), neerlandés, polaco, ruso, ucraniano, turco, japonés, chino (simplificado), chino (tradicional), coreano, árabe e hindi se suman al inglés y al alemán: los unos 1,530 textos del programa, con los mismos marcadores (una prueba revisa cada uno).
- **Sigue el idioma del sistema:** *Ajustes → Idioma* empieza en *Auto / System* (recomendado). El programa usa entonces el idioma de pantalla de Windows (en macOS/Linux la configuración regional del sistema) y vuelve al inglés si ese idioma no es uno de los 17. También se puede elegir cualquier idioma a mano; `config.json` lo guarda como `language` (vacío = automático). Un cambio se aplica tras reiniciar, y el programa lo avisa.
- **Números y textos de Steam a juego:** los idiomas que escriben 1,5 usan coma decimal, y las páginas de Steam y los nombres de logros se piden en el idioma elegido (el hindi usa inglés, porque Steam no tiene hindi).
- El árabe se muestra de izquierda a derecha, porque Tkinter no tiene diseño de derecha a izquierda. El programa Flutter sigue hablando inglés y alemán.
- **Tests:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Sin cambios propios – ver el [registro común](CHANGELOG.md).
- **Tests:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Añadido – Guardar en caché todo el catálogo de Steam, cachés en su propia carpeta
- **Catálogo completo de Steam (opcional, desactivado por defecto):** *Ajustes → Guardar en caché todo el catálogo de Steam* carga la lista de aplicaciones y el número de logros de **todas las aplicaciones de Steam** (clave Web API + SteamID64) y hace la comprobación del perfil de Steam (“Steam is learning about this game”) para cada juego con logros – primero tus propios juegos. Así un juego nuevo ya es conocido cuando llega. Guardado, ordenado de 0 a ∞, en `steam_catalog.json`.
- **Actualizar o reconstruir:** *Actualizar catálogo* solo pregunta por aplicaciones nuevas o modificadas (también automáticamente una vez al día); *Reconstruir catálogo …* borra, tras confirmar, `steam_catalog.json` y `profile_features_cache.json` y empieza de cero. La primera comprobación completa del perfil tarda unos dos días en segundo plano (una página de la tienda cada 2.5 segundos); después solo se añaden juegos nuevos.
- **Free Packages** reutiliza el número de logros del catálogo y ya no se lo pide a Steam.
- **Carpeta de caché:** todas las cachés están ahora en su propia carpeta, separadas de los ajustes y del progreso – por defecto `<carpeta de datos>\cache`, se puede elegir cualquier otra en los ajustes. Las cachés existentes se mueven allí una vez, nada se sobrescribe ni se vuelve a cargar; las actualizaciones nunca las tocan. Ambos programas usan la misma carpeta (clave `cache_dir` de `config.json`).
- **Tests:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Añadido – Descargas nativas de Windows ARM64
- **Windows ARM64:** nuevas descargas para laptops ARM (p. ej. Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. La ventana se ejecuta como código ARM64 nativo en lugar de en la emulación x64 de Windows.
- **La parte de Steam sigue en x64:** Valve solo distribuye la biblioteca de Steam (`steam_api64.dll`) para x64 y un programa ARM64 no puede cargarla. Por eso el pequeño worker por juego sigue en x64 y corre en la emulación de Windows, igual que el propio Steam en laptops ARM. Viene dentro de la descarga ARM64 como `steam_worker_x64.exe`.
- **Las actualizaciones siguen en ARM64:** la versión ARM64 solo se actualiza con archivos ARM64; la versión x64 nunca los elige.
- **Tests:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), La CI compila ambos programas en una máquina Windows ARM64 real

## [1.1.7] – 2026-12-20

### Cambiado – Cada archivo JSON es legible y está ordenado
- **Ordenado de la A a la Z y de 0 a infinito:** cada archivo de datos que escribe el programa (ajustes, listas de juegos terminados, comprobación del perfil de Steam, cachés de la tienda, precios …) ahora muestra sus entradas en orden de lectura: nombres alfabéticamente, AppID por valor (9 antes de 10 antes de 100). Un juego recién comprobado se coloca en su lugar en lugar de añadirse al final.
- **Legible en todas partes:** todos los archivos JSON usan ahora el formato legible con una entrada por línea; ninguno es ya una línea interminable. El archivo de registro no cambia.
- **El orden con significado se mantiene:** las listas cuyo orden importa (reglas de colecciones, orden de búsqueda, historiales) lo conservan. Las listas de AppID (lista de exclusión, AppID adicionales, excepciones de pausa) se guardan ordenadas.
- **Igual en ambas aplicaciones:** Python y Flutter escriben exactamente el mismo archivo. Los archivos existentes se ordenan la próxima vez que se guardan.
- **Tests:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extended

## [1.1.6] – 2026-12-20

### Añadido – Cada versión tiene un paquete
- **Paquetes para cada versión:** el flujo *Record a deployment* ahora también comprueba que la versión tenga su paquete en ghcr.io. Si falta, lo construye una vez desde la etiqueta de esa versión y lo publica. Solo faltaba el de 0.0.3; todas las demás versiones ya tenían uno.
- **Despliegues para cada versión:** las 111 versiones, de 0.0.3 a 1.1.4, quedan registradas como despliegues de GitHub con enlace a su página de versión.
- **Tests:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Cambiado – Los .exe de Windows ya no parecen malware para Microsoft Defender
- **Bootloader propio:** el aprendizaje automático de Microsoft Defender tomó el Portable de v1.1.4 por un “troyano”, una falsa alarma. La causa es el bootloader de PyInstaller ya hecho (el pequeño desempaquetador al inicio del .exe), que miles de programas maliciosos comparten byte a byte. Cada versión compila ahora su propio bootloader desde el código fuente, y una comprobación detiene la publicación si vuelve el original.
- **Detalles del archivo:** cada .exe de Windows indica ahora editor (Rheinwolf), producto, versión y copyright (clic derecho → *Propiedades* → *Detalles*).
- **FAQ:** qué hacer cuando Defender u otro antivirus avisa del programa.
- **Tests:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Añadido – Hoja de ruta completa, cada versión se convierte en un despliegue
- **Hoja de ruta completa otra vez:** la hoja de ruta del README (inglés y las 16 traducciones) vuelve a listar cada versión publicada, de 0.0.2 a 1.1.4. Una prueba nueva asegura que ninguna versión salga sin su fila.
- **Despliegues:** cada versión terminada se registra ahora como despliegue de GitHub (entorno *release*) con enlace a su página de versión, solo cuando todos los archivos están subidos. Las versiones antiguas se pueden registrar con el nuevo flujo *Record a deployment*.
- **Tests:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Añadido – Comprobación del perfil de Steam: explicada en los ajustes + empezar de nuevo
- **Los ajustes muestran la comprobación:** bajo *Como el perfil de Steam*, una línea en vivo indica cuánto lleva (p. ej. *1,514 de 2,600 juegos comprobados – en marcha, como mucho unos 45 min*; al terminar: cuántos cuentan, cuántos deja fuera Steam y cuántos no tienen página en la tienda), con una explicación sencilla de por qué el número empieza como estimación y se vuelve exacto juego a juego.
- **Empezar la comprobación de nuevo …** (pregunta antes) borra por completo `profile_features_cache.json`, con su copia de seguridad, y vuelve a comprobar todos los juegos – para cuando el número parece incorrecto o la comprobación se detuvo con errores. Una comprobación aún en marcha se detiene y no puede volver a escribir el archivo antiguo.
- **Corregido – número del perfil de Steam demasiado alto:** los atajos “más de 100 logros” y “tarjetas de Steam” se tomaban como “cuenta para el perfil”, algo falso en juegos antiguos (“18+”: 5,000 logros, “Deuterium Wars”: tarjetas, ambos excluidos por Steam). Ahora se lee la página de la tienda de cada juego; las cachés antiguas olvidan una vez sus respuestas “cuenta” y las vuelven a comprobar.
- **Tests:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Añadido – Seguir junto al reloj + memoria de la ventana
- **Qué hace la X:** *Ajustes → Extras → Botón X de la ventana*: preguntar siempre, seguir junto al reloj o salir. La pregunta tiene *Recordar mi elección*.
- **Ícono junto al reloj (área de notificación):** clic izquierdo = pequeño resumen con los colores de la app (Tiempo de juego, Logros, Free Packages con estado, barra de progreso, cifras y tiempo restante), doble clic = abrir ventana, clic derecho = menú con el estado, *Abrir ventana*, iniciar/detener Tiempo de juego y Logros, *Salir*. La información sobre herramientas muestra un resumen. Opcional: el botón Minimizar también la oculta allí. Habla directamente con Windows, sin paquetes extra.
- **Memoria de la ventana:** monitor, posición, tamaño y maximizada/pantalla completa (**F11**) vuelven en el próximo inicio. Si ese monitor ya no está, se abre en el monitor principal en lugar de fuera de la pantalla.
- **Inicio automático *minimizado*** va junto al reloj cuando se usa el ícono.
- **Tests:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Corregido – *Conectar Claude Desktop* con versiones nuevas de Claude Desktop
- **De nuevo el archivo correcto:** las versiones nuevas de Claude Desktop movieron sus datos a `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. El botón seguía escribiendo en la carpeta antigua, donde solo queda una nota de “mudanza”, así que Claude nunca veía el programa. Ahora encuentra la carpeta nueva (directamente o a través de la nota) y escribe allí; tras la mudanza no toca las carpetas antiguas.
- **“Conectado” dice la verdad:** una entrada antigua en una carpeta que Claude ya no lee ya no cuenta como conectada.
- 🔒 Solo archivos llamados `claude_desktop_config.json`, en una carpeta `Claude` o en una carpeta `claude_<id>` directamente dentro de `Claude-Data`. De la nota solo se toma el nombre de la carpeta, nunca una ruta.
- **Tests:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Añadido – Asistentes de IA (MCP)
- **Asistentes de IA (MCP):** El programa habla **MCP** (Model Context Protocol), el estándar abierto que entienden Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio y muchos más. Una sola interfaz para todas las IA – ninguna necesita la suya propia.
- *Ajustes → Asistentes de IA (MCP) → Permitir asistentes de IA.* Presiona **Conectar Claude Desktop** – o **Otras apps de IA…**, elige tu app y copia el texto que aparece.
- **Siempre (solo lectura):** estado de los tres modos con tiempo restante · buscar en las listas grandes (miles de juegos) por nombre, estado, progreso, horas o logros pendientes · estadísticas de una lista · encontrar un juego en todas partes · el registro (secretos filtrados) · eventos (ciclo terminado, objetivo alcanzado, paquetes añadidos) · este manual en 17 idiomas.
- **Solo con *Permitir control*:** iniciar/detener Tiempo de juego, Logros y Free Packages · recargar la biblioteca · juegos a la vez · iniciar/detener un juego. Los logros necesitan además tu *sí* en el chat: la IA debe preguntar antes.
- 🔒 Escucha **solo en 127.0.0.1** – nada de tu red ni de Internet puede alcanzarlo. Necesita su **propia clave** (no el código del celular). 10 claves erróneas lo bloquean un minuto. *Nueva clave* desconecta las apps que usan la URL; las conectadas con `--mcp` leen la clave solas. Nunca entrega la clave de la Steam Web API, las cookies de sesión, el código del celular ni su secreto. Las líneas del registro se filtran.
- **Tests:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Añadido – Recuento de logros como el perfil de Steam
- **Dos recuentos, cada uno se puede activar o desactivar:** *Toda la biblioteca* suma cada logro de cada juego que posees (como antes). *Como el perfil de Steam* deja fuera los juegos cuya página de la tienda dice “Steam is learning about this game”: Steam no los cuenta en las cifras de logros y juegos completados del perfil, por eso el perfil mostraba menos. Ambos interruptores están en Ajustes junto a *Desbloqueo natural*; *¿Por qué dos números?* lo explica en detalle.
- **Cómo lo averigua la aplicación:** más de 100 logros o tarjetas de Steam siempre cuentan; si no, se lee la página de la tienda una vez (una página cada 2 segundos, para que Steam nunca bloquee) y se recuerda en `profile_features_cache.json` (compartido por ambos programas).
- **Tests:** 9 tests nuevos (`test_profile_features.py`), 579 en total.

## [1.0.8] – 2026-12-20

### Añadido – Objetivo combinado: juegos de pago por precio, el resto por tiempo de juego
- **Nuevo modo de objetivo *Combinado*:** los juegos con precio se ejecutan hasta su objetivo de precio por hora (por ejemplo 0.00 €/h); los juegos gratuitos, licencias gratuitas, aplicaciones, herramientas y juegos sin precio, hasta el tiempo de juego objetivo fijo – ambos en una sola pasada.
- **Inicio seguro:** mientras se cargan los precios no empieza nada; con un tiempo objetivo de 0 solo se ejecutan los juegos con precio.
- **Cambiar el objetivo durante una ejecución:** pasar entre tiempo fijo, sin fin, precio por hora y combinado (o cambiar las horas o el objetivo €/h) mientras Playtime se ejecuta ahora pide confirmación. Tras un sí, la cola se reconstruye y los juegos en curso cuyo tiempo restante cambia se reinician al momento con el nuevo tiempo restante – el tiempo ya jugado cuenta.
- **Tests:** 6 tests nuevos (`test_price_target.py`, `test_live_retarget.py`), 570 en total.

## [1.0.7] – 2026-12-20

### Añadido – Tiempo restante total para los tres modos
- **Una sola hora de fin para todo:** Una nueva franja *Tiempo restante total (todos los modos)* arriba en el resumen te dice cuánto falta hasta que Free Packages lo haya reclamado todo, todos los logros estén desbloqueados y cada juego haya alcanzado sus horas objetivo. Los modos funcionan a la vez, así que no es la suma de los tres ETA, sino el momento en que termina el modo más lento: el *cuello de botella*, indicado junto a la fecha.
- **Calculado en paralelo:** los juegos reclamados llegan a la velocidad medida de Free Packages, un juego con logros primero se desbloquea y luego se idlea, Logros y Tiempo de juego mantienen sus propios límites y comparten los 32 puestos de Steam. Tu ritmo diario convierte el tiempo de ejecución en una fecha real. Si no hay nada en marcha, muestra una vista previa de los pasos de Free Packages marcados. Pasa el mouse por encima para ver el cálculo paso a paso.
- **Tests:** 13 tests nuevos (`test_total_eta.py`, casos compartidos con el programa Flutter), 564 en total.

## [1.0.6] – 2026-12-20

### Cambiado – la página de Ajustes aprovecha el ancho de las pantallas grandes
- **Hasta tres columnas:** en una ventana ancha (desde unos 2100 px, p. ej. una pantalla de 32" a pantalla completa) la pestaña Ajustes muestra sus grupos en tres columnas, desde unos 1300 px en dos y por debajo en una, como antes. La columna de cada grupo es fija, así nada salta de lugar.
- **Las filas se parten en vez de cortarse:** las filas de botones y campos que ya no caben en una columna más estrecha continúan en la línea siguiente, y los textos de ayuda largos se ajustan al ancho de la columna.
- **Tests:** 3 tests nuevos (`test_settings_layout.py`), 551 en total.

## [1.0.5] – 2026-12-19

### Corregido – “sesión caducada” aunque habías iniciado sesión
- **Se acabó el falso “sesión caducada”:** tras unos 30 paquetes en pocos minutos, Steam respondía a los siguientes enviándolos a su página de inicio de sesión, aunque la sesión estaba bien (la comprobación decía *conectado* cada vez). La app lo tomaba por una sesión caducada, la renovaba una y otra vez y al final pedía cookies nuevas. Ahora comprueba la sesión: conectado pero enviado a la página de inicio = límite de activaciones de Steam, así que empieza la espera normal y la sesión no se toca.

### Cambiado – Free Packages solo añade paquetes
- **Se acabó la pipeline automática:** *Iniciar* en Free Packages ahora solo añade paquetes, con la espera (cooldown) y, si está activado, el bucle continuo que trae los siguientes paquetes tras la espera. Los interruptores *Recargar biblioteca*, *Desbloquear logros* y *Acumular tiempo de juego* desaparecen: Logros y Tiempo de juego se inician en sus propias pestañas y Free Packages ya no se encarga de ellos. Los ajustes antiguos se desactivan solos.
- **Tests:** 7 tests nuevos (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 en total.

## [1.0.4] – 2026-12-19

### Corregido – Cada release contiene exactamente su propia versión
- **La release construye el commit correcto:** cada paso de compilación de una release obtiene ahora exactamente el commit que la inició. Antes tomaba aquello a lo que apuntaba `main` al empezar, así que una pull request fusionada durante una compilación podía acabar con el número de versión anterior, o se saltaba una versión (v1.0.0 se quedó así sin descargas).
- **Tests:** 3 tests nuevos (`test_release_workflow.py`), 541 en total.

## [1.0.3] – 2026-12-19

### Corregido – los paquetes se añaden en el orden que muestra la lista
- **Primero lo que se ve arriba:** con *búsqueda en la tienda: más recientes* y la lista ordenada por logros, la app tomaba los títulos más nuevos (a menudo sin número de logros conocido, es decir, muy abajo en la lista) mientras la parte superior no se movía. Ahora toma los paquetes exactamente en el orden de la lista: el primer título se comprueba, se añade y sale de *Pendientes*, y el siguiente sube.
- **Tests:** 3 tests nuevos (`test_claim_follows_view.py`), 538 en total.

## [1.0.2] – 2026-12-19

### Corregido – Guardado a prueba de fallos, ambos programas a la vez
- **Se acabaron los archivos perdidos o a medio escribir:** cada archivo de datos (ajustes, juegos terminados, historial de paquetes gratis, cachés, certificado del control a distancia …) se escribe en un archivo temporal con nombre único, se comprueba y solo entonces se reemplaza. Un fallo, un corte de luz o un disco lleno conservan la versión anterior.
- **Reparación automática:** la última versión buena queda como `<archivo>.bak`. Un archivo dañado se restaura al iniciar, el dañado se guarda como `<archivo>.corrupt` y el programa te avisa.
- **Python y Flutter a la vez:** al guardar solo se escriben los ajustes cambiados y se conserva lo que el otro programa cambió mientras tanto (mismo ajuste: gana el guardado posterior); las listas de juegos terminados se combinan.
- **Los guardados fallidos se muestran:** un disco lleno o la falta de permisos de escritura dan ahora un mensaje claro en lugar de fallar en silencio.
- **Más secretos ocultos en el registro:** el token y el código de emparejamiento del control a distancia y la clave de IsThereAnyDeal también se enmascaran.
- **Release solo con pruebas en verde:** una release solo se construye cuando todas las pruebas de Python y Flutter pasaron.
- **Documentación:** introducción, banner y títulos del README corregidos en los 17 idiomas; la página wiki *Datos y privacidad* explica el guardado seguro.
- **Tests:** 35 pruebas nuevas (guardado seguro, compatibilidad de los ajustes con el programa Flutter mediante datos de prueba compartidos, textos de la interfaz, AppIds del Setup), 535 en total.

## [1.0.1] – 2026-12-19

### Cambiado – Design Alpha: lista de archivos copiados en lugar de la animación
- **Setup Design Alpha – lista de archivos en vivo:** en la página de instalación, el Setup Design Alpha muestra ahora cada archivo que acaba de copiar, en una lista que se desplaza sola, con un contador (*123 archivos copiados*). El cometa giratorio desapareció. El Setup normal no cambia.
- **Tests:** tests del Setup actualizados, 500 en total.

## [1.0.0] – 2026-12-19

### Corregido – El acceso anticipado no se reconocía, un cooldown falso
- **El acceso anticipado se reconoce:** la 0.9.8 aún escribía “sin SubID gratuito” para Idle Medieval Tavern. El motivo: cada página de la tienda de Steam lleva una regla de estilo que menciona la caja de compra, aunque la página no tenga ninguna, y la comprobación la tomaba por una. Ahora solo cuenta una caja de compra real, así que la lista dice *Acceso anticipado sin opción de compra – ya no se vende a jugadores nuevos*. Cuando `/api/appdetails` no sabe nada de una app (juegos retirados), también se lee la propia página de la tienda en vez de “sin página de tienda para tu cuenta”.
- **Playtests cerrados:** Gridiron, NightSpawn y páginas parecidas solo ofrecen *Solicitar acceso* – la lista dice ahora *playtest cerrado – solo mediante “Solicitar acceso” en la página de la tienda*.
- **Steam decide el límite, no nuestro contador:** el contador propio (unos 30 cada 90 minutos) solo estima el límite de Steam; añadir a mano y la otra app pueden adelantarlo (mostraba 32/30 mientras añadir a mano seguía funcionando). Cuando dice “lleno”, el siguiente paquete se intenta igualmente: si Steam lo acepta, Steam decide desde entonces hasta que informe del límite él mismo; solo entonces empieza el cooldown.
- **Tests:** 8 tests nuevos (`test_store_page_reason_real.py`), 500 en total.

## [0.9.9] – 2026-12-19

### Cambiado – Setup más listo, nuevo aspecto opcional
- **Primero se cierra el programa en marcha:** antes de instalar, el Setup de Windows comprueba si el programa se está ejecutando desde su carpeta de instalación y pregunta si debe cerrarlo. Primero lo cierra con suavidad (como al presionar la X, para que el idle se detenga limpiamente) y a la fuerza si sigue abierto tras 6 segundos. Las copias Portable en otros lugares siguen funcionando.
- **Acceso directo del escritorio al actualizar:** una actualización muestra ahora la casilla *Conservar el acceso directo del escritorio*, marcada si el acceso directo está en tu escritorio. Desmárcala y se elimina. El Setup combinado hace lo mismo para ambos programas.
- **Design Alpha:** un Setup adicional `…-Setup-Design-Alpha.exe` con un nuevo aspecto oscuro (imagen de fondo, página de bienvenida, fundido, animación durante la instalación). Instala exactamente el mismo programa.
- **Tests:** 5 tests nuevos del Setup (`test_combo_installer.py`), 492 en total; la prueba en seco de Windows también comprueba el cierre y el acceso directo.

## [0.9.8] – 2026-12-19

### Cambiado – Un motivo claro para cada título sin licencia gratuita
- **Motivos claros en vez de “sin SubID gratuito”:** cuando una página de la tienda no ofrece nada que añadir, la lista dice ahora por qué: *cuesta dinero (17.49€, -75%)* en juegos solo rebajados o con fin de semana gratis, *Acceso anticipado sin opción de compra – ya no se vende a jugadores nuevos*, *retirado de la venta*, *aún no publicado (próximamente)*, *free-to-play solo a través del cliente de Steam* o *sin opción de compra en la página – retirado o no vendido en tu región*. Los títulos de pago van al grupo *cuesta dinero* y se revisan de nuevo tras una semana. Las entradas omitidas antes conservan su texto antiguo hasta que uses *Reintentar omitidos*.
- **Tests:** 10 tests nuevos (`test_no_free_sub_reason.py`), 487 en total.

## [0.9.7] – 2026-12-19

### Corregido – Contadores durante la búsqueda, ventanas en el monitor correcto
- **Contadores durante la búsqueda:** *Cargados / Total* muestra el total de Steam con un *~* hasta que se cargan todas las páginas (Steam solo lo estima), y *abiertos* cuenta solo los títulos ya cargados – el mismo número que la pestaña *Abiertos*, p. ej. *10,530 abiertos · ~13,104 aún sin cargar*. Antes, los títulos aún sin cargar contaban como abiertos (23,634 en vez de 10,530). La línea de progreso dice *Cargados: 11,600 / ~24,704*.
- **Las ventanas se abren en el monitor correcto:** las ventanas adicionales (diálogo Recargar, historial, limpieza de licencias …) y los mensajes se abren centrados sobre la ventana del programa, en el mismo monitor. Antes, Windows las ponía arriba a la izquierda del monitor principal – con el programa a pantalla completa en un segundo monitor parecía un fallo.
- **Tests:** 8 tests nuevos (`test_dialog_place_and_counts.py`), 477 en total.

## [0.9.6] – 2026-12-19

### Cambiado – Reintentar logros protegidos
- **Botón movido:** *Reintentar protegidos* ya no está entre las pestañas de Logros como si fuera otra pestaña. Solo aparece en la pestaña *Revisado – protegido*, separado y sin número: *🔁 Reintentar ▾* abre un menú con *Todos los títulos protegidos (n)*. Un solo título vuelve a *Abiertos* con clic derecho › *🔁 Reintentar este título protegido*.
- **Tests:** 4 tests nuevos (`test_retry_protected_menu.py`), 469 en total.

## [0.9.5] – 2026-12-19

### Cambiado – La caché de Free Packages es legible
- **Archivos de caché legibles:** `free_cache.json` (búsqueda de Free Packages) y `appdetails_cache.json` (precios, juegos base) ahora se guardan como una lista ordenada: con sangría, una entrada por línea, en lugar de una línea interminable. Puedes abrirlos en cualquier editor de texto y desplazarte hacia abajo. Los archivos existentes se vuelven legibles la próxima vez que se guarden (cualquier búsqueda o *🔄 Recargar*). El programa lee ambos formatos.
- **Tests:** 3 tests nuevos (`test_readable_json.py`), 465 en total.

## [0.9.4] – 2026-12-19

### Añadido – Reintentar logros protegidos, recarga real de Free Packages, resaltado
- **Reintentar protegidos:** las pestañas de Logros tienen un botón nuevo *🔁 Reintentar protegidos (n)*, como *Reintentar omitidos* en Free Packages. Devuelve cada título de *Revisado – protegido* a *Abiertos*, y la siguiente pasada de Logros lo revisa otra vez con la lista actual de Steam. Los logros que Steam marca como protegidos (solo servidor) siguen sin poder desbloquearse con ninguna herramienta – reintentar ayuda si un juego se actualizó o algo falló antes.
- **🔄 Recargar empieza de verdad desde cero:** un pequeño diálogo pregunta qué borrar: caché de búsqueda (lista, total, número de logros), caché de detalles de la app (precios, juegos base), omitidos automáticos (cuesta dinero, falta el juego base, sin paquete gratis …) y, si quieres, tus propios omitidos. La elección se recuerda. Los títulos ya añadidos siempre se quedan. Los contadores empiezan en 0 y vuelven a crecer mientras se recorre toda la Store. *⚡ Cargar TODO*, en cambio, lo conserva todo y solo continúa donde se quedó la última búsqueda.
- **El resaltado desaparece:** un clic fuera de una lista (encima, en un botón, en otra lista) o en una zona vacía de la lista ahora quita la fila resaltada. Elegir una entrada del menú del clic derecho la conserva.
- **Los errores de actualización vuelven a mostrarse:** si falla la descarga de una actualización, la ventana muestra el mensaje de error en lugar de fallar en silencio.
- **Tests:** 12 tests nuevos (`test_retry_protected_reload.py`), 462 en total.

## [0.9.3] – 2026-12-19

### Corregido – Free Packages: juegos base gratuitos, juegos de pago, botón Reintentar
- **Primero el juego base gratuito:** cuando un DLC necesita un juego base que es gratuito (free-to-play o regalo al -100 %), el programa añade primero el juego base y luego el DLC, en vez de omitir el DLC para siempre. Algunos free-to-play (p. ej. *Simutrans*) solo se añaden desde el cliente de Steam – entonces el DLC lo indica, y clic derecho › *Añadir juego base en Steam (cliente)* abre la ventana de instalación de Steam (ciérrala, el juego queda en la biblioteca).
- **Lo omitido vuelve solo:** los DLC que esperan un juego base vuelven a *Abiertos* en cuanto tienes el juego base.
- **Ya no se intentan juegos de pago:** la búsqueda “gratis” de Steam también muestra juegos en fin de semana gratuito o prueba (p. ej. *Battlefield 6* por 17.49 €). Ahora se omiten como *Cuesta dinero* antes de buscar siquiera una licencia.
- **Botón Reintentar arreglado:** *Reintentar omitidos ▾* abre un menú: todos los paquetes omitidos (salvo los ya tuyos y los omitidos a mano) o un tipo de motivo, cada uno con su cantidad. Antes solo recuperaba los “rechazados” y parecía no hacer nada. Los de “cuesta dinero” se revisan de nuevo tras una semana.
- **Tests:** 13 tests nuevos (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Corregido – DLC y mods sin su juego base
- **El juego base se detecta bien:** ahora también se comprueban los mods de la comunidad (p. ej. *Turok 2: Rok Match*); los datos de la tienda de Steam no indican juego base para ellos, así que el programa lo lee de la página de la tienda. Si el servicio app-details de Steam está saturado (unas 200 consultas cada 5 minutos), se consulta la página de la tienda: un DLC ya no se cuela.
- **Un HTTP 500 vacío ya no es un “posible cooldown”:** Steam rechaza un DLC sin juego base con un HTTP 500 vacío. El programa comprueba entonces la tienda al instante; si falta el juego base, el paquete se omite para siempre (*needs the base game … – Steam refused the claim*) y no cuenta para la sospecha de cooldown. Si Steam envía su propia frase, se muestra palabra por palabra.
- **Omitido sigue omitido:** los paquetes guardados como omitidos ya no reaparecen arriba en la pestaña *Abiertos* con una vieja etiqueta *Error* tras *Reintentar todos los rechazados*. Reclamar un solo paquete a mano usa las mismas comprobaciones.
- **Tests:** 13 tests nuevos (`test_dlc_base_game.py`), 437 en total.

## [0.9.1] – 2026-12-19

### Añadido – Iniciar con la PC y continuar tras un reinicio
- **Inicio automático:** *Ajustes › Iniciar con la PC* añade una entrada de inicio de sesión para esta edición (registro de Windows *Run*, carpeta autostart de Linux, LaunchAgent de macOS; sin derechos de administrador). Opciones: *y seguir en idle* (activado) espera a que Steam esté en marcha más un margen (60 s, ajustable) y reanuda Tiempo de juego y/o Logros si estaban activos antes del reinicio; *minimizado* (activado). El botón Detener borra la nota (`resume.json`, compartido por ambas ediciones); cerrar la ventana no, así que un corte de luz o un reinicio por Windows Update ya no termina una sesión larga.
- **Tests:** 13 tests nuevos (`test_autostart.py`), 424 en total.

## [0.9.0] – 2026-12-19

### Docs – Wiki completa
- **12 páginas de wiki en 17 idiomas:** instalación, primeros pasos, tiempo de juego, logros, Free Packages, herramientas extra, control remoto desde el celular, referencia de ajustes (cada ajuste con su valor por defecto), datos y privacidad, preguntas frecuentes y solución de problemas, guía para desarrolladores.
- **Siempre al día:** cada cambio en una función o ajuste actualiza la wiki en la misma pull request; una nueva prueba (`tests/test_wiki.py`) comprueba que cada página existe en todos los idiomas y que los enlaces de la wiki funcionan.
- **El programa en sí no cambia.**

## [0.8.9] – 2026-12-19

### Corregido – Free Packages sigue tras un corte de Internet
- **Sin errores falsos:** cuando se cae Internet, los paquetes ya no se marcan como fallidos (“store page network error”). El programa detecta que Steam no es accesible, muestra “📡 Sin Internet 0:12:34” y espera.
- **Continúa solo:** comprueba cada 10–60 segundos y sigue con el mismo paquete en cuanto vuelve la conexión; el registro indica cuándo se fue y cuándo volvió. Un corte ya no cuenta como rechazo de Steam, así que no puede simular un cooldown ni saltar paquetes buenos.
- **Escaneo de la tienda:** un corte ya no agota los reintentos del escaneo: se pausa y continúa donde se quedó.
- **Tests:** 10 tests nuevos (`test_offline_resume.py`), 406 en total.

## [0.8.8] – 2026-12-19

### Docs – Wiki retirado por ahora
- **Llegó demasiado pronto:** el wiki de la v0.8.7 se retira por el momento para que la v0.8.9 pueda salir antes. Vuelve completo en la v0.9.0.
- **El programa en sí no cambia.**

## [0.8.7] – 2026-12-19

### Docs – Wiki completa
- **12 páginas de wiki en 17 idiomas:** instalación, primeros pasos, tiempo de juego, logros, Free Packages, herramientas extra, control remoto desde el celular, referencia de ajustes (cada ajuste con su valor por defecto), datos y privacidad, preguntas frecuentes y solución de problemas, guía para desarrolladores.
- **Siempre al día:** cada cambio en una función o ajuste actualiza la wiki en la misma pull request; una nueva prueba (`tests/test_wiki.py`) comprueba que cada página existe en todos los idiomas y que los enlaces de la wiki funcionan.
- **El programa en sí no cambia.**

## [0.8.6] – 2026-12-19

### Documentación – Estándares de comunidad y wiki
- **Archivos de comunidad:** nuevo código de conducta, guía para contribuir, política de seguridad (cómo informar de una vulnerabilidad en privado), declaración de accesibilidad y página de soporte, todos en 17 idiomas.
- **Plantillas de GitHub:** formularios para errores y peticiones de funciones, un enlace para informes de seguridad privados y una lista de comprobación para pull requests.
- **Wiki:** inicio, instalación y preguntas frecuentes en 17 idiomas; las páginas están en `docs/wiki/` y se copian automáticamente al wiki de GitHub en cada push.
- **El programa en sí no cambia.**

## [0.8.5] – 2026-12-19

### Añadido – Panel de estadísticas
- **Nueva página Estadísticas:** títulos, jugados vs. nunca iniciados, tiempo total, promedio y mediana por juego jugado, un gráfico de distribución del tiempo de juego y tus juegos más jugados. Logros: desbloqueados del total, juegos perfectos, juegos empezados y progreso medio.
- **Valor de la cuenta como SteamDB:** valor de tu biblioteca a precio normal, precio actual y precio más bajo de la historia (clave de IsThereAnyDeal), valor de los juegos nunca jugados, tu precio por hora global, cuántos juegos ya redondean a 0.00 €/h y dos listas: horas más caras y juegos casi a 0.00 €/h. *Cargar precios* obtiene precios de la tienda sin clave API; los precios propios siempre ganan.
- **Tests:** 6 tests nuevos (`test_stats_dashboard.py`), 396 en total.

## [0.8.4] – 2026-12-19

### Seguridad – Actualizaciones y control del celular más seguros
- **Actualizaciones verificadas:** el actualizador integrado solo descarga desde GitHub por HTTPS, comprueba la suma SHA-256 que GitHub publica para cada archivo y rechaza el que no coincide, antes de que el instalador se ejecute con permisos de administrador. Las descargas van a una carpeta temporal nueva y privada, y un nombre de archivo ya no puede apuntar fuera de ella.
- **Control del celular:** las respuestas de error ya no incluyen texto de error interno (podía revelar nombres de carpetas de la PC) y la lista de intentos con código erróneo está limitada para que muchas direcciones no llenen la memoria.
- **Análisis de código revisado:** se revisaron los 118 avisos del code scanning de GitHub (CodeQL). Son falsas alarmas: las rutas “no controladas” vienen de tus propios ajustes, variables de entorno, pruebas y scripts de compilación, y los programas siempre se inician sin shell. Se reforzó el único punto que valía la pena: la ubicación de la AppImage de Linux solo se acepta si apunta de verdad a un archivo `.AppImage`.
- **Tests:** 6 pruebas nuevas para la descarga de actualizaciones (suma de verificación incorrecta, servidores ajenos, redirecciones, nombres de archivo inseguros).

## [0.8.3] – 2026-12-19

### Añadido – Objetivo de idle “precio por hora”
- **Nuevo objetivo por juego:** en lugar de un tiempo objetivo fijo, cada juego puede ejecutarse hasta que su precio por hora alcance una meta (Ajustes › Objetivo). Por defecto 0.00 €: el juego corre hasta que precio ÷ horas se redondee a 0.00 € (menos de 0.005 €), p. ej. 0.49 € → 98 h, 1.79 € → 358 h. Un límite superior opcional evita que los juegos caros necesiten miles de horas. Los juegos gratis y sin precio quedan fuera.
- **Cuatro fuentes de precio:** precio normal de Steam (por defecto), precio actual con oferta, precio más bajo de Steam de la historia (IsThereAnyDeal, requiere tu propia clave gratuita; sin ella se usa el precio normal) o solo tus propios precios. Los precios de la tienda no necesitan clave API y se guardan un día en `prices_cache.json`.
- **Precios propios:** clic derecho en un juego › *Poner mi precio* o importar un CSV (`AppID;precio` o `nombre;precio`). Un precio propio siempre gana y se guarda en `own_prices.json`, compartido por ambas apps. La vista general muestra el objetivo de cada juego (p. ej. 12.3 / 98).
- **Tests:** 8 tests nuevos (`test_price_target.py`), 384 en total.

## [0.8.2] – 2026-12-19

### Seguridad – Certificados de bibliotecas probadas
- **Se acabó la criptografía propia:** la clave y el certificado del control remoto desde el celular los crea ahora el paquete `cryptography` (OpenSSL) en lugar de nuestros propios cálculos de curva.
- **Para ti no cambia nada:** mismos archivos, los celulares emparejados siguen funcionando, la huella solo cambia cuando toca un certificado nuevo de todos modos.
- **Ejecutar desde el código:** `start.bat` / `start.sh` instalan `cryptography` si falta; sin él, el control remoto funciona sin cifrado y lo indica en el registro.
- **Tests:** pruebas del certificado reescritas (comprobadas con OpenSSL), 376 en total.

## [0.8.1] – 2026-12-19

### Cambiado – Estimación de tiempo más inteligente (ETA)
- **Free Packages por etapas:** la estimación divide la lista abierta en reclamaciones esperadas y saltos rápidos (aprendidos de tus ejecuciones) y parte del límite real de Steam de unas 30 licencias cada 90 minutos (≈ 20 por hora) en lugar del ajuste del contador de la app. Después usa tu velocidad medida; los días recientes cuentan más.
- **Ritmo diario:** el programa aprende en qué horas funciona de verdad. La hora de fin es ahora una fecha real del calendario en vez de “si la PC nunca duerme”.
- **Explicado al pasar el mouse:** señala una tarjeta ETA para ver cada etapa: paquetes abiertos, reclamaciones y saltos esperados, velocidad medida, tiempo puro, tu ritmo y un rango realista.
- **Tiempo de juego y logros:** mientras Free Packages funciona, la tarjeta muestra también el tiempo contando los juegos que aún llegarán. Los logros aprenden el tiempo de arranque y los segundos por logro (un diminuto modelo lineal: una neurona artificial).
- **Archivo de aprendizaje compartido:** ambos programas leen y escriben el mismo `eta_stats.json` (versión 2) y conservan los datos del otro.
- **Tests:** 5 pruebas nuevas, 376 en total.

## [0.8.0] – 2026-12-19

### Añadido – Orden opcional de la biblioteca, limpieza de licencias gratuitas más lista
- **Ordenar colecciones (opcional):** un nuevo botón en Ajustes crea colecciones de Steam adicionales según las reglas que marques: género principal de la tienda, tiempo de juego (nunca / menos de 1 h / 1–10 h / más de 10 h), instalado en esta PC, licencias gratuitas / apps y logros al 100 %. Por defecto no pasa nada. Tus propias colecciones y tu orden nunca se tocan: la app solo escribe y borra las colecciones que creó ella (marcadas con un prefijo). Steam debe estar cerrado, cada escritura hace antes una copia y *Restaurar copia* la devuelve.
- **La limpieza de licencias gratuitas sabe qué contiene un paquete:** nuevas columnas *Tipo* (juego, demo, DLC, software, otro) y *Logros*, leídas de la tienda de Steam y guardadas 30 días, además de un filtro por tipo, p. ej. solo *Demo*.
- **Los juegos con logros están protegidos:** *Proteger juegos con logros* está activado por defecto. Esas licencias aparecen en gris, no se pueden marcar y quedan fuera al borrar: los juegos gratis con logros se quedan, las demos pueden irse.
- **Tests:** 12 tests nuevos (`test_collections_tidy.py, test_license_cleanup.py`), 371 en total.

## [0.7.9] – 2026-12-19

### Corregido – Horas de los juegos en marcha mostradas demasiado altas
- **Horas de los juegos en marcha:** mientras un juego estaba en idle, la vista general sumaba todo el tiempo de ejecución al número de Steam. Pero la biblioteca se recarga cada pocos minutos y el número de Steam ya contiene parte de la sesión, así que se contaba dos veces. Un juego mostraba p. ej. 30.8 / 26 h cuando en realidad tenía 25.9 h, y parecía que la parada en el objetivo no funcionaba. La parada siempre fue correcta (cada juego solo se ejecuta hasta el objetivo + 6 min). Ahora la lista muestra *horas al inicio + tiempo ejecutado* (el número de Steam gana solo si es mayor).
- **Tests:** 3 tests nuevos (`test_live_hours.py`), 348 en total.

## [0.7.8] – 2026-12-19

### Añadido – Gestor de partidas guardadas
- **Partidas guardadas:** un nuevo botón en Ajustes muestra cada juego con partidas de Steam Cloud en esta PC (archivos, tamaño, último cambio). Haz copia de los juegos elegidos o de todos como archivos ZIP en la carpeta que quieras, conserva las N más recientes por juego y restaura cualquier copia. Para llevarlas a otra PC, copia la carpeta, elígela allí y restaura. Ambas apps usan el mismo formato ZIP.
- **Restauración segura:** antes de cada restauración se copian primero los archivos actuales (estas copias de seguridad nunca se borran), los archivos que no están en la copia se quedan, las rutas inseguras de un ZIP se rechazan y la app avisa si Steam sigue abierto.
- **Corregido:** el botón *Abrir* junto a la carpeta de datos mostraba desde la v0.7.6 el texto del botón de espacio en disco.
- **Tests:** 12 tests nuevos (`test_savegames.py`), 345 en total.

## [0.7.7] – 2026-12-19

### Seguridad – Control remoto desde el celular cifrado
- **HTTPS con certificado propio de la PC:** el control remoto desde el celular ahora va cifrado (TLS). El programa crea su propio certificado al primer inicio; ambos programas lo comparten (`remote_tls_cert.pem` junto a `config.json`).
- **Pinning:** el código QR lleva la huella del certificado. La app solo acepta ese certificado, así nadie en la misma Wi-Fi puede escuchar ni hacerse pasar por tu PC. *Ajustes → Control remoto desde el celular* muestra la huella.
- **Nuevo certificado – tú decides:** *nunca*, *en cada inicio* (predeterminado) o *cada X días/semanas*. Los celulares emparejados adoptan el nuevo solos, protegidos por un secreto del QR – sin volver a escanear.
- **Navegador:** el control web avisa una vez por certificado (autofirmado); es normal. El cifrado se puede desactivar.
- **Tests:** 11 pruebas nuevas, 344 en total.

## [0.7.6] – 2026-12-19

### Añadido – Espacio en disco e instalaciones
- **Espacio y instalaciones:** un nuevo botón en Ajustes abre una ventana con cada carpeta de biblioteca de Steam (espacio libre y barra de llenado), cada juego instalado por tamaño con la fecha de última partida, y los botones *Abrir carpeta* y *Desinstalar en Steam* (la desinstalación la hace Steam).
- **Restos:** caché de shaders y archivos del Workshop de juegos que ya no están instalados, además de descargas abandonadas y carpetas temporales, con su tamaño. Los restos marcados solo van a la papelera (Windows, macOS, Linux): nunca se borran para siempre y nunca una carpeta de juego.
- **Tests:** 7 tests nuevos (`test_storage.py`), 333 en total.

## [0.7.5] – 2026-12-19

### Añadido – Lista de deseados y alarma de ofertas
- **Lista de deseados:** un nuevo botón *Lista de deseados …* en la pestaña Free Packages muestra tu lista de deseados de Steam con los precios de hoy, los descuentos y cuándo termina cada oferta, con el mayor descuento primero. Doble clic abre la página de la tienda.
- **Alarma de ofertas:** elige un descuento mínimo (50 % por defecto) y/o un precio límite y cada cuánto comprobar (horas, 0 = desactivado). Las ofertas nuevas se escriben una vez por precio en el registro; al terminar una oferta el juego se olvida, para avisar de la siguiente (`wishlist_alerts.json`). Funciona sin el inicio de sesión de Free Packages: la lista debe ser pública o hay que introducir una clave Web API.
- **Tests:** 8 tests nuevos (`test_wishlist.py`), 326 en total.

## [0.7.4] – 2026-12-19

### Añadido – Canjear muchas claves de Steam a la vez
- **Canjear claves:** un nuevo botón *Canjear claves …* en la pestaña Free Packages abre una ventana. Pega cualquier texto (correo, página de bundle, lista): la aplicación encuentra cada clave de Steam y las canjea una tras otra en tu cuenta, con unos segundos de pausa, usando el inicio de sesión de Free Packages.
- Cada clave muestra su resultado (canjeada, ya en propiedad, no válida, ya usada, falta el juego base, bloqueada por región …). Al alcanzar el límite por hora de Steam la aplicación se detiene y el resto queda *en espera*. El historial `keys_redeemed.json` guarda las claves solo recortadas (`ABCDE-*****-*****`).
- **Tests:** 8 tests nuevos (`test_key_redeem.py`), 318 en total.

## [0.7.3] – 2026-12-19

### Añadido – La steamclient64.dll propia de Steam
- **La biblioteca propia de Steam:** además del `steam_api64.dll` de un juego, la aplicación ahora puede hablar con Steam a través del `steamclient64.dll` del propio cliente de Steam (como Steam Achievement Manager). Siempre coincide con tu versión de Steam y no necesita ningún juego instalado.
- *Automático* (por defecto) sigue usando el `steam_api64.dll` de un juego y solo cambia a la biblioteca de Steam si no encuentra ninguno. *Siempre la de Steam* (Ajustes) la usa siempre.
- **Tests:** 8 tests nuevos (`test_steamclient.py`), 310 en total.

## [0.7.2] – 2026-12-19

### Añadido – Pausa cuando juegas tú
- **Pausa cuando juegas tú:** cada 10 segundos la aplicación mira qué aplicaciones de Steam se están ejecutando (registro de Windows, registry.vdf en Linux). Si se ejecuta un juego que la aplicación no inició, Tiempo de juego, Logros y el farmeo de tarjetas se pausan: sus juegos se detienen y los interrumpidos vuelven al principio de la cola con el tiempo ya jugado.
- Unos 20 segundos después de cerrar tu juego, todo sigue solo. Las herramientas que siempre se ejecutan (Wallpaper Engine, SteamVR, redistribuibles, runtimes de Linux) no cuentan; añade más AppID en *No cuenta como jugar*. Activado por defecto, se puede desactivar en Ajustes.
- **Tests:** 8 tests nuevos (`test_play_detect.py`), 302 en total.

## [0.7.1] – 2026-12-19

### Añadido – Farmear tarjetas
- **Farmear tarjetas:** un nuevo botón *Tarjetas* en la vista Tiempo de juego lee tu página de insignias en steamcommunity.com (con el inicio de sesión de la pestaña Free Packages) y muestra cada juego que aún tiene tarjetas por obtener, primero los que tienen menos.
- *Empezar a farmear* ejecuta hasta N de esos juegos a la vez (4 por defecto), vuelve a leer la página de insignias cada pocos minutos (20 por defecto), detiene los juegos sin tarjetas restantes e inicia los siguientes hasta que no quede ninguno. Los juegos excluidos se omiten; el farmeo comparte el límite de 32 juegos de Steam con los demás modos.
- **Tests:** 10 tests nuevos (`test_card_farming.py`), 294 en total.

## [0.7.0] – 2026-12-19

### Añadido – Limpiar licencias gratuitas
- **Limpiar licencias gratuitas:** un botón nuevo *Limpiar licencias gratuitas …* en la pestaña Free Packages muestra las licencias gratuitas de tu cuenta de Steam que Steam permite quitar – la misma lista que Steam › Cuenta › Licencias – con búsqueda y un filtro *solo las que reclamó esta aplicación*.
- Marca filas, confirma y se quitan una a una con una pausa breve. Nada se quita por sí solo. Los paquetes quitados no vuelven a ser reclamados por Free Packages ni por el vigilante; recuperar uno solo es posible mientras siga siendo gratis.
- **Tests:** 6 tests nuevos (`test_license_cleanup.py`), 289 en total.

## [0.6.9] – 2026-12-19

### Añadido – Vigilante de regalos por tiempo limitado
- **Vigilante:** una fila nueva en la pestaña Free Packages pregunta a la Steam Store cada pocas horas (tú eliges cada cuántas, 0 = apagado) qué juegos de pago están ahora al 100 % de descuento – gratis para siempre – y reclama los nuevos por sí solo mientras la aplicación está abierta. Los free-to-play quedan fuera.
- Respeta tu límite de activaciones, omite lo que ya tienes, ya reclamaste u omitiste, y solo informa de lo encontrado si la reclamación automática está apagada o no has iniciado sesión. *Comprobar ahora* lo lanza al momento; la fila muestra la próxima y la última comprobación. Apagado por defecto; ambas aplicaciones comparten el archivo free_watch.json.
- **Tests:** 7 tests nuevos (`test_free_watch.py`), 283 en total.

## [0.6.8] – 2026-12-19

### Añadido – Desbloqueo natural de logros
- **Desbloquear de forma natural:** un interruptor nuevo en los ajustes desbloquea primero los logros más comunes – ordenados por cuántos jugadores del mundo los tienen – para que tu perfil se llene como el de un jugador real y no en el orden interno del juego.
- **Pausas aleatorias:** junto a *Retraso* ahora hay un campo *hasta*. Si es mayor que el retraso, cada pausa entre dos logros dura un tiempo aleatorio entre ambos (p. ej. 5–30 minutos). La vista previa y la confirmación lo indican. Ambas opciones están desactivadas por defecto; el comportamiento de siempre no cambia.
- **Tests:** 4 tests nuevos (`test_natural_unlock.py`), 276 en total.

## [0.6.7] – 2026-12-19

### Añadido – Vista de logros por juego (desbloquear o bloquear logros concretos)
- **Clic derecho en un juego → Mostrar logros:** una ventana lista todos los logros de ese juego con su estado, descripción, la fecha en que lo desbloqueaste y cuántos jugadores del mundo lo tienen. Con búsqueda y filtro *Todos / Desbloqueados / Bloqueados*. Los textos llegan en el idioma de tu cliente de Steam.
- **Desbloquea o vuelve a bloquear exactamente lo que selecciones** – con confirmación, guardado en Steam al momento. Volver a bloquear (como Steam Achievement Manager) también borra la fecha de desbloqueo. Los logros protegidos 🔒 (solo el servidor del juego puede cambiarlos) se omiten. Las ejecuciones automáticas siguen sin tocar nunca los logros por su cuenta.
- **Cómo funciona:** el worker tiene dos modos nuevos, `--list-achievements` y `--unlock` / `--lock` con nombres de logros; Steam muestra el juego en ejecución unos segundos mientras lee o guarda.
- **Tests:** 8 tests nuevos (`test_achievement_view.py`), 272 en total.

## [0.6.6] – 2026-12-19

### Añadido – Free Packages: solo promociones gratis, demos de verdad fuera
- **Solo promociones gratis (−100 %):** un filtro nuevo deja fuera los juegos que siempre son gratis (free to play) y conserva solo las promociones gratuitas por tiempo limitado, las que conservas para siempre al activarlas. La app pregunta a la Steam Store justo antes de activar (respuestas guardadas una semana en `appdetails_cache.json`).
- **Demos de verdad fuera:** con *Demos* desactivado, las demos que se cuelan en la búsqueda de Steam ahora se reconocen por sus datos de la tienda y también se omiten. Ambos filtros solo ocultan paquetes y no guardan nada como omitido; al desactivarlos vuelve todo.
- **Tests:** 5 tests nuevos (`test_cost_filter.py`), 264 en total.

## [0.6.4] – 2026-12-19

### Seguridad – Cookies de inicio de sesión de Steam en el Administrador de credenciales de Windows
- **Se acabaron las cookies en texto plano:** en Windows, las dos cookies de Steam para Free Packages (`sessionid`, `steamLoginSecure`) ahora están en el Administrador de credenciales de Windows (*Panel de control › Administrador de credenciales › Credenciales de Windows*, entrada `SteamIdleAutomation/FreePackagesCookies`), cifradas con tu inicio de sesión de Windows. `config.json` solo guarda campos vacíos, así que una carpeta de datos copiada o sincronizada ya no lleva tu sesión de Steam.
- **Se mueven solas:** las cookies que una versión anterior dejó en `config.json` se trasladan allí en el siguiente inicio y se borran del archivo. Ambos programas comparten la entrada, basta con iniciar sesión una vez. Desactivar *Guardar cookies* la elimina. macOS y Linux mantienen por ahora el comportamiento anterior.
- **Tests:** 7 tests nuevos (`test_credstore.py`), 259 en total.

## [0.6.3] – 2026-12-19

### Añadido – Logros protegidos y protección de reembolso
- **Los logros protegidos se omiten:** algunos logros solo los puede otorgar el servidor del propio juego (Steam Achievement Manager los llama *protegidos*). La app los lee de la caché local de Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), ya no intenta desbloquearlos y da un juego por terminado cuando solo quedan protegidos. La lista los muestra como `🔒 n`.
- **Protección de reembolso:** Steam reembolsa un juego dentro de los 14 días siguientes a la compra si se jugó menos de 2 horas. Los juegos que la app ve por primera vez ahora se dejan en paz hasta que pasen 14 días o se lleguen a 2 horas, así el idle nunca se come tu plazo de reembolso. La app recuerda cuándo vio cada juego por primera vez (`first_seen.json`, compartido por ambos programas); en el primerísimo inicio todos los juegos cuentan como antiguos, así que no se retiene nada. Las licencias gratuitas no cuentan, y lanzar un juego a mano sigue funcionando. Ajuste: *Protección de reembolso* (activado), días y horas ajustables.
- **Tests:** 8 tests nuevos (`test_refund_protected.py`), 252 en total.

## [0.6.2] – 2026-12-19

### Añadido – Free Packages: comprobaciones antes de activar
- **Juegos en propiedad directamente desde tu cuenta de Steam:** una sola petición a Steam (`/dynamicstore/userdata`) devuelve todas las apps y paquetes que tienes, además de tu lista de deseados y de ignorados. Lo que ya tienes ya no se intenta. Ajuste: *Propiedad desde la cuenta de Steam* (activado).
- **Comprobación previa:** antes de activar, la app pregunta a la Steam Store si el paquete es un DLC o banda sonora cuyo juego base no tienes, o si no tiene página en la tienda para tu cuenta (bloqueo regional, retirado). Esos se saltan al instante y se guardan con el motivo, así que no gastan ninguna de las ~30 activaciones cada 90 minutos. Las respuestas se guardan una semana (`appdetails_cache.json`). Ajuste: *Comprobación previa* (activado).
- **Filtros nuevos:** *Omitir juegos ignorados* (activado) y *Solo lista de deseados* (desactivado). Solo ocultan paquetes y no guardan nada como omitido; al desactivarlos vuelve todo.
- **Tests:** 9 tests nuevos (`test_store_userdata.py`), 244 en total.

## [0.6.1] – 2026-12-19

### Añadido – versiones portátiles para Linux y macOS
- **AppImage de Linux:** cada versión incluye ahora `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` y `…-linux-arm64-Portable.AppImage`: un archivo, `chmod +x`, doble clic. No se instala nada; el `.tar.gz` y el `.deb` siguen igual.
- **ZIP portátil de macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` contiene la misma `SteamIdleAutomation.app` con firma ad hoc que el `.dmg`, más una breve nota *First Launch*. Descomprime, guárdala donde quieras y ábrela (la primera vez: clic derecho → *Abrir*).
- **Carpeta de datos junto al AppImage:** un AppImage se ejecuta desde una carpeta temporal que cambia en cada inicio. Ahora el programa usa como carpeta propia la que contiene el archivo `.AppImage`, así que *Carpeta de datos → Junto al programa* y una `libsteam_api.so` colocada al lado funcionan.
- **Comprobado en cada pull request:** una nueva comprobación compila y prueba el AppImage (x86_64 + ARM64) y el ZIP de macOS. 4 pruebas nuevas (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Corregido – Free Packages: el límite real de Steam y mensajes de error claros
- **Se acabó el bucle de reinicio de sesión:** un HTTP 403 de Steam ahora significa *este paquete está bloqueado para tu cuenta* (bloqueo regional o retirado), no *sesión cerrada*. Antes, un solo paquete así (p. ej. SubID 105502) hacía que la app renovara el inicio de sesión miles de veces. Además, un freno de emergencia detiene el proceso tras 3 renovaciones de sesión en 10 minutos.
- **El límite real de Steam:** unas 30 licencias gratuitas cada 90 minutos, no 50 por hora. La app cuenta sus propias activaciones (compartidas por ambos programas) y se pausa sola antes de que Steam rechace. Ajustes: *Límite de Steam: activaciones máx.* y *por (min)*, 0 = desactivado, ajustable libremente. Las instalaciones nuevas empiezan con 30 / 90; las existentes conservan 50 / 60 hasta que lo cambies.
- **Los 84 códigos de resultado de Steam:** cada respuesta se clasifica primero por su número (en propiedad, límite, falta el juego base, no disponible, temporal, cuenta), y la columna Nota muestra el mensaje de Steam en el idioma de la app, palabra por palabra cuando Steam envía una página de error. Los paquetes que necesitan un juego base o tienen bloqueo regional se omiten al instante en vez de reintentarse.
- **Registro más pequeño:** a partir de 10 MB el archivo de registro se renombra a `.1` (se guardan como máximo 3 archivos antiguos).
- **Límites del registro a tu elección (pestaña Registro):** dividir el registro en el tamaño que quieras o nunca, conservar cuantas partes antiguas quieras (0 = todas, la más antigua se borra primero). Un aviso explica que sin dividir no se borra nada automáticamente y solo “Vaciar archivo” libera espacio. “Vaciar archivo” ahora también borra las partes antiguas; el nivel de registro pasó de Ajustes a la pestaña Registro.
- **Tests:** 21 tests nuevos (`test_claim_limits.py`), 231 en total.

## [0.5.9] – 2026-12-18

### Añadido – un cuadro de búsqueda en cada columna
- **Búsqueda por columna:** cada tabla tiene ahora una fila de cuadros de búsqueda junto a los encabezados: escribe en *Nombre*, *AppID*, *Tiempo de juego*, *Estado* … y solo quedan las filas que coinciden. Varios cuadros se combinan.
- **Pequeño lenguaje de búsqueda:** texto normal (mayúsculas y orden de palabras dan igual), `!demo` oculta coincidencias, `>20`, `<5`, `>=`, `<=`, `=` y `5..10` comparan el primer número de la celda (horas, %, logros), `a | b` encuentra cualquiera. *Esc* vacía un cuadro; los cuadros activos se resaltan.
- **Dónde:** la tabla de la biblioteca (⏱ Tiempo de juego / 🏆 Logros) y la tabla 🎁 Free Packages. Los juegos en marcha siguen actualizándose con un filtro activo; la columna *#* conserva la posición en la lista completa.
- **Tests:** 10 tests nuevos (`test_column_filter.py`), 209 en total.

## [0.5.8] – 2026-12-18

### Añadido – Setup combinado para Windows
- **Un Setup para ambos programas:** el nuevo `SteamIdleAutomation-v…-Combo-Setup.exe` instala Python/Tkinter y Flutter/Dart de una vez. Cada programa conserva su nombre, carpeta, entrada del menú Inicio, desinstalador y comprobación de actualizaciones: el Setup combinado solo ejecuta los dos Setups normales uno tras otro, en silencio.
- **También actualizador:** si se vuelve a ejecutar, actualiza los programas ya instalados en su carpeta actual y para el/los mismo(s) usuario(s). La página *Listo* muestra qué ocurrirá, p. ej. *actualizar 0.5.7 → 0.5.8* o *instalación nueva*.
- **A elegir:** ambos están marcados; desmarca el que no quieras. Los íconos de escritorio e *Iniciar tras instalar* son opcionales.
- **Cada Setup es también el actualizador:** los Setups de Python/Tkinter y Flutter/Dart ahora detectan una instalación existente y solo preguntan lo necesario: sin páginas de licencia, carpeta, menú Inicio o tareas. Conservan la carpeta, los accesos directos y el modo de instalación, cierran el programa en ejecución y muestran *Actualización 0.5.7 → 0.5.8* antes de actualizar en el mismo lugar. Ajustes y progreso se mantienen.
- **Comprobado en cada pull request:** una prueba de Windows crea el Setup combinado con Setups de prueba, lo ejecuta dos veces (instalación, actualización) y comprueba dos programas separados en dos carpetas.

## [0.5.7] – 2026-12-18

### Añadido – Control remoto desde el celular
- **Control desde el celular:** *Ajustes → Control remoto desde el celular*. Actívalo, escanea el código QR y el navegador del celular muestra el resumen: progreso, tiempo restante, juegos en marcha e iniciar/detener para ⏱ Tiempo de juego, 🏆 Logros y 🎁 Free Packages.
- **Como una app en la pantalla de inicio:** iPhone *Compartir → Añadir a pantalla de inicio*, Android *Instalar aplicación*. Aspecto oscuro de Steam, inglés y alemán.
- **Listas y juegos sueltos:** Tiempo de juego, Logros y Free Packages con búsqueda y filtros; iniciar o detener un juego con un toque; cambiar el número de juegos en paralelo; leer el registro.
- **Avisos:** ejecución iniciada, terminada o detenida, juego alcanzó su objetivo, paquetes añadidos.
- **Seguro:** desactivado por defecto. Cada petición necesita el código de 8 caracteres; 10 códigos erróneos bloquean la dirección un minuto; *Nuevo código* desconecta todos los celulares. Los logros solo empiezan tras confirmar en el celular. Fuera de casa: Tailscale.
- **Un control remoto para ambos programas:** Python/Tkinter y Flutter/Dart sirven la misma página y la misma API.
- **Preparado para una app nativa:** API documentada y versionada (`docs/REMOTE_API.md`) con lista de capacidades, flujo de eventos para notificaciones push y un formato QR que una app puede leer.
- **Tests:** 13 tests nuevos (`test_remote_server.py`), 191 en total.

## [0.5.6] – 2026-12-18

### Corregido – Una sola lista en orden de inicio y pestañas para logros
- **Sin juegos ocultos al iniciar:** con un objetivo de tiempo de juego solo deciden las horas reales de Steam qué está terminado. Los juegos de `done.json` de una ejecución anterior aparecían abiertos pero se saltaban en silencio al iniciar (p. ej. 30 juegos con 25,x de 26 h).
- **Una lista, de arriba abajo:** en ⏱ Tiempo de juego, los juegos en curso, en espera y abiertos comparten una lista en el orden elegido. Un juego en curso ya no salta a un bloque arriba; está donde lo ponen sus horas y sube en directo.
- **Pestañas de logros:** *Todos / Abiertos / Terminados / Comprobados – protegidos / Omitidos* sobre la tabla, como en Free Packages. Sustituyen la ventana aparte *Mostrar lista*.
- **Free Packages:** el enlace *Omitidos* abre la pestaña *Omitidos* en lugar de una ventana aparte; *Reintentar rechazados* está junto a las pestañas.
- **Tests:** 178 en total.

## [0.5.5] – 2026-12-18

### Añadido y corregido – Orden del tiempo de juego y parada confiable en el objetivo
- **Orden para ⏱ Tiempo de juego:** nuevo campo *Orden* encima de la tabla: *menos tiempo restante primero* (por defecto – los juegos más cercanos al objetivo empiezan primero), *más tiempo restante primero*, *nombre A → Z / Z → A* y *aleatorio* (con *Volver a mezclar*). Ordena la tabla y la cola de inicio igual y se guarda como `playtime_order`.
- **Juegos en espera en el orden real de inicio:** la tabla los ordenaba por nombre, así que los siguientes juegos parecían aleatorios. Ahora el próximo juego en iniciarse siempre está arriba.
- **Los juegos nuevos mantienen el orden:** los juegos que encuentra la actualización automática se colocan en el orden elegido en vez de añadirse al final.
- **Nunca más allá del objetivo:** los juegos en espera reciben su tiempo de juego actualizado en cada actualización, así que un juego que sumó tiempo en otro lugar ya no vuelve a empezar con su tiempo restante antiguo y demasiado largo. Los juegos que ya alcanzaron el objetivo se descartan y nunca se inician.
- **Tests:** 12 tests nuevos (`test_playtime_order.py`), 175 en total.

## [0.5.4] – 2026-12-18

### Corregido – se vuelve a encontrar toda la biblioteca (más de 1,500 títulos en lugar de ~600)
- **Nuevo formato de caché de Steam:** los clientes de Steam recientes ya no guardan la lista local de aplicaciones en un solo archivo (`appcache/appinfo.vdf`), sino en 256 archivos pequeños (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). La aplicación no conocía este formato, no encontraba títulos locales y solo mostraba lo que devuelve la Steam Web API (unos 600 juegos comprados y jugados). Vuelven las licencias gratuitas, los free-to-play sin jugar, las herramientas y el software del cliente local de Steam.
- Los clientes de Steam antiguos con el archivo único siguen funcionando.
- **Tests:** 2 pruebas nuevas, 163 en total.

## [0.5.3] – 2026-12-18

### Añadido – programa propio con nombre, registro de cambios y comprobación de actualizaciones
- **Nombre claro en todas partes:** título de la ventana, *Aplicaciones y características* de Windows, menú Inicio y acceso directo del escritorio muestran *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Los accesos directos antiguos “(Python)” se sustituyen al actualizar.
- **Registro propio:** este archivo. El programa Flutter/Dart tiene el suyo (`CHANGELOG-Flutter.md`).
- **Comprobación de actualizaciones:** al iniciar, la app busca una versión más reciente y muestra solo los cambios de este programa. *Actualizar ahora* descarga e inicia su propio Setup; las copias portables abren la página de descarga. Ajustes: *Buscar una versión nueva al iniciar* y *Buscar actualizaciones ahora*.
- **Nuevos nombres de archivo:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Tests:** 7 tests nuevos (`test_updater.py`), 161 en total.

## [0.5.2] – 2026-12-16

### Corregido – paquetes de Windows limpios, recuentos reales de logros y número de versión correcto
- **Python y Flutter ya no se sobrescriben:** ambos instaladores usaban el mismo AppId, carpeta y nombre de acceso directo; instalar uno reemplazaba al otro y el acceso directo podía abrir la app equivocada. La edición Python tiene ahora su propio AppId, carpeta y acceso directo *Steam Idle Automation (Python)*; la edición Flutter se instala como *Steam Idle Automation (Flutter)* y elimina restos de Python de su carpeta.
- **Nombres de archivo claros:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` y `…-Python-Portable.exe`.
- **Los recuentos de logros se cargan para toda la biblioteca:** la app Flutter consultaba a Steam juego por juego (unas 1,800 peticiones a la vez); Steam limitaba la mayoría y esos juegos quedaban en *abierto (?)*. Ahora pide 100 juegos por petición como la app Python, reintenta las peticiones limitadas con pausa y reconoce los juegos sin logros (servidores dedicados, herramientas).
- **Versión correcta en todas partes:** el título de la ventana y la barra lateral mostraban *v2.2* / *v2.3* fijos; ahora la versión sale de una sola constante.
- **Tests:** 2 pruebas nuevas de Flutter (`ach_counts_test.dart`), 43 en total.

## [0.5.0] – 2026-12-15

### Añadido – App de Python: orden de la lista, pestañas de estado y mosaicos clicables en Free Packages
- **Orden de la lista** con las mismas 8 opciones que la app Flutter: logros (más/menos primero), nombre A–Z / Z–A, AppID (más nuevo/más antiguo primero), estado y aleatorio. Solo reordena lo ya cargado – sin nuevo escaneo de la tienda.
- **Pestañas de estado** sobre la tabla de Free Packages: *Todos*, *Abiertos*, *Añadidos* y *Omitidos*, cada una con su número.
- **Mosaicos clicables:** *Coincidencias* muestra todo, *Añadidos* salta a los añadidos, *Tiempo restante* a los abiertos.
- **Orden de escaneo de la tienda aparte** (relevancia, más nuevos, mejores reseñas), guardado como `free_store_sort_by`. Los ajustes antiguos se migran solos, así ambas apps entienden `free_sort_by` igual (orden de la lista).
- **Guardar conserva los ajustes de la otra app:** la app de Python ya no elimina claves que solo conoce la app Flutter al guardar `config.json`.
- **Tests:** 8 tests nuevos (`test_free_view.py`), 154 pruebas de Python en total.

## [0.4.1] – 2026-12-14

### Corregido
- **Clic traspasado al cerrar la ventana maximizada en Windows 10/11 HiDPI y multimonitor (`src/steam_idle/app.py`):**
  - Activado **Per-Monitor V2 DPI Awareness** nativo de Windows antes de crear `tk.Tk()`, con escalado de geometría y altura de filas (`get_ui_scale()`), eliminando el error de hit-test en la esquina superior derecha donde hacer clic en **X** cerraba la ventana maximizada detrás (p. ej., el navegador) y logrando una interfaz nítida en 4K.
  - Protección contra reentrada (`_closing`) y `root.destroy()` diferido 50 ms en `on_close()` para que Windows complete `WM_NCLBUTTONUP` antes de cerrar la ventana.

## [0.4.0] – 2026-12-14

### Añadido y mejorado
- **Envío en tiempo real de Paquetes Gratis a Tiempo de juego y Logros (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Cada paquete reclamado correctamente por el hilo de **🎁 Free Packages** (flujo continuo, sondeo anticipado de enfriamiento o reclamo individual con clic derecho) se envía **al instante (0 ms)** a las tablas, contadores y ETAs de **⏱ Playtime** y **🏆 Achievements**, incluso en reposo y sin esperar la caché de la API web de Steam.
  - Los planificadores activos añaden el juego directamente a sus colas en vivo (respetando el orden activo de Logros), y los que están en **⏸ Standby** despiertan automáticamente tras una breve pausa de 2.5 s para que el cliente local de Steam registre la licencia.
  - `_merge_live_library()` conserva los juegos recién añadidos aunque la API web de Steam tarde en reflejarlos, y las importaciones solo con SubID programan una reconciliación en segundo plano.

## [0.3.9] – 2026-12-14

### Añadido y mejorado
- **Barra de título oscura de Windows 10/11 que sigue oscura sin foco (`src/steam_idle/app.py`):**
  - La ventana principal y todos los diálogos (`tk.Toplevel`) usan ahora atributos nativos de Windows DWM (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`); así desaparece la barra blanca y brillante de arriba cuando la ventana pierde el foco.
- **Selección limpia en los menús desplegables, sin resaltado azul pegado (`src/steam_idle/app.py`):**
  - `selectbackground` / `selectforeground` de `TCombobox` combinan con el tema oscuro de los campos, y la selección de texto se borra sola tras `<<ComboboxSelected>>` en todos los menús (orden de Logros, orden de Free Packages, Ajustes, nivel de depuración, etc.).
- **Iniciar y reclamar un solo elemento con clic derecho en los 3 modos (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Tiempo de juego:** clic derecho en cualquier juego → **▶ Idle de este juego ahora** (inicia una ejecución solo con ese juego o lo pone al principio de una cola en marcha mediante `enqueue_games(..., front=True)`).
  - **🏆 Logros:** clic derecho en cualquier juego → **🏆 Desbloquear ahora los logros de este juego** (empieza de inmediato o lo pone al principio de una cola de logros en marcha).
  - **🎁 Free Packages:** clic derecho en cualquier paquete → **➕ Reclamar este paquete ahora** (busca el SubID si hace falta, lo reclama directamente en segundo plano, actualiza la tabla en vivo y `claimed_free.json`, y despierta Tiempo de juego y Logros si están en marcha).

## [0.3.8] – 2026-12-14

### Añadido – Primera versión estable multiplataforma (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 y ARM64)
- **Compatibilidad completa con macOS Apple Silicon (ARM64) y Linux (x86_64 + ARM64):**
  - **Búsqueda de Steamworks en todas las plataformas (`src/steam_idle/steamworks.py`):** encuentra y valida automáticamente las bibliotecas nativas de Steamworks que corresponden al sistema operativo y a la arquitectura de la CPU: en **Windows** PE64 `steam_api64.dll`, en **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (entrando también en árboles `.app` y `.bundle` de Unity) y en **Linux** ELF64 (`x86_64` y `aarch64`) `libsteam_api.so`.
  - **Carpetas de Steam, configuración y limpieza en todas las plataformas (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Detecta Steam automáticamente en **macOS** (`~/Library/Application Support/Steam`) y en **Linux** (`~/.steam/steam` y `~/.local/share/Steam` nativos, además de instalaciones **Flatpak** y **Snap**).
    - Rutas de configuración propias de cada sistema (`~/Library/Application Support/Steam Idle Automation` en macOS, `$XDG_CONFIG_HOME/steam-idle-automation` en Linux, `app_dir()` que reconoce paquetes `.app` en macOS).
    - Detección del cliente de Steam en todas las plataformas (`pgrep`) y **Reiniciar Steam** de forma limpia en macOS (`Steam.app`) y Linux (nativo y Flatpak).
    - El mininavegador encuentra ahora también Chromium/Chrome/Edge/Brave/Vivaldi en macOS y Linux, y los perfiles viejos se limpian de forma segura en sistemas POSIX.
  - **Retoques de la interfaz Tkinter en macOS y Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Clic derecho nativo en macOS (`<Button-2>` y `Ctrl+Click`), desplazamiento suave con el trackpad de macOS y con la rueda del mouse en Linux X11 (`<Button-4>`/`<Button-5>`) en todas partes, fuentes adecuadas para cada sistema, íconos de ventana PNG (`root.iconphoto`), mensajes `dll_missing` válidos para cualquier plataforma y un `start.sh` ejecutable para iniciar desde el código fuente.
- **Empaquetado automático para varias plataformas y CI en 4 sistemas (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Un generador de íconos que solo usa la biblioteca estándar crea `assets/icon.ico`, `assets/icon.png` (256×256) y, para Apple, `assets/icon.icns` (16–512 px).
  - Cada versión compila, prueba y publica ahora **8 archivos** en 4 equipos nativos de GitHub Actions (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` y `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (paquete `.app` con firma ad hoc + enlace a `Applications` + nota para el primer inicio)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (portátil + `install.sh` / `uninstall.sh` / `.desktop`) y `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (portátil + `install.sh` / `uninstall.sh` / `.desktop`) y `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP del código fuente y paquete GHCR:** `steam-idle-automation-0.3.8.zip` y `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Corregido
- **La tabla de Logros y la cola de inicio ahora coinciden 1:1 (sin saltos al iniciar) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Antes, los juegos ya registrados en `achievements_done.json` pero con logros protegidos/DLC seguían apareciendo arriba como **`○ abierto`** antes de iniciar y luego se omitían al comenzar, haciendo saltar la lista.
  - Ahora reciben su propio estado **`✔ comprobado (protegido)`** (`ROW_CHECKED`) debajo de los juegos realmente abiertos, manteniendo idéntico el orden antes y después de iniciar.
- **Menú contextual con clic derecho en la tabla (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Hacer clic derecho en un juego comprobado/completado en **🏆 Logros** permite elegir **↻ Volver a comprobar logros** (reencolándolo en vivo), además de abrir su página de Steam y copiar el AppID.

## [0.3.6] – 2026-12-14

### Añadidos
- **Orden configurable para la vista y desbloqueo de logros (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Nuevo selector **Orden** directamente sobre la tabla **🏆 Logros** (sincronizado en **Ajustes → Extras**), guardado como `achievements_order` en `config.json`, con **7 modos**:
    - **📈 Progreso (más cerca del 100 %)** *(predeterminado)*
    - **🏆 Más logros primero (de más a menos)**
    - **🏆 Menos logros primero (de menos a más)**
    - **🎯 Más logros pendientes primero**
    - **🔤 Nombre (A → Z)** y **🔤 Nombre (Z → A)**
    - **🎲 Aleatorio** – estable entre actualizaciones con botón **🔀 Mezclar de nuevo**
  - **Reordenación en vivo y sincronización exacta:** Cambiar el orden actualiza al instante la tabla, la vista previa y cualquier cola de logros **en ejecución** (`Scheduler.reorder_pending`) sin interrumpir los juegos activos.

## [0.3.5] – 2026-12-14

### Corregido
- **Las pruebas aleatorias y de cooldown fallidas vuelven de inmediato a su posición original (sin filas verdes atascadas) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes, las pruebas aleatorias en `run_deep_sanity_probe()` cambiaban a `CLAIM_CLAIMING` (fijadas arriba en verde) y no restablecían su estado al fallar, acumulando filas atascadas en la parte superior.
  - Ahora las pruebas aleatorias fallidas (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) y las sondas de cooldown en segundo plano emiten `waiting` al instante, devolviendo cada paquete a su rango ordenado original (`○ Esperando`).
  - Se eliminó una condición de carrera entre el hilo worker y la interfaz en `_upsert_free_row(..., update_state=False)` y se limpian los estados `CLAIM_CHECKING` / `CLAIM_CLAIMING` pendientes al reiniciar tras el cooldown o al detener la ejecución.
- **Colores de estado más claros en la tabla de Free Packages (`src/steam_idle/app.py`):**
  - **Ámbar (`#f0b429`)** indica ahora las solicitudes en curso (`⏳ Comprobando…` / `▶ Añadiendo…`), mientras que el **Verde (`#a4d007`)** se reserva solo para paquetes **realmente añadidos** (`✔ Añadido`).

## [0.3.4] – 2026-12-14

### Mejorado
- **Prueba al azar en todo el catálogo contra grupos de 3 o más paquetes gratis bloqueados (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Antes de entrar en la pausa de 50/h tras 3 rechazos seguidos de Steam (`HTTP 500`), el programa prueba ahora hasta **2 paquetes nuevos al azar** de **todo** el catálogo restante (en cada intento uno completamente nuevo, nunca uno ya probado).
  - Si un paquete al azar funciona (`CLAIM_OK`), queda demostrado al 100 % que Steam **no** está en pausa: los 3 fallos seguidos cuentan de inmediato para su límite de omisión tras 3 fallos y la recogida continúa sin una pausa falsa, incluso si 3, 10 o más paquetes con bloqueo regional o de edad están uno tras otro al principio del catálogo (¡y aunque la primera prueba al azar tenga la mala suerte de dar con otro paquete bloqueado!).
  - Las pruebas automáticas durante la pausa también eligen al azar en todo el catálogo pendiente, así que ningún grupo al principio puede retrasar la detección temprana del final de la pausa.
- **Resumen de ajustes más limpio en `debug_log.py`:** se afinó la expresión regular que tacha `sessionid=` / `steamLoginSecure=`, de modo que marcadores ya limpios como `free_sessionid=<set len=24>` no se reescriben dos veces y cada credencial real se sigue tachando.

## [0.3.3] – 2026-12-14

### Añadidos
- **Menú contextual para omitir a mano en Free Packages (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - El clic derecho en cualquier fila de **🎁 Free Packages** la selecciona de inmediato y abre un menú contextual oscuro al estilo de Steam con **⏭ Omitir paquete** (o **↻ Deshacer omisión** si ya estaba omitido), **🌐 Abrir la página de la tienda de Steam** y **📋 Copiar AppID / SubID**.
  - **Funciona en vivo incluso durante una pausa activa:** una capa segura entre hilos pasa las omisiones manuales directamente a la ejecución o a la prueba de pausa en curso, así que un paquete atascado se omite en la siguiente prueba sin detener ni reiniciar nada.
  - **Categoría propia „👤 Omitido a mano“ (`SKIP_CAT_MANUAL`):** se guarda en `claimed_free.json`, aparece correctamente como *Omitido – Omitido a mano* en la tabla principal (también tras reiniciar) y tiene su propia categoría con color y filtro en el diálogo de detalles **`X omitidos ↗`** (con **↻ Reintentar selección** de un clic).

## [0.3.2] – 2026-12-14

### Mejorado
- **Barras de desplazamiento siempre visibles, más grandes y con mucho contraste para catálogos gigantes (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **El control mide al menos un 10 % (`MIN_THUMB_FRACTION = 0.10`):** incluso con 25,000–100,000+ filas en **🎁 Free Packages**, el control de la barra conserva un tamaño generoso (unos 35–45 px de alto) en vez de encogerse a una rayita microscópica de 1–2 px, y recorre la lista completa de forma lineal desde la fila 1 hasta la última.
  - **Estilo permanente, más ancho (~19 px) y con mucho contraste:** control azul acero (`#5a84ab` con 3 líneas de agarre, que se aclara a `#7cc7f4` / `#66c0f4` al pasar por encima o arrastrar) sobre un carril oscuro `#12161d`; nunca se confunde con el panel ni se oculta solo.
  - **Diseño que no corta nada en ningún lugar:** las barras verticales se colocan primero (`side="right"`) en `VirtualTable`, Ajustes, el diálogo de omitidos y los diálogos de cola, y la barra de `ScrolledText` de la pestaña Registro, que se ocultaba sola, se sustituyó por la misma `ttk.Scrollbar` permanente.

## [0.3.1] – 2026-12-14

### Añadidos
- **Omitir solos los paquetes gratis que no se pueden reclamar o tienen bloqueo regional tras 3 rechazos confirmados (`src/steam_idle/freepackages.py`):**
  - Si un solo paquete gratis falla **3 veces** con un error de Steam (p. ej. `HTTP 500` por una restricción regional, un límite de edad o una licencia defectuosa; ajustable con `Auto-skip after failures`, `0 = off` en **Ajustes → Free Packages**), se omite automáticamente y se guarda en `claimed_free.json`, para que ya no bloquee el principio de la cola.
  - **100 % a prueba de pausas:** los rechazos **solo** se cuentan cuando otro paquete de la misma ejecución funciona después (`CLAIM_OK`), lo que demuestra que Steam no está en la pausa de 50/h; los paquetes válidos rechazados juntos durante una pausa real nunca se omiten por error. Los reintentos de fallos sueltos se intercalan con paquetes que funcionan, y las pruebas de pausa pasan de largo por los que ya fallaron, así que ningún paquete defectuoso puede retrasar la detección temprana del final de la pausa.
- **Diálogo de detalles „Omitidos ↗“ al que se puede hacer clic, debajo de „Añadidos“ (`src/steam_idle/app.py`):**
  - Un clic en **`X omitidos ↗`**, justo debajo de la tarjeta **Añadidos** en **🎁 Free Packages**, abre un resumen con búsqueda y filtro por categoría que muestra **todos** los paquetes omitidos con su AppID/SubID, categoría (**✖ Rechazado (3×)**, **🔒 Requiere juego base**, **– Sin SubID gratis**, **● Ya lo tienes**), motivo exacto y hora.
  - Incluye **doble clic / `Enter`** para abrir la página del paquete en la tienda de Steam, además de los botones de un clic **↻ Reintentar selección** y **↻ Reintentar todos los rechazados**.

## [0.3.0] – 2026-12-14

### Añadidos
- **Registro de depuración continuo y configurable (`src/steam_idle/debug_log.py`):**
  - **Tres niveles de registro** que se eligen en **Ajustes → Extras** y directamente en la barra de la pestaña **📜 Registro** (se aplican de inmediato y se guardan en `config.json`):
    - **Apagado (`off`):** no escribe absolutamente nada en el disco (no se crea ningún archivo de registro).
    - **Solo lo importante (`important`, predeterminado):** anota el inicio y el fin de la sesión, cambios de ajustes y de lugar de guardado, cargas de la biblioteca, inicios, paradas, esperas y resúmenes, advertencias, errores y excepciones no controladas.
    - **Todo (`all`):** seguimiento completo de cada parte del programa (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` con HTTP de la tienda, reintentos, 429, SubID, reclamos y pruebas de pausa, `cleanup`, ganchos de excepciones `crash`/`tk`).
  - **Un único archivo continuo con líneas en blanco entre sesiones:** todo se añade a `steam_idle.log` (nunca se sobrescribe al reiniciar); cada inicio inserta **3 líneas en blanco** y un encabezado claro de la sesión (versión, PID, sistema, Python, nivel, carpeta de datos).
  - **Los secretos se tachan solos:** las claves de la Web API de Steam, `sessionid`, `steamLoginSecure` y los tokens de Steam sin procesar se reemplazan siempre (`<REDACTED>`) antes de escribirse en el disco o mostrarse en la ventana.
  - **Barra mejorada en la pestaña 📜 Registro:** cambio de nivel en vivo, casilla opcional **Mostrar aquí los detalles de depuración** (para ver las líneas `[DEBUG/...]` en la ventana), ruta y tamaño del archivo en vivo, y los botones de un clic **📄 Abrir archivo de registro**, **📂 Abrir carpeta**, **🧹 Vaciar ventana** y **🗑 Vaciar archivo**.

## [0.2.9] – 2026-12-14

### Corregido
- **El inicio de sesión del mininavegador captura las cookies en Microsoft Edge de Windows 11 (`src/steam_idle/steam_login.py`):**
  - En Windows 11, el relanzador de compatibilidad de Edge creaba un proceso hijo (`--edge-skip-compat-layer-relaunch`) y cerraba el PID inicial tras ~0.3 s; por eso `capture_steam_login()` informaba “cancelado” mientras la ventana de inicio de sesión seguía abierta, y las cookies nunca se capturaban tras iniciar sesión.
  - Ahora pasa `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` y `--no-service-autorun`, comprueba por CDP (`/json/list` y WebSocket) si el mininavegador sigue vivo en vez de fiarse del PID inicial, cierra la instancia aislada de forma limpia con `Browser.close` de CDP (sin dejar procesos huérfanos y guardando bien las cookies), quita un bloqueo viejo de `steam_login_profile` antes de empezar y abre la portada normal de la tienda de Steam en vez de `/account/licenses/` antes de cerrarse solo.

## [0.2.8] – 2026-12-14

### Añadidos
- **Mini-navegador de inicio de sesión Steam integrado y renovación automática cada 24 h (`src/steam_idle/steam_login.py`):**
  - **Botón de un clic `🌐 Steam Login`** en **🎁 Free Packages** y **Ajustes** – ya no hace falta sacar `sessionid` y `steamLoginSecure` manualmente con F12.
  - Abre un mini-navegador limpio (Edge/Chrome/Brave) directamente en `store.steampowered.com/login/` con perfil aislado (`steam_login_profile`), captura y verifica ambas cookies automáticamente y se cierra solo.
  - **Renovación nocturna automática de 24 h:** Al marcar “Recordarme”, la pipeline renueva en segundo plano (`--headless=new`) las cookies caducadas sin interrupciones. Incluye botón para borrar el perfil.

## [0.2.7] – 2026-12-14

### Añadidos
- **Resaltado de fila al hacer clic y doble clic para abrir la página de Steam (`VirtualTable`):**
  - Hacer clic en cualquier fila en **🎁 Free Packages**, **⏱ Tiempo de juego** o **🏆 Logros** resalta la fila completa de izquierda a derecha (`#2e5c8a`) y sigue al juego al desplazarse o reordenar.
  - Hacer doble clic (o `Enter`) abre directamente la página de Steam Store correspondiente (`/app/<appid>/` o `/sub/<subid>/`).

### Corregido
- **Cierre `UnicodeEncodeError: 'charmap'` del worker en el `.exe` (`entry.py` y `worker.py`):** Fuerza UTF-8 (`errors="replace"`) en `stdout`/`stderr` para que nombres de logros con caracteres Unicode/emojis nunca vuelvan a lanzar una ventana de error.
- **Cobertura completa del 100 % en el escaneo Free Packages:** Usa el orden determinista `Released_DESC` para eliminar los 15–35 % de duplicados de paginación por Relevancia y actualiza cachés antiguas incompletas automáticamente.
- **Aviso no bloqueante al expirar la sesión nocturna y renovación automática de `sessionid`:** Comprueba `verify_session()` antes de detenerse y muestra el aviso integrado sin congelar la interfaz.

## [0.2.6] – 2026-12-14

### Corregido
- **El escaneo de Free Packages ya no se detiene tras unos pocos miles de elementos (`src/steam_idle/freepackages.py`):**
  - **Reanudación automática ante `HTTP 429` con cuenta regresiva:** Guarda la caché de inmediato, ajusta el ritmo adaptivamente (`0,4 s` base), espera automáticamente el límite de Steam (`15 s → 30 s → 60 s …`) con cuenta regresiva en vivo y continúa hasta el 100 %.
  - **Recuperación ante `5xx`, `IncompleteRead` y páginas vacías:** Captura `http.client.HTTPException`, reintenta errores transitorios de red/JSON y páginas vacías a mitad del catálogo sin cerrar el escaneo silenciosamente.

## [0.2.5] – 2026-12-14

### Añadidos
- **Actualización automática (al iniciar y en ejecución) + Modo Espera / Pausa para nuevos juegos:**
  - **Biblioteca siempre fresca al iniciar:** Presionar **▶ Iniciar** en **⏱ Tiempo de juego** o **🏆 Logros** recarga siempre la biblioteca de Steam (incluyendo el progreso de logros).
  - **Autoactualización periódica (`auto_refresh_minutes`, por defecto `3 min`, `0 = desactivado`):** Mientras está activo o en espera, actualiza la biblioteca en segundo plano y encola automáticamente los nuevos juegos.
  - **Despertar automático desde Free Packages:** Cuando **🎁 Free Packages** añade nuevos juegos, una actualización automática despierta al instante **🏆 Logros** y **⏱ Tiempo de juego**.
  - **Modo Espera / Pausa (`watch_for_new_games`, activado por defecto):** Al terminar todos los juegos abiertos, entra en **⏸ Espera** (insignia ámbar + cuenta regresiva) aguardando nuevos juegos hasta presionar **■ Detener** manualmente. **Recargar** también funciona en directo.

## [0.2.4] – 2026-12-14

### Añadidos
- **Tablas virtualizadas completas (`src/steam_idle/virtual_table.py`) – TODOS los paquetes desplazables a 60 FPS:**
  - **🎁 Free Packages:** Se eliminó por completo el límite anterior de 450 filas visibles. Todos los paquetes cargados e importados (10,000–66,000+ entradas) aparecen ahora en la lista desplazable – Activos → todos Pendientes → todos Añadidos/Omitidos → todos Ya en biblioteca – con nueva columna de posición **`#`** e indicador en vivo del rango visible.
  - **⏱ Tiempo de juego y 🏆 Logros:** La tabla de la biblioteca también usa `VirtualTable` para mantener 60 FPS incluso con más de 10,000 títulos.
  - **Caché de propiedad local:** Las lecturas de `packageinfo.vdf` se almacenan en caché durante 30 s para que la carga en vivo de más de 66,000 paquetes nunca trabe la interfaz.

## [0.2.3] – 2026-12-14

### Añadidos
- **ETA adaptativa en los 3 modos (`eta.py` + `eta_stats.json`):**
  - **⏱ Tiempo de juego:** Duración restante y fecha/hora de finalización tanto antes de iniciar como en vivo, considerando el grupo de 32 ranuras (o `∞` en modo infinito).
  - **🏆 Logros:** Usa logros abiertos, retraso configurado y sobrecarga real aprendida (`aprox.` → `aprendiendo` → `preciso`).
  - **🎁 Free Packages:** Tarjeta **ETA** con estimación inicial, protección contra picos en los primeros 90 s y aprendizaje del ritmo real a lo largo de horas/días guardado en `eta_stats.json` + ETA de escaneo en vivo.

## [0.2.2] – 2026-12-13

### Añadidos
- **Grupo compartido de 32 ranuras de Steam (`SteamSlotPool`) e Iniciar / Detener totalmente independientes:**
  - **⏱ Tiempo de juego**, **🏆 Logros** y **🎁 Free Packages** se pueden iniciar y detener ahora por separado: detener uno ya no detiene a los demás, y Tiempo de juego + Logros pueden funcionar a la vez compartiendo el límite fijo de Valve de 32 procesos sin chocar con el mismo AppID.
  - **Aviso de las 32 ranuras** en vivo, en los ajustes y en la cabecera, en cuanto la suma llega a `32 / 32` (p. ej. `31 Tiempo de juego + 1 Logros`): cualquier otro juego real que abras en Steam no sumará tiempo de juego.
- **Horas ilimitadas por pasada (`hours_per_game = 0`) y modo sin fin:**
  - Con **Máx. de horas por pasada** en `0` se desactiva ese límite y solo cuenta **Tiempo de juego objetivo** (cada juego va directo al objetivo + 6 min).
  - Con **Máx. de horas por pasada** y **Tiempo de juego objetivo** en `0`, el idle sigue sin fin (`∞`) hasta que lo detengas, con un aviso claro en los ajustes de que los juegos no rotarán solos.
- **Cargar TODOS los paquetes gratis en tiempo real + caché permanente en el disco (`Documents\Steam Idle Automation\free_cache.json`):**
  - Carga **todos** los paquetes gratis que coinciden (¡sin el límite de 250!) en páginas de 100, obtiene los logros en vivo, reordena la tabla de mayor a menor mientras llegan títulos con más logros, recupera la caché al instante tras reiniciar o cambiar de filtro y permite pausar y continuar (`⚡ Cargar TODO` / `🔄 Volver a escanear`).
  - La recogida funciona ahora de forma continua (`free_batch_size = 0` por defecto) directamente desde el catálogo ordenado en vivo mientras entran páginas nuevas; en vez de `Batch x/50` hay una barra de progreso total para todos los paquetes que coinciden.

### Modificada
- **Eliminada la antigua casilla “Desbloquear logros” de Extras:** Tiempo de juego y Logros quedan completamente separados en sus propias pestañas.

## [0.2.1] – 2026-12-13

### Añadidos
- **Prueba automática de la pausa (`free_cooldown_probe_enabled`, cada 60 s por defecto):**
  - Ajustable en **Ajustes → 🎁 Free Packages – Proceso automático y pausa**: durante la pausa móvil de Valve de 50 por hora, prueba el primer paquete rechazado cada N segundos (60 s por defecto). Si queda lugar antes (p. ej. porque habías añadido paquetes en un navegador o con SteamDB), la recogida sigue de inmediato en vez de esperar los 61 minutos completos.
- **Tras la pausa se vuelve a empezar desde el principio, sin perder nada (`probe_cooldown_ready` y `rejected_items`):**
  - Cada paquete rechazado durante la pausa o justo antes (por el límite explícito o por rechazos HTTP 500 seguidos) se conserva y, al terminar la pausa, se reintenta desde el índice 0 por número de logros de mayor a menor; ningún juego se queda atrás.

### Modificada
- **🎁 Free Packages pasa al Resumen como tercera vista (`⏱ Tiempo de juego` | `🏆 Logros` | `🎁 Free Packages`):**
  - Navegación principal más limpia (`Resumen`, `Ajustes`, `Registro`) y una sección de Free Packages compacta con búsqueda y filtros, que deja el máximo espacio para la tabla en vivo de 6 columnas.
- **La sesión web y los ajustes del proceso automático pasan a Ajustes:**
  - `sessionid` / `steamLoginSecure`, `✔ Probar sesión`, guardado de cookies, límites de lote, pausa y espera, intervalo de la prueba automática y etapas del proceso están ahora ordenados en **Ajustes**, a un clic con **⚙ Sesión y proceso**.

## [0.2.0] – 2026-12-13

### Añadidos
- **Resumen detallado en vivo en la pestaña 🎁 Free Packages:**
  - Tabla completa de 6 columnas con colores (`Juego / Paquete`, `App / SubID`, `🏆 Logros`, `Origen`, `Estado`, `Detalle / Motivo`) que se actualiza en vivo (`○ En espera` → `⏳ Comprobando…` → `▶ Añadiendo…` → `✔ Añadido` / `● Ya lo tienes` / `⏸ Pausa` / `– Omitido` / `✖ Error`), con barra de progreso del lote y una cuenta atrás bien visible durante la pausa.
- **🏆 Primero los que tienen más logros (`achievements_desc`, predeterminado en las plantillas de logros):**
  - Obtiene en ~2 s el número exacto de logros de los paquetes gratis que aún no tienes (`IPlayerService/GetTopAchievementsForGames/v1` en lotes de 100 con clave API, o `GetGlobalAchievementPercentagesForApp/v2` público en paralelo sin clave) y ordena los candidatos estrictamente de mayor a menor, para reclamar primero los juegos con más logros.
- **✔ Botón para probar la sesión y comprobación automática al iniciar (`verify_session`):** confirma tus cookies `sessionid` + `steamLoginSecure` en `store.steampowered.com/account/licenses/`, muestra el nombre de tu cuenta y renueva `g_sessionID` automáticamente.

### Corregido
- **Sesión real con `CookieJar`:** corrige el bucle 302 que impedía leer las páginas de Steam y resolver `AddFreeLicense(subid)`.
- **Detección confiable del cooldown (50/h):** detecta HTTP 429, códigos 53/84, mensajes de límite y 3 rechazos seguidos sin marcarlos como descartados permanentes.

## [0.1.9] – 2026-12-13

### Añadidos
- **Pestaña 🎁 Free Packages y proceso automático (funciona siempre en segundo plano; nunca se pausa como una pestaña del navegador):**
  - **Búsqueda detallada de paquetes gratis en la tienda de Steam, con filtros:**
    - Plantillas de 1 clic: **📦 TODOS los paquetes** (~66k+), **🎮 Todos sin demos** (~29k+), **🏆 Sin demos + logros** (~10k+) y **🎯 Juegos + logros** (~7.6k+).
    - Casillas por tipo (`Juegos`, `Demos`, `DLC`, `Software / Herramientas`, `Bandas sonoras`, `Mods`), filtros por función (`Solo con logros de Steam`, `Solo con tarjetas`, `Omitir los que ya tienes`), búsqueda opcional por palabra, orden (`Relevancia`, `Más nuevos primero`, `Mejor valorados`) y una tabla de vista previa en vivo.
  - **Importación de SteamDB / SubID:** pega SubIDs o el script de `https://steamdb.info/freepackages/`; el programa extrae los SubIDs y omite los paquetes que ya tienes directamente con `appcache/packageinfo.vdf` (<10 ms).
  - **Recogida con `AddFreeLicense` que respeta el límite:** cumple el límite de Valve de 50 paquetes gratis por hora, con tamaño de lote ajustable (45 por defecto), pausa (61 min por defecto), espera entre peticiones, manejo de HTTP 429 y guardado en `claimed_free.json`.
  - **Proceso automático de principio a fin:** encadena **1. Añadir paquetes gratis → 2. Recargar la biblioteca → 3. Desbloquear logros → 4. Tiempo de juego en idle**, con un **bucle continuo** opcional que espera la pausa de cada hora en segundo plano y toma solo el siguiente lote.
  - **La sesión web de Steam se trata con privacidad ante todo:** por defecto `sessionid` y `steamLoginSecure` solo están en la memoria RAM (nunca en el registro ni en `config.json`, salvo que actives *Guardar cookies*).

## [0.1.8] – 2026-12-13

### Añadidos
- **Limpieza automática de restos de Steam (`cleanup_steam_leftovers`, activada por defecto):**
  - Cuando un proceso termina con un juego **no instalado** (sin `appmanifest_<appid>.acf` en ninguna biblioteca de Steam), la app limpia sola la carpeta vacía `steamapps/shadercache/<appid>` (0 archivos) y la clave huérfana del registro `HKCU\Software\Valve\Steam\Apps\<appid>` que creó Steam; los juegos realmente instalados y las cachés con contenido nunca se tocan.
- **Botones de mantenimiento de Steam de un clic en los ajustes:**
  - **🧹 Limpiar ahora los restos de Steam** quita las carpetas vacías de caché de sombreadores y las claves huérfanas del registro que se hayan acumulado en todas las bibliotecas de Steam.
  - **🔄 Reiniciar Steam** reinicia el cliente de forma limpia (`steam.exe -shutdown` → se abre de nuevo sin cerrar la sesión) y elimina al momento esa rareza de Steam de mostrar como “instalado” lo que solo está en su memoria.
- Un consejo claro (en el resumen, en los ajustes y en el registro tras una ejecución) explica que los juegos no instalados que Steam muestra por un rato como “instalados” ocupan 0 bytes en el disco y vuelven a la normalidad al reiniciar Steam.

### Modificada
- Los procesos en segundo plano ya no establecen `SteamOverlayGameId`, evitando que Steam Overlay se enganche innecesariamente.

## [0.1.7] – 2026-12-13

### Añadidos
- **API Key y SteamID64 opcionales (funciona al instante sin configuración):**
  - Sin clave de Steam Web API, la app detecta automáticamente la cuenta activa en `config/loginusers.vdf` (o `userdata/`), carga la biblioteca desde el cliente local de Steam y lee los logros en caché de `appcache/stats/*.bin` en menos de 1 s.
  - Con API key configurada, permanece activa en **modo híbrido** (Web API + caché local) para tiempos en la nube precisos y recuento completo de logros.
- Indicador de **Modo activo**, diálogo **ℹ️ Pros y contras** en Ajustes y tabla comparativa en `README.md`.

### Modificada
- El primer inicio ya no obliga a abrir la pestaña de Ajustes si no hay API key: la biblioteca local carga automáticamente.

## [0.1.6] – 2026-12-13

### Añadidos
- Ajuste independiente **Juegos a la vez (1–32)** para el modo de logros (`achievements_max_parallel`, por defecto: **1**), totalmente separado del límite de tiempo de juego.
- La vista previa en vivo, el diálogo de confirmación y la tarjeta **En ejecución** ahora muestran el límite propio del modo de logros.

## [0.1.5] – 2026-12-13

### Corregido
- Al presionar **Iniciar (Start)** en la vista **🏆 Logros** ahora se inicia directamente el modo de logros (en lugar de volver a tiempo de juego) y la etiqueta del botón se adapta automáticamente.
- Se añadió una vista previa en vivo en **Ajustes → Ritmo de logros** para aclarar de inmediato `Máx. por juego (0 = todos)` y `Espera (seg.)`.
- El modo de tiempo de juego con logros activados ahora omite juegos sin logros pendientes y los logros protegidos por servidor ya no impiden marcar juegos como completados.

## [0.1.4] – 2026-12-13

### Añadidos
- Un **resumen de logros** completo junto al de tiempo de juego, que se cambia directamente en la pestaña Resumen (**⏱ Tiempo de juego** | **🏆 Logros**):
  - Muestra todos los títulos de tu biblioteca: primero los que están en marcha, luego los que tienen logros pendientes (los más cercanos al 100 % primero), los terminados (100 %), los que no tienen logros, los excluidos y los filtrados, con `desbloqueados / total`, barra de progreso por juego y estado.
  - Barra de progreso total de logros para todos los juegos contados que tienen logros, con los juegos terminados y el total `desbloqueados / total`.
  - El número de logros de toda tu biblioteca se carga solo en segundo plano con la API por lotes de Steam (`IPlayerService/GetTopAchievementsForGames/v1/`), y la tabla y el progreso se actualizan en vivo con cada logro desbloqueado.
- **Mostrar lista** se adapta ahora a la vista activa (la cola de tiempo de juego o los juegos con logros pendientes y cuántos faltan).

### Modificada
- **🏆 Solo logros** omite automáticamente los juegos ya al 100 % (y los de 0 logros) sin lanzar procesos innecesarios y cambia automáticamente a la vista **🏆 Logros**.

## [0.1.3] – 2026-12-13

### Añadidos
- Ritmo configurable para logros (tanto en **Solo logros** como al acumular horas):
  - **Máx. por juego** (`--achievements-max`, `0 = todos`): limita cuántos logros se desbloquean por juego en cada ejecución; los juegos con logros pendientes no se marcan como completados en `achievements_done.json`.
  - **Espera (seg.)** (`--achievements-delay`, `0 = instantáneo`): espera los segundos indicados entre cada logro y llama a `StoreStats()` tras cada desbloqueo para obtener marcas de tiempo distintas, respondiendo al instante al detener.
- **Carpeta de datos** compartida y seleccionable en Ajustes (por defecto: `Documents\Steam Idle Automation`, compartida entre instalador, `.exe` portátil y código fuente), con opciones **Documentos (compartida)**, **Junto al programa (portátil)**, **AppData** y **Carpeta personalizada…** con botones **Examinar** y **Abrir**, e importación automática inicial.

### Modificada
- La pestaña de Ajustes ahora tiene desplazamiento vertical para que Guardar y Restablecer sean siempre accesibles en pantallas pequeñas o con alto DPI.

## [0.1.2] – 2026-12-13

### Corregido
- Los logros ahora funcionan con copias de `steam_api64.dll` del SDK 1.35–1.49 que no exportan `SteamAPI_SteamUserStats_v011` ni `SteamUserStats()`: el envoltorio ahora obtiene `ISteamUserStats` mediante `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` usando la versión ABI exacta detectada en los exports de la DLL.
- `load_stats()` ahora espera hasta recibir el estado real de logros del usuario desde Steam (no solo el recuento), reintenta `StoreStats()` una vez tras procesar callbacks si hace falta y omite DLLs antiguas sin API plana en la búsqueda automática.

## [0.1.1] – 2026-12-13

### Corregido
- El flujo de publicación de Windows ahora ejecuta las pruebas rápidas de los ejecutables mediante `python packaging/build.py --smoke-test` (`subprocess.run`) en lugar de PowerShell, garantizando que el `.exe` portátil y el `Setup.exe` se suban correctamente a GitHub Releases.

## [0.1.0] – 2026-12-13

### Añadidos
- Lector local de la caché del cliente de Steam (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` y `userdata/<id>/config/localconfig.vdf`): encuentra licencias gratuitas, juegos sin jugar o con pocos minutos y aplicaciones/herramientas que la Steam Web API omite, junto con su tiempo de juego local real y datos de logros.
- Ejecutables de Windows listos para usar – sin necesidad de instalar Python:
  - **Portable** (`SteamIdleAutomation-v0.1.0-portable.exe`): un único `.exe` independiente que guarda la configuración, el progreso y el registro junto a sí mismo.
  - **Instalador** (`SteamIdleAutomation-v0.1.0-setup.exe`): instalador Inno Setup con entrada en el menú Inicio, acceso directo opcional en el escritorio, desinstalador y almacenamiento limpio en `%APPDATA%\Steam Idle Automation`.
- Detección automática de `steam_api64.dll` en tus juegos de Steam instalados (prefiriendo una DLL moderna de 64 bits con soporte de logros; una DLL colocada manualmente junto al programa sigue teniendo prioridad).
- Ícono de la aplicación (`assets/icon.ico`), script de compilación local (`packaging/build.py`) y compilación automática para Windows en GitHub Actions.

### Modificada
- Los ejecutables empaquetados inician los procesos en segundo plano mediante `--worker` en lugar de `python -m steam_idle.worker`.
- El resumen de la biblioteca en el registro ahora cuenta todas las aplicaciones y herramientas detectadas localmente, no solo las instaladas.

## [0.0.9] – 2026-12-13

### Añadidos
- Más fuentes: licencias gratuitas (`include_free_sub`), títulos aún no revisados por Valve, todas las apps/herramientas/programas instalados en cualquier carpeta de biblioteca de Steam y tus propios AppID.
- Filtros en la vista general: Juegos, Gratis, Apps y herramientas, AppID propios, además de una búsqueda por nombre. Solo se ejecutan los títulos que pasan los filtros.
- Botón 🔄 Recargar; la biblioteca se carga automáticamente al abrir la ventana.

### Modificada
- La vista general muestra siempre toda la biblioteca: tipo, horas (jugadas / objetivo), progreso en porcentaje y estado (en ejecución, en espera, abierto, terminado, excluido, filtrado) de cada título. Los títulos en ejecución aparecen primero.
- La barra de progreso global abarca ahora toda la biblioteca (los títulos excluidos y filtrados no cuentan).

### Corregido
- Un mensaje de error al cargar la biblioteca podía cerrar la ventana en lugar de mostrarse.

## [0.0.8] – 2026-12-13

### Añadidos
- Botón “🏆 Solo logros”: desbloquea todos los logros de cada juego que los tenga, sin acumular tiempo de juego. Cada juego se abre solo unos segundos, hasta el número configurado a la vez. La lista de exclusión sigue activa; los juegos sin logros se omiten.
- Archivo de progreso propio `achievements_done.json`; la lista de terminados muestra los logros desbloqueados por juego y el registro el total de la ronda.
- Opción del worker `--achievements-only`.

## [0.0.7] – 2026-12-13

### Modificada
- “Omitir a partir de” es ahora el **tiempo de juego objetivo**: cada juego solo corre hasta superar ligeramente el objetivo (+6 minutos de margen), p. ej. 12.5 h jugadas y objetivo 13 h → corre 0.6 h. “Horas por juego” es ahora el límite de una ronda.
- La cola empieza por los juegos más cercanos al objetivo. La lista muestra cuánto correrá cada juego y la estimación del tiempo restante usa la duración de cada juego.
- Un juego cortado por el límite no se marca como terminado y continúa en la siguiente ronda.

## [0.0.6] – 2026-12-13

### Añadidos
- Vista general en directo: tabla de juegos en ejecución con estado, tiempo transcurrido, tiempo restante y barra de progreso; tarjetas de en ejecución, en espera, terminados y tiempo restante total; barra de progreso global; listas “A continuación” y “Terminados en esta ronda”.
- Diseño oscuro moderno con pestañas (Vista general, Ajustes, Registro).

### Modificada
- Los ajustes están agrupados y explicados; el campo AppID de prueba indica claramente que es solo para el botón Prueba, y la vista general explica que Iniciar carga toda la biblioteca automáticamente.

## [0.0.5] – 2026-12-13

### Añadidos
- Interfaz gráfica (`start.bat`): campos para la clave API (oculta), SteamID64, horas por juego, juegos a la vez, límite de horas, lista de exclusión, logros e idioma; botones Probar, Mostrar lista, Iniciar, Detener y Restablecer la lista de terminados; registro en vivo y línea de estado.
- Carga de la biblioteca mediante `IPlayerService/GetOwnedGames`, incluidos los juegos free-to-play jugados, con mensajes claros ante una clave errónea o un perfil privado.
- Cola de hasta 32 juegos simultáneos que omite juegos terminados, excluidos y muy jugados; progreso guardado en `done.json`, ajustes en `config.json`.
- Duración total estimada en la vista de lista.
- Cierre limpio de todos los juegos al detener y al cerrar la ventana.
- Archivos de registro `steam_idle.log` (interfaz) y `test_worker.log` (script de prueba).

## [0.0.4] – 2026-12-13

### Añadidos
- Proceso en segundo plano `steam_idle.worker`: se registra en Steam con el AppID de un juego mediante `steam_api64.dll` (ctypes), se ejecuta durante un tiempo definido y se cierra limpiamente.
- Compatibilidad con varias versiones del SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 y el acceso antiguo; `RequestCurrentStats` opcional).
- Desbloqueo opcional de todos los logros (`--achievements`, desactivado por defecto).
- Detención mediante archivo de parada, vigilancia del proceso padre o Ctrl+C.
- `test_worker.bat`: prueba con doble clic con el AppID 480 (Spacewar) durante 2 minutos.
- Pruebas automáticas con bibliotecas de Steam simuladas y un flujo de pruebas.

## [0.0.3] – 2026-12-13

### Corregido
- El flujo de publicación ahora descarga el código con git directamente, porque `actions/checkout` no admite repositorios SHA-256.

## [0.0.2] – 2026-12-13

### Añadidos
- Estructura del proyecto: README, licencia MIT, `.gitignore`, registro de cambios.
- Flujo automático de publicación y paquete (GitHub Actions).
- Guía de instalación y hoja de ruta.
- Traducciones del README y del registro de cambios a 16 idiomas (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Añadidos
- Primer commit: el repositorio con su README.
