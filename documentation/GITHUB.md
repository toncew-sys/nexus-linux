# Construir TONCEW OS en GitHub Actions

El repositorio ya incluye el flujo .github/workflows/build-iso.yml; no es necesario volver a crear el repositorio ni subir manualmente los archivos.

1. Abre la pestaña Actions del repositorio.
2. Selecciona Construir ISO de TONCEW OS.
3. Usa Run workflow para iniciar una compilación manual. Los cambios nuevos en main también disparan el flujo.
4. Abre la ejecución más reciente y espera a que el trabajo iso termine.
5. Solo si la ejecución termina en Success, descarga TONCEW-OS-ISO, registro y capturas-de-arranque desde Artifacts.
6. Descomprime TONCEW-OS-ISO y compara el SHA-256 de la ISO con SHA256SUMS antes de probarla.

## Qué valida el flujo
- Pruebas unitarias y sintaxis Bash.
- Construcción de la ISO con Fedora 45 y KIWI.
- Existencia y tamaño no nulo de una única ISO, y verificación SHA-256.
- Intento de arranque BIOS y UEFI en QEMU.
- Publicación de ISO, log y capturas como artefactos.

Las capturas QEMU deben revisarse manualmente. El arranque automatizado no prueba por sí solo la instalación en disco, el primer arranque ni la compatibilidad con todo el hardware.

Si una ejecución aparece como Cancelled, fue cancelada (por ejemplo, porque llegó un commit más reciente); no equivale a un error de compilación. Failure indica que falló algún paso. Success indica que todos los pasos obligatorios terminaron correctamente.
