# Construir la ISO (anfitrión Windows)

## 1. Requisitos del equipo
| | VM de construcción | VM de prueba |
|---|---|---|
| RAM | 8 GB (mínimo 6) | 4-6 GB |
| Procesadores | 4 (mínimo 2) | 2-4 |
| Disco (dinámico) | 80 GB | 40 GB |

Con 16 GB en el equipo vas holgado. Con 8 GB, asigna 5 GB, cierra otros programas y usa una sola VM a la vez.
Activa la virtualización (Intel VT-x o AMD SVM) en la BIOS.

## 2. Programas
- VirtualBox 7 (virtualbox.org), o VMware Workstation Pro, gratuito para uso personal.
- La ISO "Fedora KDE Plasma Desktop 45" x86_64 (fedoraproject.org/kde).

## 3. Crear la VM en VirtualBox
1. Nueva: nombre `toncew-build`, tipo Linux, Fedora (64 bits). Elige la ISO y omite la instalación desatendida.
2. 8192 MB de RAM, 4 CPU, disco de 80 GB. Marca **Habilitar EFI**.
3. Pantalla: VMSVGA, 128 MB, aceleración 3D. Red: NAT.

En VMware: mismas cifras; firmware UEFI en Options > Advanced.

## 4. Instalar Fedora
Arranca, elige instalar en el disco, usa el disco virtual completo (no toca tu Windows), crea tu usuario y reinicia.
Si vuelve a salir el entorno Live, apaga y quita la ISO de la unidad óptica. Después:

    sudo dnf upgrade --refresh
    reboot

## 5. Construir
Descarga el ZIP desde Firefox dentro de la VM y en Konsole:

    cd ~/Downloads        # o ~/Descargas
    unzip nexus-linux-0.2.1.zip
    cd nexus-linux
    make test
    sudo ./scripts/build-iso.sh 2>&1 | tee build.log

Antes, toma una instantánea de la VM. Resultado: `release/TONCEW-OS-0.2.1-x86_64.iso` y `SHA256SUMS`.

## 6. Pasar la ISO a Windows
En la VM: `sudo systemctl enable --now sshd`.
VirtualBox > Configuración > Red > Avanzadas > Reenvío de puertos: TCP, anfitrión 127.0.0.1:2222, invitado puerto 22.
En PowerShell (cambia `usuario` y la carpeta):

    scp -P 2222 usuario@127.0.0.1:Downloads/nexus-linux/release/* .
    Get-FileHash .\TONCEW-OS-0.2.1-x86_64.iso

El hash debe coincidir con SHA256SUMS. En VMware usa la IP de la VM (`ip a`) con el puerto 22.

## 7. Probar
VM nueva `toncew-test` con las cifras de la tabla, EFI activado, Secure Boot desactivado y la ISO de TONCEW.
Comprueba en este orden: arranque Live, escritorio, instalación en el disco virtual, reinicio sin ISO.
Una VM no sirve para medir rendimiento en juegos.
