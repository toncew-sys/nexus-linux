# Informe de validación de TONCEW OS 0.2.2

## Estado comprobable
- La suite del proyecto contiene 8 pruebas unitarias para métricas y Game Boost con hardware simulado.
- make test ejecuta esas pruebas y comprueba la sintaxis Bash de los scripts incluidos en el Makefile.
- GitHub Actions está configurado para construir la ISO, verificar su SHA-256, intentar arrancar en BIOS y UEFI con QEMU y publicar artefactos.
- La ejecución debe considerarse exitosa únicamente cuando GitHub muestre completed / success y el artefacto ISO esté disponible.

## Pendiente de validación real
- Compilación completa de la ISO en Fedora 45.
- Arranque BIOS y UEFI y revisión de las capturas QEMU.
- Escritorio Live, red, audio, gráficos, suspensión y funcionamiento de las aplicaciones TONCEW.
- Instalación en disco virtual y primer arranque tras retirar el medio Live.
- Pruebas en equipos físicos con GPU Intel, AMD y NVIDIA.

## Funciones incluidas en el código (no equivalen a validación)
- Escritorio KDE con panel inferior centrado, tema oscuro/claro y fondo TONCEW.
- Herramientas de métricas y Game Boost.
- Centro de personalización, controladores/firmware, actualizaciones y recuperación Snapper opcional.
- Helium como navegador previsto mediante el repositorio COPR configurado para Fedora 45.
- Steam y Heroic no se instalan por defecto; el script nexus-setup-gaming prepara herramientas de juego bajo demanda.

## Funciones aún pendientes
- Performance Center gráfico completo y Game Center propio.
- Menú de inicio propio (actualmente se usa Kickoff de KDE).
- Instalador visual propio: actualmente se reutiliza el instalador que proporcione la imagen Fedora.
- Validación de compatibilidad y rendimiento en hardware real. No se afirma ninguna mejora sin benchmarks reproducibles.

**Importante:** el código y las pruebas unitarias no demuestran por sí solos que exista una ISO instalable. La publicación se considerará lista solo después de completar las pruebas anteriores.
