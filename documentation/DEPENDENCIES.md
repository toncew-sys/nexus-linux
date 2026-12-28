# Dependencias
El ZIP contiene el código y la receta de TONCEW. **No** contiene Fedora: lo demás se descarga al construir.

| Qué | De dónde | Quién lo instala |
|---|---|---|
| kiwi, kiwi-systemdeps, distribution-gpg-keys | Fedora | `build-iso.sh` |
| createrepo_c, rpm-build, git, make, systemd-rpm-macros, tar, gzip, findutils | Fedora | `build-iso.sh` |
| Descripciones de imagen (rama `f45`) | forge.fedoraproject.org | `build-iso.sh` (git clone) |
| Paquetes del sistema, KDE y gaming | Repositorios de Fedora | KIWI |
| Helium | COPR del proyecto | KIWI |
| Controladores y firmware | Fedora DNF y LVFS mediante fwupd | TONCEW Driver Center, con confirmación |
| lspci / lsusb / fwupd / DNF5 | Fedora | Paquete nexus-desktop |
| python3 (para `make test`) | Incluido en Fedora KDE | - |
| Steam, Heroic | RPM Fusion y Flathub | `nexus-setup-gaming`, ya instalado el sistema |

Se necesita internet durante toda la construcción. La disponibilidad de controladores depende del kernel, hardware y repositorios habilitados. Firmware LVFS solo está disponible para dispositivos compatibles.
