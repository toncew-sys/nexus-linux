# Dependencias

El ZIP contiene el código y la receta de TONCEW. **No** contiene Fedora: lo demás se descarga al construir.

| Qué | De dónde | Quién lo instala |
|---|---|---|
| kiwi, kiwi-systemdeps, distribution-gpg-keys | Fedora | `build-iso.sh` |
| createrepo_c, rpm-build, git, make, systemd-rpm-macros, tar, gzip, findutils, curl | Fedora | `build-iso.sh` |
| Descripciones de imagen (rama `f45`) | forge.fedoraproject.org | `build-iso.sh` (git clone) |
| Paquetes del sistema, KDE y gaming | Fedora | KIWI |
| Helium | COPR del proyecto | KIWI |
| Steam y repositorios RPM Fusion | RPM Fusion Free/Nonfree | KIWI; Steam se instala en la ISO |
| Heroic | Flathub | Usuario, mediante `nexus-setup-gaming` |
| Controladores y firmware | Fedora DNF y LVFS mediante fwupd | TONCEW Driver Center, con confirmación |
| lspci / lsusb / fwupd / DNF5 | Fedora | Paquete nexus-desktop |

Se necesita internet durante toda la construcción. La disponibilidad de controladores depende del kernel, hardware y repositorios habilitados. Firmware LVFS solo está disponible para dispositivos compatibles.
