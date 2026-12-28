# Construir TONCEW OS 0.2.2 (anfitrión Windows)

## Requisitos
- VirtualBox 7 o VMware Workstation.
- VM Fedora 45 x86_64 con conexión a Internet.
- Para compilar: 8 GB RAM recomendados (6 GB mínimo), 4 CPU y 80 GB de disco libre.
- Para probar: 4-6 GB RAM, 2-4 CPU y 40 GB de disco virtual.
- Virtualización Intel VT-x o AMD SVM habilitada en BIOS/UEFI.

## Preparar la VM
1. Crea una VM Linux/Fedora de 64 bits.
2. Asigna 8 GB RAM, 4 CPU y disco dinámico de 80 GB.
3. Activa EFI, red NAT y pantalla VMSVGA con 128 MB.
4. Instala Fedora 45 KDE en el disco virtual, actualiza y reinicia:

       sudo dnf upgrade --refresh
       sudo reboot

## Construir
Descarga y descomprime el código del repositorio TONCEW OS. En Konsole, entra a la carpeta del proyecto y ejecuta:

    make test
    sudo ./scripts/build-iso.sh 2>&1 | tee build.log

La construcción requiere conexión a los repositorios Fedora/COPR y espacio libre. El script comprueba Fedora 45, arquitectura x86_64 y espacio disponible. La ISO y su archivo SHA256SUMS se guardan en release/.

## Construcción automática en GitHub
Abre Actions en el repositorio y ejecuta Construir ISO de TONCEW OS. Al finalizar correctamente, descarga el artefacto TONCEW-OS-ISO, además de registro y capturas-de-arranque para revisar el log y las pruebas de inicio.

## Verificar y probar
En PowerShell, calcula el hash:

    Get-FileHash .\TONCEW-OS-0.2.2-x86_64.iso -Algorithm SHA256

Compara el resultado con SHA256SUMS. No instales una ISO cuyo hash no coincida.

Primero prueba en una VM nueva: arranque Live, escritorio KDE, red, audio y gráficos. Si el instalador Fedora está presente, prueba la instalación en un disco virtual vacío. No selecciones discos físicos con datos. Después de instalar, retira la ISO y comprueba el primer arranque.

Una prueba de arranque QEMU no sustituye una prueba completa de instalación ni una validación en hardware real. Una VM tampoco sirve para medir rendimiento de juegos.
