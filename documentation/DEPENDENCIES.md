# Dependencias
El ZIP contiene el código y la receta de NEXUS. **No** contiene Fedora: lo demás se descarga al construir.

| Qué | De dónde | Quién lo instala |
|---|---|---|
| kiwi, kiwi-systemdeps, distribution-gpg-keys | Fedora | `build-iso.sh` |
| createrepo_c, rpm-build, git, make, systemd-rpm-macros, tar, gzip, findutils | Fedora | `build-iso.sh` |
| Descripciones de imagen (rama `f45`) | forge.fedoraproject.org | `build-iso.sh` (git clone) |
| Paquetes del sistema, KDE y gaming | Repositorios de Fedora | KIWI |
| python3 (para `make test`) | Incluido en Fedora KDE | - |
| Steam, Heroic | RPM Fusion y Flathub | `nexus-setup-gaming`, ya instalado el sistema |

Se necesita internet durante toda la construcción. Sin verificar en Fedora real: la rama, las opciones de `kiwi-build` y la resolución de paquetes.
