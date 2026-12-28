# Informe de TONCEW OS 0.2.1
## Ejecutado
- `make test`: 8 pruebas correctas (métricas y Game Boost con hardware simulado).
- `build-iso.sh`: simulacro con herramientas falsas, anterior a los últimos cambios menores. Solo valida el recorrido.
- Sintaxis de scripts y del YAML.

## No ejecutado
Construcción de la ISO, arranque, Plasma, instalador, primer arranque, flujo de GitHub.
**No existe todavía ninguna ISO.**

## Bloqueos del entorno de desarrollo
Sin red (no se alcanzan los repositorios de Fedora), 10 GB libres, sin dnf, kiwi, QEMU ni /dev/kvm.

## Pendiente en el producto
- Performance Center gráfico (hoy `nexus monitor`), Game Center, logotipo, menú de inicio propio (se usa Kickoff).
- Ajustes para gráficos Intel antiguos.
- Steam y Heroic no van en la ISO: `nexus-setup-gaming`.
- Navegador, archivos, terminal, ajustes, monitor y actualizaciones son los de Fedora KDE.
