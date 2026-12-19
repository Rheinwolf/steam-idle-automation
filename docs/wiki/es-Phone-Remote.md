# Mando desde el móvil 📱

Controla el programa del PC desde tu móvil – sin nube, sin cuenta. El móvil habla directamente con tu PC.

## Dos formas

| | Página del navegador | App móvil |
|---|---|---|
| Instalación | nada – abrir la página, *Añadir a pantalla de inicio* | `.apk` Android / `.ipa` iPhone de la versión |
| Varios PC | no | sí |
| Notificaciones en segundo plano | limitadas | sí |

## Activar (PC)

*Ajustes → Mando desde el móvil → Activar.* Aparecen un **código QR**, un **código de emparejamiento de 8 caracteres** y las direcciones del PC. La primera vez en Windows: permite la pregunta del cortafuegos.

## Emparejar (móvil)

- **Navegador:** escanea el QR con la cámara (misma Wi-Fi).
- **App:** *Añadir PC → Escanear QR*.

## Instalar la app

- **Android:** descarga `SteamIdleAutomation-vX.Y.Z-Android.apk`, ábrelo y permite una vez *Instalar apps desconocidas*. Las actualizaciones se instalan encima.
- **iPhone:** descarga `…-iOS-unsigned.ipa` e instálalo con [Sideloadly](https://sideloadly.io/) y tu Apple ID gratuito. Apple deja funcionar estas apps 7 días; Sideloadly las renueva mientras se ejecuta en el PC.

## Qué puedes hacer

Resumen con progreso y tiempo restante; iniciar/detener Tiempo de juego, Logros y Free Packages; listas con búsqueda; iniciar un solo juego; cambiar juegos a la vez; leer el registro; recibir notificaciones (objetivo alcanzado, paquetes añadidos, sesión terminada). Los logros solo empiezan tras confirmarlo en el móvil.

**Alarma sin conexión:** si un PC no responde durante 30 minutos (15–240, ajustable por PC), el móvil te avisa una vez, y otra vez cuando vuelve.

## Seguridad

- **Desactivado por defecto.**
- Cada petición necesita el código; 10 códigos erróneos bloquean esa dirección un minuto. *Nuevo código* desconecta todos los móviles.
- **Cifrado (3.2.1):** HTTPS con un certificado que crea el propio PC. El QR lleva su huella, así que la app solo acepta *tu* PC (pinning) – nadie en la misma Wi-Fi puede escuchar. Desde 3.2.6 el certificado se crea con la biblioteca probada `cryptography`/OpenSSL.
- **Nuevo certificado:** nunca / en cada inicio (defecto) / cada X días o semanas. Los móviles emparejados lo adoptan solos.
- Un navegador avisa una vez por certificado (autofirmado) – es lo esperado.

## Fuera de casa

Instala [Tailscale](https://tailscale.com/) en el PC y el móvil y usa la dirección marcada *Tailscale* (100.x.x.x). No abras puertos en el router.

Desarrolladores: la API está descrita en [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).
