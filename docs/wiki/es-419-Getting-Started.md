# Primeros pasos

## El primer inicio en 4 pasos

1. **Abre Steam** e inicia sesión.
2. **Abre Steam Idle Automation.** Tu cuenta se detecta sola (`loginusers.vdf`) y tu biblioteca se carga desde la caché local de Steam – sin clave API.
3. **Prueba:** presiona **Prueba (2 min)**. En tu lista de amigos de Steam debería aparecer “Jugando a Spacewar” (AppID 480, el juego de prueba gratuito de Valve). Si es así, todo funciona.
4. **Inicia:** elige ⏱ **Tiempo de juego** o 🏆 **Logros** y presiona **▶ Iniciar**.

Puedes cerrar la ventana cuando quieras. Los juegos en marcha se detienen limpiamente y el siguiente inicio continúa donde lo dejaste.

## Asistente de configuración: los ajustes más importantes, paso a paso (2.9.1)

- **En el primer inicio** hace una pregunta tras otra, en nueve pasos cortos: idioma, cuenta de Steam, tiempo de juego, aspecto, celular, IA, imágenes y qué ocurre al cerrar la ventana. Las buenas sugerencias ya están elegidas o marcadas como “recomendado”.
- **Nada es obligatorio:** “Omitir” lo cierra en cualquier momento y todo se puede cambiar después en los ajustes. A quien ya usa el programa no se le molesta. Lo encuentras de nuevo cuando quieras en los ajustes, en “General”.

## Las pestañas

| Pestaña | Qué hay |
|---|---|
| 📊 Resumen | las listas de Tiempo de juego y Logros, progreso, tiempo restante, iniciar/detener |
| 🎁 Paquetes gratis | buscar y reclamar paquetes gratis, lista de deseados, claves |
| ⚙ Ajustes | todo lo ajustable, más herramientas (partidas guardadas, espacio en disco, colecciones …) |
| 📜 Registro | lo que hace el programa ahora, archivo de registro, límites del registro |

## ¿Con o sin clave API?

| | sin clave (local) | con clave *(recomendado)* |
|---|---|---|
| Instalación | ninguna | clave gratis, 1 minuto |
| Perfil privado | funciona | *Detalles de juegos* debe ser público |
| Tiempos de juego | los sincronizados en esta PC | tiempos exactos en la nube de todas las PC |
| Número de logros | solo juegos en caché de Steam | todos los juegos, al instante |
| Idle / desbloqueo | idéntico | idéntico |

**Obtener una clave:** abre <https://steamcommunity.com/dev/apikey>, inicia sesión, escribe `localhost` como dominio, marca la casilla y presiona **Registrar**. Copia la clave de 32 caracteres en *Ajustes → Clave API* y presiona **Guardar**. Tu SteamID64 de 17 dígitos se rellena solo.

> 🔐 Trata la clave como una contraseña: nunca en un chat ni en una captura.

## Buenos ajustes iniciales

- **Tiempo objetivo:** cuántas horas debe alcanzar cada juego (p. ej. 26). Los juegos que ya lo superan se omiten.
- **Juegos a la vez:** hasta 30 (Steam permite 32 por cuenta; el programa te deja 2 libres).
- **Lista de exclusión:** deja en ella los juegos con antitrampas.

Detalles de cada campo: [Referencia de ajustes](es-419-Settings-Reference).

## Nudo vivo en la vista general (4.0.0)

- **Un vistazo dice qué está en marcha:** cada juego en marcha es un punto de luz que recorre los alambres de acero, naranja para las horas y azul para los logros. Un punto verde está en camino mientras se agregan paquetes gratuitos. Mientras haya algo en marcha, el propio nudo se mece en el espacio; si no, queda quieto como acero frío y no consume cálculo.
- **Las novedades como luz:** cada logro nuevo lanza un anillo de luz azul por todo el nudo, cada paquete gratuito nuevo uno verde.
- **Tú eliges:** en la configuración, en “Diseño”, el nudo puede moverse, quedarse quieto o desactivarse. En una ventana pequeña pasa a la tarjeta “En marcha ahora”, así la lista no pierde ninguna fila.

## La nueva ventana va fluida (2.0.7)

- **Diseños y páginas:** un diseño nuevo ya no congela la ventana. Lo que ves cambia al instante y el resto le sigue. Las páginas y los menús se abren sin animación lenta, y los grupos grandes de ajustes se construyen poco a poco.
- **Luz giratoria:** un cometa lento ahora se desliza de forma uniforme en lugar de avanzar a tirones.
- **Listas:** todos los juegos en marcha se ven en verde. Un clic en un espacio vacío quita la selección, y esta sigue en su juego cuando la lista se acorta o se alarga. Intro abre el juego seleccionado, el menú del juego avisa si falta una licencia y se confirma la copia de un AppID.
