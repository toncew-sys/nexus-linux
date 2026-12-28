# Juegos
- Instalar Steam y Heroic: `nexus-setup-gaming` (pide confirmación; añade software no libre). Proton, DXVK y VKD3D-Proton llegan con Steam.
- Incluidos: GameMode, MangoHud, Gamescope, Lutris y Wine.
- En Steam, opciones de lanzamiento: `gamemoderun mangohud %command%`
- Otros juegos: `nexus boost run -- gamemoderun ./juego`
- Game Boost arranca solo con la sesión; estado: `systemctl --user status nexus-boost`
- Perfiles: `nexus profile silent|balanced|extreme`
- MangoHud se configura en `~/.config/MangoHud/MangoHud.conf`.

Algunos juegos con antitrampas no funcionan en Linux. Consulta protondb.com y areweanticheatyet.com antes de comprar.
