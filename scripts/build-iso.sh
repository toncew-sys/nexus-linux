#!/bin/bash
# Construye la ISO Live de NEXUS OS. Ejecutar como root en Fedora 45 x86_64 (mejor en una VM).
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
OUT=${OUT:-/var/tmp/nexus-build}
NEXUS_VERSION=0.2.1
MIN_GB=${MIN_GB:-40}
die(){ echo "ERROR: $*" >&2; exit 1; }

[[ $EUID -eq 0 ]] || die "ejecuta con sudo."
# os-release define VERSION, ID, NAME...: se lee en una subshell para no pisar variables
os=$(. "${OS_RELEASE:-/etc/os-release}" && echo "$ID $VERSION_ID")
[[ $os == "fedora 45" ]] || die "se necesita Fedora 45 (tienes: $os)."
[[ $(uname -m) == x86_64 ]] || die "se necesita un equipo x86_64."
mkdir -p "$OUT"
free=$(df --output=avail -BG "$OUT" | tail -1 | tr -dc 0-9)
(( free >= MIN_GB )) || die "faltan discos: hay ${free} GB libres en $OUT y se piden ${MIN_GB}."

dnf -y install kiwi kiwi-systemdeps distribution-gpg-keys \
    createrepo_c rpm-build git make systemd-rpm-macros tar gzip findutils
rm -rf "$OUT/rpm" "$OUT/repo" "$OUT/image"*
mkdir -p "$OUT"/rpm/SOURCES "$OUT/repo"

# 1. paquete nexus-desktop
tar -C "$ROOT" --transform "s,^\.,nexus-desktop-$NEXUS_VERSION," --exclude=./release --exclude=./build.log --exclude=./.github \
    -czf "$OUT/rpm/SOURCES/nexus-desktop-$NEXUS_VERSION.tar.gz" .
rpmbuild --define "_topdir $OUT/rpm" -bb "$ROOT/packages/nexus-desktop.spec"
cp "$OUT"/rpm/RPMS/noarch/nexus-desktop-*.rpm "$OUT/repo/"
createrepo_c "$OUT/repo"

# 2. descripciones oficiales de Fedora, sin modificarlas
[[ -d $OUT/descriptions ]] || git clone --depth 1 -b f45 \
    https://forge.fedoraproject.org/releng/kiwi-descriptions.git "$OUT/descriptions"
git -C "$OUT/descriptions" rev-parse HEAD | tee "$OUT/descriptions.commit"
# Fedora 45 kiwi-descriptions currently calls a KIWI option removed from kiwi-ng.
# Strip it from the upstream helper when present; it only controls terminal colors.
if grep -q -- "--color-output" "$OUT/descriptions/kiwi-build"; then
    sed -i "s/--color-output//g" "$OUT/descriptions/kiwi-build"
fi

# 3. ISO KDE Live + NEXUS (lo que va tras "--" debe ser un solo argumento)
(cd "$OUT/descriptions" && ./kiwi-build --kiwi-file=Fedora.kiwi --image-type=iso \
    --image-profile=KDE-Desktop-Live --output-dir "$OUT/image" \
    -- "--add-repo=dir://$OUT/repo,rpm-md,nexus,1,false,false --add-package=nexus-desktop")

iso=$(find "$OUT"/image* -name '*.iso' -print -quit)
[[ -n $iso ]] || die "KIWI no produjo ninguna ISO."
mkdir -p "$ROOT/release"
name=NEXUS-OS-$NEXUS_VERSION-x86_64.iso
cp "$iso" "$ROOT/release/$name"
(cd "$ROOT/release" && sha256sum "$name" > SHA256SUMS && chmod 644 "$name" SHA256SUMS)
echo "Lista: $ROOT/release/$name"
