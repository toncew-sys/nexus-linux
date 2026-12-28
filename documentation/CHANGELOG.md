# 0.2.2 (en preparación)
- Español de México como idioma y configuración regional predeterminados.
- Paquetes de idioma español para Fedora y KDE.
- Helium incluido desde el COPR del proyecto para Fedora 45.
- Helium configurado como navegador predeterminado y acceso directo de la barra.
- Firefox deja de ser el acceso directo predeterminado; no se fuerza su desinstalación del perfil Live.
- Añadido Centro de Personalización de NEXUS: temas oscuro/claro, selector de fondo y acceso a opciones avanzadas de KDE.
- Añadido NEXUS Driver Center: inventario PCI/USB, consulta de actualizaciones DNF para controladores comunes y firmware compatible vía fwupd/LVFS, con confirmación explícita.
- Añadidos lanzador, utilidades y dependencias del Centro de controladores.

# 0.2.1 (sin publicar)
- Corregido: `build-iso.sh` sobrescribía su versión al leer os-release.
- Añadida la dependencia `distribution-gpg-keys`; se usa `kiwi-build` oficial.
- Flujo de GitHub Actions; la ISO se llama `NEXUS-OS-0.2.1-x86_64.iso`.
- Añadidas `findutils` y `mesa-vulkan-drivers`.
- Nueva guía de máquina virtual y lista de dependencias.

# 0.2.0 (sin publicar)
## Hecho y probado (`make test`)
- Lectura de métricas (CPU, RAM, temperatura, GPU AMD/Intel, disco, red).
- Lógica de Game Boost y detección de Steam, con hardware simulado.

## Escrito, sin probar en Fedora
- Tema claro/oscuro, fondo, panel centrado.
- RPM, servicio de usuario, instalador de Steam/Heroic, construcción de ISO y arranque en QEMU.
- Lectura de GPU NVIDIA y cambio real de perfil de energía.

## Pendiente
- Construir y arrancar la ISO.
- Performance Center gráfico (Qt/QML), Game Center, Update Center, NEXUS Installer.
- Silenciar notificaciones al jugar y reducir tareas en segundo plano.
- Temas Neon y Gaming, pantalla de arranque, marca propia.
- Benchmarks. No hay ninguna medición de rendimiento todavía.

El kernel propio 0.1 (proyecto `nexus-os`) se conserva aparte como experimento.
