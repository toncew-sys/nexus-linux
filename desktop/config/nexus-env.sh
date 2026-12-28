# Valores predeterminados del escritorio TONCEW OS.
# La localización inicial del sistema se establece en /etc/locale.conf.
# No exportar LANG/LANGUAGE aquí: así KDE puede respetar el idioma elegido por cada usuario.
export XDG_CONFIG_DIRS="/etc/xdg/nexus:${XDG_CONFIG_DIRS:-/etc/xdg}"
