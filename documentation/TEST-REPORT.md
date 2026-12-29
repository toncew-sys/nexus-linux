# NODO OS ISO #6 — informe de validación

Fecha de revisión del código: 2026-12-28  
Rama: `feature/nodo-os-iso6`

## Qué existe en el código revisado

- Base Fedora 45 + KDE Plasma.
- Configuración inicial de idioma `es_MX.UTF-8`.
- Temas claro/oscuro, personalización de colores sólidos y selección manual de imagen.
- Herramientas de personalización, controladores/firmware, actualizaciones y recuperación.
- Utilidades de métricas/Game Boost y un asistente de instalación de Heroic bajo demanda.
- Paquete RPM `nodo-desktop` y nombre de ISO NODO OS.

La presencia de un script o dependencia no demuestra que la función esté completa, integrada correctamente o validada en una instalación real.

## Inconsistencias detectadas en esta revisión

- Los nombres visibles y rutas internas todavía mezclan NODO, NEXUS y TONCEW.
- El documento de modos describe cinco perfiles, pero no se encontró un selector funcional que los aplique.
- El instalador visual propio no está implementado; se reutiliza el instalador incluido en la imagen Fedora.
- Steam está declarado como dependencia RPM y también se añade explícitamente al perfil de construcción; Heroic es opcional. ProtonUp-Qt no estaba integrado en el asistente.
- El fondo Lain aprobado por el usuario no está integrado: el paquete instala todavía `wallpapers/nexus.svg`.
- Game Center, Performance Center gráfico, Control Center y Software Center completos no están demostrados por el código revisado.

## Validación automatizada

La ejecución previa de GitHub Actions #73 informó éxito para pruebas unitarias, construcción de ISO, SHA-256 y arranque gráfico QEMU BIOS/UEFI. Esa ejecución corresponde a un commit anterior y no valida los cambios posteriores de esta rama.

Antes de publicar una ISO nueva deben ejecutarse de nuevo:
- `make test` y validación de sintaxis de todos los scripts.
- Construcción limpia de RPM e ISO.
- Verificación de SHA-256.
- Arranque Live BIOS y UEFI.
- Instalación completa en disco virtual y primer arranque después de retirar el medio Live.

## Validación física pendiente

No se declara compatibilidad física probada. Faltan pruebas documentadas en equipos Intel/AMD/NVIDIA y pruebas de Wi-Fi, Ethernet, audio, Bluetooth, suspensión, periféricos, controladores y recuperación.

## Regla de publicación

No anunciar NODO OS como lista para uso principal hasta que se completen las pruebas de instalación y arranque persistente. Las pruebas de QEMU no equivalen a pruebas en hardware físico.
