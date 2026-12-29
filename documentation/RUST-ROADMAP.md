# TONCEW OS · Rust First

## Objetivo
Las aplicaciones, servicios y herramientas originales de TONCEW se desarrollarán prioritariamente en Rust. Fedora seguirá siendo la base, Linux el kernel y KDE Plasma el escritorio principal. QML/Kirigami se utilizará cuando aporte una integración gráfica nativa con KDE.

Rust no sustituye automáticamente componentes maduros del sistema: no se reescribirán el kernel, los controladores, Plasma, DNF ni servicios de Fedora solo por cambiar de lenguaje.

## Primera entrega
- Workspace/binario `toncewctl`, sin dependencias externas.
- Resumen de CPU/RAM/GPU leyendo interfaces estándar de Linux.
- Inventario PCI/USB/CPU mediante herramientas del sistema cuando estén disponibles.
- Compilación optimizada y pruebas offline.
- Instalación del binario en /usr/bin.

## Migración por etapas
1. Núcleo Rust: métricas, inventario, diagnóstico y perfiles seguros.
2. Servicios y bibliotecas: D-Bus, gestión de energía bajo demanda y telemetría local.
3. Aplicaciones: Performance Center, Driver Center, Maintenance y Recovery.
4. Experiencia gráfica: cinco modos de escritorio sobre KDE Plasma; QML/Kirigami para UI y Rust para lógica.
5. Gaming y productividad: Game Center, integraciones Steam/Proton y asistentes.
6. Seguridad, copias de seguridad y actualizaciones con confirmaciones explícitas.
7. Integración ISO, pruebas de VM y validación en hardware real.

## Modos de escritorio
- Classic: barra inferior centrada, menú de aplicaciones moderno y ventanas familiares inspiradas en Windows 11.
- Minimal: escritorio despejado y pocos elementos visibles.
- Gaming: acceso rápido a juegos y herramientas; no desactiva protecciones por defecto.
- Productivity: espacios de trabajo y organización de ventanas.
- Touch: controles y objetivos táctiles más grandes.

Los modos serán perfiles de configuración de Plasma, no cinco sesiones completas duplicadas.

## Reglas de seguridad y rendimiento
- Sin demonios permanentes si una tarea puede ejecutarse bajo demanda.
- Sin telemetría remota por defecto.
- No elevar privilegios salvo que una operación lo requiera; solicitar autenticación y explicar los cambios.
- No borrar archivos, desactivar servicios ni modificar particiones sin confirmación explícita.
- Medir RAM, CPU, tiempos de inicio y tamaño de ISO antes de afirmar mejoras.
- Mantener la compatibilidad con hardware antiguo, intermedio y moderno mediante detección y opciones conservadoras.

## Estado
Esta hoja describe el plan. Una función solo se considera implementada cuando existe código integrado, pruebas automatizadas y validación en una ISO.
