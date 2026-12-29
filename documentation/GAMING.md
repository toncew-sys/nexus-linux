# Juegos en TONCEW OS

- **Steam viene instalado** desde el primer arranque; RPM Fusion Free/Nonfree queda configurado para recibir actualizaciones.
- Heroic es opcional: ejecuta `nexus-setup-gaming` para instalarlo desde Flathub en la cuenta actual.
- Incluidos: GameMode, MangoHud, Gamescope, Lutris, Wine y Vulkan tools.
- En Steam, opciones de lanzamiento: `gamemoderun mangohud %command%`.
- Otros juegos: `nexus boost run -- gamemoderun ./juego`.
- Game Boost arranca con la sesión; estado: `systemctl --user status nexus-boost`.
- Perfiles: `nexus profile silent|balanced|extreme`.
- MangoHud se configura en `~/.config/MangoHud/MangoHud.conf`.

Steam/Proton no garantiza compatibilidad con todos los juegos; algunos títulos con antitrampas no funcionan en Linux. Consulta ProtonDB antes de comprar.
