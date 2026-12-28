# Problemas
- `nexus: no puedo cambiar el perfil`: comprueba `systemctl status tuned-ppd` (o `power-profiles-daemon`).
- GPU con "n/d": Intel no expone todos los datos en sysfs; NVIDIA necesita el controlador propietario y `nvidia-smi`.
- El tema no se aplica: solo es automático en usuarios nuevos. Elígelo en Ajustes > Colores y temas > Tema global.
- Falla la construcción: guarda la salida completa de `build-iso.sh` para corregirla.
- Falla KIWI con errores de permisos o SELinux: solo en la VM de construcción, `sudo setenforce 0`, repite y termina con `sudo setenforce 1`. No lo hagas en el sistema instalado.
- VirtualBox muy lento en Windows (icono de tortuga): Hyper-V está activo y comparte la virtualización.
