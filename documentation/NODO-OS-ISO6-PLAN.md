# NODO OS — ISO #6: plan de estabilización y preparación para hardware real

## Objetivo
Preparar la siguiente versión instalable como **NODO OS**, conservando Fedora 45 + KDE Plasma. ISO #5 queda como línea de estabilización TONCEW; el trabajo de identidad NODO se realiza únicamente en esta rama de ISO #6. No modificar `main`.

## Criterios de aceptación obligatorios

### 1. Identidad NODO OS
- Cambiar marca visible en arranque, sesión Live, instalador, escritorio, herramientas, mensajes, metadatos RPM, documentación, nombre de artefactos y sumas.
- Renombrar coherentemente paquetes, comandos, rutas, temas y componentes propios donde sea seguro; añadir migración/compatibilidad para configuraciones antiguas TONCEW/NEXUS cuando proceda.
- Eliminar referencias residuales de NEXUS y TONCEW de la experiencia visible, sin romper nombres de terceros ni historial/documentación histórica.
- Mantener una única versión coherente en el manifiesto, RPM, imagen y artefactos.

### 2. Escritorio y experiencia
- Fedora + KDE Plasma; escritorio principal familiar inspirado en Windows 11, con panel inferior, lanzador moderno, ventanas ordenadas y estética NODO minimalista.
- Conservar modos seleccionables: clásico, minimalista, gaming, productividad y táctil; no anunciar como terminados los modos que todavía no tengan selector funcional.
- Español de México como idioma inicial en Live, instalador, primer inicio y herramientas; permitir cambiar el idioma desde la configuración.
- Fondo predeterminado aprobado por el usuario (Lain Iwakura); permitir colores sólidos y selección de imágenes locales/descargadas. Sin slideshow, rotación automática ni Spotlight.
- No incluir OBS ni funciones dedicadas a streaming/transmisiones.

### 3. Aplicaciones propias
- Revisar y probar centro de controladores/firmware, personalización, actualizaciones y recuperación.
- Continuar la migración gradual de herramientas propias a Rust sin sustituir funciones por stubs ni declarar terminadas funciones solo planeadas.
- Incorporar Game Center, Performance Center, Control Center y Software Center solo cuando tengan funciones reales, permisos seguros y pruebas.
- Añadir Steam/Proton, Heroic, ProtonUp-Qt, herramientas gráficas, productividad, multimedia, KDE Connect, copias de seguridad, energía y seguridad únicamente después de que la base ISO #5 esté verificada y las dependencias/licencias/repositorios estén comprobados. No instalar cargas opcionales indiscriminadamente por defecto.

### 4. Instalación y recuperación
- Verificar instalador real, particionado, UEFI, Secure Boot cuando sea compatible, primer arranque, creación de usuario, red, audio, gráficos, Bluetooth, suspensión, actualizaciones y recuperación.
- Documentar requisitos, espacio, hardware conocido, limitaciones, instalación segura y recuperación.
- Nunca ejecutar particionado destructivo automáticamente; requerir confirmación clara y recomendar respaldo.
- Probar instalación en disco virtual y arranque después de retirar el medio Live antes de llamar instalable a la ISO.

### 5. Validación y publicación
- `make test`, validación de scripts, compilación RPM/ISO, SHA-256 y arranque Live BIOS/UEFI.
- Prueba automatizada de instalación completa en disco virtual, primer arranque y persistencia.
- Revisar logs y capturas; fallar el pipeline ante errores reales, no limitarse a detectar que hay píxeles en pantalla.
- Matriz de hardware físico Intel/AMD/NVIDIA y portátiles; marcar como pendiente cualquier prueba que no se haya ejecutado realmente.
- Publicar artefactos con nombre NODO OS, checksum y notas de versión solo tras superar los criterios aplicables.

## Estado inicial verificado (2026-12-28)
- La ejecución GitHub Actions #73 del commit `f7d2e4d643809ebd393d8828498b405e5d26a26b` terminó en `success`.
- El pipeline ejecutó `make test`, compiló la ISO, comprobó SHA-256 y arrancó el entorno Live en BIOS y UEFI mediante QEMU.
- Artefacto generado: aproximadamente 4.72 GB.
- Esto no demuestra instalación completa en disco ni compatibilidad con hardware físico. Esas pruebas siguen pendientes.
- El informe actual declara que el instalador visual propio no existe y que se reutiliza el instalador proporcionado por la imagen Fedora.
- La rama de trabajo de ISO #6 es `feature/nodo-os-iso6`, creada desde el commit verificado anterior. La rama `main` no se modifica.

## Regla de cierre
No marcar ISO #6 como lista para computadora principal hasta que compile, pase pruebas automatizadas de instalación y primer arranque, y se hayan revisado los resultados. Las pruebas físicas se reportarán por hardware probado; no se inferirá compatibilidad universal.


## Trabajo iniciado en la rama ISO #6

Primer bloque de migración aplicado:
- El constructor genera el paquete RPM `nodo-desktop` versión `0.1.0`.
- El archivo de salida cambia a `NODO-OS-0.1.0-x86_64.iso`.
- El flujo de GitHub Actions valida y publica el artefacto como `NODO-OS-ISO`.
- El tema KDE muestra `NODO Dark` y `Escritorio de NODO OS`.
- README y variables de entorno comienzan a usar la identidad NODO.
- La compilación de ISO se activa en esta rama y conserva Fedora 45 + KDE.

Pendiente de migración y validación:
- Sustituir identificadores y rutas heredadas `nexus`/TONCEW en aplicaciones, servicios, paquetes y configuración.
- Integrar branding visible del instalador y pantalla de arranque.
- Verificar que el RPM instala todos los archivos declarados y que no quedan referencias rotas.
- Completar pruebas de instalación en disco virtual, primer arranque y hardware.

No considerar este bloque como una ISO terminada: es el arranque de la migración de identidad.
