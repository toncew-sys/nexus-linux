#!/bin/bash
# Arranca la ISO en QEMU con UEFI y un disco vacío de 40 GB para probar el instalador.
set -euo pipefail
cd "$(dirname "$0")/.."
iso=$(ls release/*.iso | head -1)
[[ -f release/test.qcow2 ]] || qemu-img create -f qcow2 release/test.qcow2 40G
exec qemu-system-x86_64 -enable-kvm -cpu host -smp 4 -m 6G -bios /usr/share/OVMF/OVMF_CODE.fd \
  -device virtio-vga-gl -display gtk,gl=on -cdrom "$iso" -boot d \
  -drive file=release/test.qcow2,if=virtio
