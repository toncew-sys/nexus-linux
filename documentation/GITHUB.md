# Construir la ISO en GitHub (sin instalar Fedora)
1. Crea una cuenta en github.com y un repositorio **público** (el código será visible; no subas datos personales).
2. Descomprime el ZIP. En el repositorio: Add file > Upload files, y arrastra **el contenido** de `nexus-linux`.
3. Comprueba que exista `.github/workflows/build-iso.yml`. Si no subió: Add file > Create new file, escribe esa ruta y pega su contenido.
4. Actions > "Construir ISO de TONCEW OS" > Run workflow.
5. Al terminar, descarga de la sección Artifacts: `TONCEW-OS-ISO`, `registro` y `capturas-de-arranque`.
6. `TONCEW-OS-ISO` llega como ZIP: descomprímelo y compara `Get-FileHash archivo.iso` con `SHA256SUMS`.

Las capturas muestran qué apareció en pantalla; hay que mirarlas. No prueban la instalación en disco.
El flujo aún no se ha ejecutado. El riesgo más claro es el espacio en disco del runner.
