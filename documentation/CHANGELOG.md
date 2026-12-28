# TONCEW OS 0.2.2 (en preparación)
- Español de México como idioma y configuración regional predeterminados.
- Helium como navegador predeterminado desde el COPR configurado para Fedora 45.
- Centro de Personalización: temas oscuro/claro, fondos y acceso a apariencia avanzada de KDE.
- TONCEW Driver Center: inventario PCI/USB, actualizaciones de paquetes de controladores desde DNF y firmware compatible vía fwupd/LVFS con confirmación.
- TONCEW Update Center: consulta e instalación confirmada de actualizaciones oficiales de Fedora.
- TONCEW Recovery: consulta de configuraciones Snapper y creación opcional de instantáneas Btrfs cuando el sistema ya está configurado para ello.
- Corregido el manifiesto RPM: incluye todos los lanzadores instalados; evita el error de archivos instalados pero no empaquetados.
- Añadidas pruebas de sintaxis Bash para scripts de instalación y mantenimiento.
- La ISO sigue pendiente de compilación y pruebas reales en BIOS/UEFI.

# 0.2.1 (sin publicar)
- Corregido el problema de versión en build-iso.sh.
- Añadida la dependencia distribution-gpg-keys y uso de kiwi-build oficial.
- Flujo de GitHub Actions y verificación SHA-256.

# 0.2.0 (sin publicar)
## Hecho y probado (pruebas unitarias)
- Lectura de métricas (CPU, RAM, temperatura, GPU AMD/Intel, disco, red).
- Lógica de Game Boost y detección de Steam con hardware simulado.

## Escrito, sin probar en Fedora
- Tema claro/oscuro, fondos, panel centrado, herramientas RPM, servicio de usuario y construcción de ISO.

## Pendiente
- Compilar y arrancar la ISO en BIOS y UEFI.
- Validar visualmente el escritorio Live, Helium, red, audio, gráficos y suspensión.
- Performance Center gráfico y Game Center.
- Benchmarks reproducibles; no se afirma ninguna mejora de rendimiento sin medirla.

El kernel propio 0.1 se conserva aparte como experimento.
