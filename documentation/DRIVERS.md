# TONCEW Driver Center

El Centro de controladores permite:
- Inventariar dispositivos PCI, controladores del kernel y USB mediante `lspci` y `lsusb`.
- Buscar actualizaciones de paquetes de controladores comunes desde los repositorios DNF configurados (kernel, linux-firmware, Mesa, módulos y controladores de red/audio conocidos).
- Consultar firmware compatible mediante `fwupd` y LVFS.
- Solicitar confirmación y autenticación antes de instalar actualizaciones.

## Seguridad y límites
- No descarga controladores desde sitios aleatorios ni instala scripts de terceros.
- Los controladores integrados al kernel suelen actualizarse junto con el kernel de Fedora; Mesa y linux-firmware se actualizan como paquetes del sistema.
- La lista de paquetes detecta actualizaciones conocidas, no garantiza que exista un controlador separado para cada componente.
- Los controladores propietarios (por ejemplo NVIDIA) solo se actualizan si el paquete ya está disponible en los repositorios configurados y aparece en la lista. No se habilitan repositorios externos automáticamente.
- Firmware solo se actualiza para dispositivos compatibles con fwupd/LVFS y después de confirmar. Mantén el equipo conectado a la corriente y no lo apagues durante una actualización de firmware.
- El usuario confirma las operaciones; nunca se instalan actualizaciones de forma silenciosa.
- Algunos cambios requieren reiniciar.

Abrir desde el menú: **Centro de controladores de TONCEW**.
