# Free Packages 🎁

Steam regala a menudo juegos, DLC y herramientas («licencias gratuitas»). El programa las encuentra y las añade a tu cuenta – como un coleccionista que recorre la tienda y recoge cada muestra gratis.

## Inicio de sesión

Para reclamar hace falta sesión en la tienda de Steam (cookies `sessionid` + `steamLoginSecure`).

1. Pestaña 🎁 → **🌐 Iniciar sesión en Steam**. Se abre una pequeña ventana de navegador (Edge/Chrome/Brave).
2. Inicia sesión como siempre (Steam Guard incluido). La ventana se cierra sola.
3. En Windows, las cookies se guardan en el **Administrador de credenciales de Windows** (entrada `SteamIdleAutomation/FreePackagesCookies`), no en texto plano. *Recordarme* las renueva cada 24 horas en segundo plano.

## Búsqueda y filtros

- Tipos: juegos, demos (desactivadas por defecto), DLC, software, bandas sonoras, mods.
- Solo con logros (activado), solo con cromos, término de búsqueda.
- **Solo regalos** (`free_only_promos`): solo ofertas -100 % por tiempo limitado, sin free-to-play.
- **Solo lista de deseados**, omitir ignorados, omitir lo que ya tienes.
- Pegar una lista de SubIDs de **SteamDB**.

## Comprobaciones antes de reclamar (3.0.5)

El programa pregunta a Steam qué tienes, qué está en tu lista de deseados e ignorados, y omite paquetes que Steam rechazaría igualmente (DLC sin juego base, sin página de tienda). Ahorra tiempo y activaciones.

**DLC, bandas sonoras y mods (3.3.5):** el juego base sale de los datos de la tienda de Steam o, en los mods de la comunidad, de la página de la tienda. Steam rechaza un paquete así sin su juego base con un HTTP 500 vacío; el programa comprueba entonces la tienda, omite el paquete para siempre (*needs the base game …*) y no lo cuenta como señal de cooldown.

## El límite de Steam

Steam permite unas **30 activaciones cada 90 minutos** (ventana móvil). El programa las cuenta (`free_window_limit` / `free_window_minutes`, ajustables) y espera durante la pausa (91 minutos por defecto) en vez de saturar a Steam.

## Errores explicados

Cada respuesta de Steam (los 84 códigos de resultado de compra) se muestra en lenguaje claro, agrupada (límite, ya en posesión, bloqueo regional, …). **HTTP 403 con sesión válida** = paquete bloqueado, se omite. Tras 3 rechazos confirmados, un paquete se omite solo (`free_max_item_rejections`). Clic derecho › *Omitir* / *Reintentar* a mano.

**Sin internet (3.3.1):** si no se puede contactar con Steam, no cuenta como rechazo. El programa muestra *Sin internet*, espera a que vuelva la conexión y luego reintenta el mismo paquete. Así, un corte nunca provoca una pausa ni un salto automático.

## Pipeline automática

Tras reclamar, opcionalmente: recargar biblioteca → desbloquear logros → acumular tiempo → volver a empezar (`pipeline_*`). Todo en segundo plano.

## Vigilante (3.1.2)

Busca cada N horas nuevos regalos (`free_watch_hours`, 0 = desactivado) y los reclama (o solo avisa).

## Limpiar licencias gratuitas (3.1.3)

Lista las licencias gratuitas de tu cuenta con tipo (juego, demo, DLC, software) y logros. Quita las que no quieras (p. ej. todas las demos). **Los juegos con logros están protegidos** por defecto.
