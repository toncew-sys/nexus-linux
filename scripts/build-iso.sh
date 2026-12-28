#!/bin/bash
# Construye la ISO Live de TONCEW OS. Ejecutar como root en Fedora 45 x86_64.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
OUT=${OUT:-/var/tmp/nexus-build}
TONCEW_VERSION=0.2.3
MIN_GB=${MIN_GB:-40}
FEDORA_VERSION=45
die(){ echo "ERROR: $*" >&2; exit 1; }

[[ $EUID -eq 0 ]] || die "ejecuta con sudo."
os=$(. "${OS_RELEASE:-/etc/os-release}" && echo "$ID $VERSION_ID")
[[ $os == "fedora 45" ]] || die "se necesita Fedora 45 (tienes: $os)."
[[ $(uname -m) == x86_64 ]] || die "se necesita un equipo x86_64."
mkdir -p "$OUT"
free=$(df --output=avail -BG "$OUT" | tail -1 | tr -dc 0-9)
(( free >= MIN_GB )) || die "faltan discos: hay ${free} GB libres en $OUT y se piden ${MIN_GB}."

dnf -y install kiwi kiwi-systemdeps distribution-gpg-keys \
    createrepo_c rpm-build git make systemd-rpm-macros tar gzip findutils curl
rm -rf "$OUT/rpm" "$OUT/repo" "$OUT/image"*
mkdir -p "$OUT"/rpm/SOURCES "$OUT/repo"

# 1. Paquete TONCEW y repositorios RPM Fusion (Steam requiere RPM Fusion Nonfree).
tar -C "$ROOT" --transform "s,^.,nexus-desktop-$TONCEW_VERSION," --exclude=./release --exclude=./build.log --exclude=./.github \
    -czf "$OUT/rpm/SOURCES/nexus-desktop-$TONCEW_VERSION.tar.gz" .
rpmbuild --define "_topdir $OUT/rpm" -bb "$ROOT/packages/nexus-desktop.spec"
cp "$OUT"/rpm/RPMS/noarch/nexus-desktop-*.rpm "$OUT/repo/"
curl -fL "https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$FEDORA_VERSION.noarch.rpm" \
    -o "$OUT/repo/rpmfusion-free-release.rpm"
curl -fL "https://mirrors.rpmfusion.org/nonfree/fedora/rpmfusion-nonfree-release-$FEDORA_VERSION.noarch.rpm" \
    -o "$OUT/repo/rpmfusion-nonfree-release.rpm"
createrepo_c "$OUT/repo"

# 2. Descripciones oficiales de Fedora.
[[ -d $OUT/descriptions ]] || git clone --depth 1 -b f45 \
    https://forge.fedoraproject.org/releng/kiwi-descriptions.git "$OUT/descriptions"
git -C "$OUT/descriptions" rev-parse HEAD | tee "$OUT/descriptions.commit"

# La versión de kiwi-ng instalada en Fedora 45 no reconoce --color-output.
if grep -q -- '--color-output' "$OUT/descriptions/kiwi-build"; then
    sed -i 's/--color-output//g' "$OUT/descriptions/kiwi-build"
fi
if grep -q -- '--color-output' "$OUT/descriptions/kiwi-build"; then
    die "No se pudo retirar la opción incompatible --color-output de kiwi-build."
fi

HELIUM_REPO="https://download.copr.fedorainfracloud.org/results/imput/helium/fedora-45-x86_64/"
RPMFUSION_FREE="https://download1.rpmfusion.org/free/fedora/releases/$FEDORA_VERSION/Everything/x86_64/os/"
RPMFUSION_NONFREE="https://download1.rpmfusion.org/nonfree/fedora/releases/$FEDORA_VERSION/Everything/x86_64/os/"
# 3. ISO KDE Live + TONCEW. Los RPM Fusion release RPM dejan repositorios habilitados en el sistema instalado.
(cd "$OUT/descriptions" && ./kiwi-build --kiwi-file=Fedora.kiwi --image-type=iso \
    --image-profile=KDE-Desktop-Live --output-dir "$OUT/image" \
    -- "--add-repo=dir://$OUT/repo,rpm-md,nexus,1,false,false --add-repo=$HELIUM_REPO,rpm-md,helium,2,false,false --add-repo=$RPMFUSION_FREE,rpm-md,rpmfusion-free,3,false,false --add-repo=$RPMFUSION_NONFREE,rpm-md,rpmfusion-nonfree,4,false,false --add-package=nexus-desktop --add-package=helium-bin --add-package=steam --add-package=rpmfusion-free-release --add-package=rpmfusion-nonfree-release")

iso=$(find "$OUT"/image* -name '*.iso' -print -quit)
[[ -n $iso ]] || die "KIWI no produjo ninguna ISO."
mkdir -p "$ROOT/release"
name=TONCEW-OS-$TONCEW_VERSION-x86_64.iso
cp "$iso" "$ROOT/release/$name"
(cd "$ROOT/release" && sha256sum "$name" > SHA256SUMS && chmod 644 "$name" SHA256SUMS)
echo "Lista: $ROOT/release/$name"
