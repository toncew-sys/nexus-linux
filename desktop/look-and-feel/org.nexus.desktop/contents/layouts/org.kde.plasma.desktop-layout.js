var panel = new Panel;
panel.location = "bottom";
panel.height = 52;
panel.floating = true;
panel.addWidget("org.kde.plasma.panelspacer");
panel.addWidget("org.kde.plasma.kickoff");
var tasks = panel.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", ["applications:org.kde.dolphin.desktop",
    "applications:helium.desktop", "applications:org.kde.konsole.desktop",
    "applications:steam.desktop", "applications:systemsettings.desktop"]);
panel.addWidget("org.kde.plasma.panelspacer");
panel.addWidget("org.kde.plasma.systemtray");
panel.addWidget("org.kde.plasma.digitalclock");

var all = desktops();
for (var i = 0; i < all.length; i++) {
    all[i].wallpaperPlugin = "org.kde.image";
    all[i].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    all[i].writeConfig("Image", "file:///usr/share/nexus-os/wallpapers/nexus.svg");
}
