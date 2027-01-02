# Preguntas y solución de problemas

## Preguntas

**¿Me pueden banear?**
Sí, puede pasar. La sección 4 del [Acuerdo de Suscriptor a Steam](https://store.steampowered.com/subscriber_agreement/) prohíbe los programas automatizados y pone el tiempo de juego simulado como ejemplo. Por eso Valve puede restringir o cerrar una cuenta, incluso sin aviso. Algunos juegos tienen además sus propias reglas. Usa el programa solo con **tu propia** cuenta y **nunca con juegos que tengan protección antitrampas**: ahí puede acabar en un baneo. Desbloquear logros viene desactivado de serie.

**¿El juego tiene que estar instalado?**
No. Solo es útil *un* juego instalado, porque se toma prestado su `steam_api64.dll` – e incluso eso ya no hace falta desde 0.7.3 (`steamclient64.dll` de Steam).

**¿Puedo jugar normalmente mientras tanto?**
Sí. Desde 0.7.2 el idle se pausa mientras juegas. Tus amigos pueden ver el juego en idle como “jugando”. Desde 1.5.2 también cuando juegas en otro dispositivo, p. ej. una Steam Deck.

**¿Puedo usar varias cuentas de Steam?**
Sí, desde la 1.5.9: *Ajustes → Cuentas de Steam* cambia sin contraseña entre las cuentas que Steam ya recuerda. Solo hay una cuenta conectada a la vez, así que solo una hace idle a la vez.

**¿Por qué 30 juegos y no más?**
Steam permite 32 a la vez por cuenta. 30 te deja margen.

**¿La PC tiene que seguir encendida?**
Sí, el tiempo solo cuenta mientras el programa se ejecuta. Para y continúa cuando quieras – el progreso se guarda.

**El programa Flutter para PC terminó**
Su última versión es la v2.2.8 y sigue disponible en [su propia página](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Una copia instalada sigue funcionando, pero ya no recibe actualizaciones. Los ajustes y el progreso son compartidos: instala el programa de esta versión y continúa. Las aplicaciones móviles siguen y vienen con cada versión.

**¿Adónde fue el programa cuando lo cerré?**
Con *Botón X de la ventana: seguir junto al reloj* sigue haciendo idle y queda como un pequeño ícono en el área de notificación, abajo a la derecha de la barra de tareas (quizá detrás de la flecha ^). Haz clic para ver el resumen; el menú vuelve a abrir la ventana o *Salir*. Se cambia en *Ajustes → Extras*.

**Encontré un error / un problema de seguridad.**
Errores: escríbenos, ver [Ayuda y contacto](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/es-419/SUPPORT.md). Problemas de seguridad: infórmalos en privado, ver la [política de seguridad](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/es-419/SECURITY.md).

**¿Puedo preguntar el estado a Claude, ChatGPT u otra IA?**
Sí: *Ajustes → Asistentes de IA (MCP)*, ver [Asistentes de IA](es-419-AI-Assistants).

**¿Qué idiomas habla el programa?**
El programa Python habla 17: inglés, alemán, francés, español, italiano, portugués (Brasil), neerlandés, polaco, ruso, ucraniano, turco, japonés, chino (simplificado y tradicional), coreano, árabe e hindi (1.4.0). Con *Ajustes → Idioma: Auto / System* sigue el idioma de pantalla de Windows y usa inglés si ese idioma falta. Un cambio se aplica tras reiniciar. **Cambia de idea cuando quieras:** en “Ajustes → Idiomas → Gestionar idiomas” descargas más idiomas con un clic o quitas los que no necesitas, sin otro Setup y sin administrador. Un idioma elegido que falta se descarga solo; eso se puede desactivar. (3.6.0) **35 idiomas en lugar de 17:** el programa habla ahora también Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Las aplicaciones para Android y iPhone y la extensión del navegador también, y cada idioma tiene su propio README. (3.6.3) **Lo pones y ya está:** deja un archivo de idioma en `languages` o una fuente en `fonts` y podrás elegirlos en el próximo inicio. Si lo borras, desaparece. No hay que cambiar nada más. (3.6.5)

## Problemas

| Problema | Solución |
|---|---|
| Dos actividades en directo en el iPhone, una de ellas congelada | Abre la app una vez y la anterior desaparece. (3.9.9) |
| Comprar las tarjetas que faltan: precio desconocido | La PC lee ahora poco a poco los precios de todas las colecciones que coinciden, esté o no abierto el celular. Pregunta lo bastante despacio para Steam, así que una lista larga tarda unas horas. Después de un reinicio sigue donde se quedó. (3.9.8) |
| La ventana no se puede mover después de encender un monitor | Regresa sola después de unos tres segundos. Si no: Esc y luego Windows + flecha izquierda. (3.9.4) |
| La ventana cubre toda la pantalla | **Salir de pantalla completa** – Volver a la ventana: este botón, F11, Esc, doble clic en la barra de título o arrastrar la barra de título. (3.7.7) |
| La prueba no muestra nada en Steam | ¿Steam abierto y con sesión? ¿Mismo usuario de Windows? Mira la pestaña 📜 Registro. |
| “Steam init failed” (código 3) | Steam no está abierto, o este juego lo rechaza (algunos juegos). Se omite. |
| “Problema de DLL” (código 2) | No se encontró el `steamclient64.dll` de Steam → revisa la carpeta de Steam en los ajustes, o pon `steam_library` en `game` e instala algún juego pequeño de Steam. |
| Solo ~600 juegos en vez de todos | Actualiza a 0.5.4+ (nuevos fragmentos appinfo de Steam). Añade una clave API para máxima precisión. |
| Tiempos de juego demasiado altos | Solo visual – corregido en 0.7.9. El número de Steam es correcto. |
| Free Packages: “rate limited” | Límite de Steam (≈30 cada 90 min). El programa espera solo. |
| Free Packages: HTTP 403 | Paquete bloqueado para tu cuenta/región; se omite. Si fallan *todos*: vuelve a iniciar sesión. |
| La ventana de inicio de sesión se cierra al instante | Actualización de Edge/Chrome; reintenta o usa otro navegador. |
| La ventana se congela en *Buscar actualización* (Python, 1.2.5–1.4.3) | Corregido en 1.4.4. Instala 1.4.4 una vez con el Setup de Windows de la página de versiones (no desde la ventana de actualización). |
| La comprobación del perfil de Steam vuelve a empezar por mi biblioteca una y otra vez | Corregido en 1.4.6: las respuestas siguen válidas al menos 7 días. *Temas y ajustes → Caché y catálogo de Steam* ③ muestra ambas etapas. |
| Número de logros demasiado alto durante una sesión (Python, hasta 2.1.7) | Corregido en 2.1.8. Solo se mostraba mal, no se desbloqueó nada de más. |
| La caché “Detalles de apps” solo tiene unas docenas de entradas | Normal: solo se llena cuando hace falta al canjear paquetes gratuitos, para apps que el catálogo de Steam no puede responder. |
| El celular no conecta | ¿Misma Wi-Fi? ¿Cortafuegos permitido? ¿Control activado? ¿Dirección correcta (no 127.0.0.1)? Fuera de casa: *Fuera de casa: por Cloudflare (sin VPN)* / Tailscale. |
| El navegador avisa del certificado | Normal (certificado autofirmado). Continúa una vez. |
| Defender / SmartScreen / el antivirus avisa (“Trojan”, “Wacatac”) | Falsa alarma: el programa no está firmado y está empaquetado con PyInstaller. Descárgalo solo de la página oficial de Releases y compara el SHA-256 que muestra. Luego *Permitir* en Seguridad de Windows y notifícalo en [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: “la app está dañada” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Registros

Pestaña 📜 Registro → *Abrir archivo de registro*. Pon el nivel en *Todo* (`debug_log_level: all`) para ver cada paso. Los secretos se ocultan solos, así que puedes enviar fragmentos, ver [Ayuda y contacto](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/es-419/SUPPORT.md).
