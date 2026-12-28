# Arquitectura

## Elección de la base
| Base | A favor | En contra |
|---|---|---|
| **Fedora KDE 45** | Plasma 6.8 solo Wayland, kernel y Mesa recientes, Btrfs y SELinux, imágenes oficiales con KIWI | Versiones de unos 13 meses de soporte; NVIDIA y Steam vienen de RPM Fusion |
| Ubuntu LTS | Soporte largo, NVIDIA sencillo | Gráficos más atrasados, depende de Snap |
| Debian estable | Muy estable | El hardware y los controladores nuevos llegan tarde |
| Orientadas a juegos (p. ej. CachyOS, Bazzite) | Ya optimizadas | Derivar de ellas añade una dependencia de terceros |

Se eligió Fedora por controladores actuales y porque el mismo sistema de construcción oficial permite añadir TONCEW como un solo paquete.
El rendimiento frente a otras bases no se ha medido.

## Piezas
- `nexus-desktop` (RPM): tema, fondo, panel centrado, comando `nexus`, servicio de Game Boost.
- ISO: descripciones KIWI oficiales, perfil `KDE-Desktop-Live`, más nuestro paquete. No se bifurcan.
- Reutilizado: Dolphin, Konsole, Ajustes, Discover, Firefox, Monitor del sistema y el instalador Anaconda.

## Game Boost
Detecta juegos de Steam (proceso `reaper SteamLaunch`) o envuelve un comando. Cambia el perfil por D-Bus y lo restaura al salir.
Las prioridades las gestiona GameMode. No mata procesos ni desactiva protecciones.
