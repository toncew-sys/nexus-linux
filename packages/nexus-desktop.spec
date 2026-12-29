Name:       nexus-desktop
Version:    0.3.0
Release:    1%{?dist}
Summary:    Escritorio y herramientas de TONCEW OS
License:    GPL-3.0-or-later
Source0:    %{name}-%{version}.tar.gz
BuildRequires: cargo
BuildRequires: make
Requires:   bash, python3, plasma-workspace, plasma-systemsettings, kdialog, qt6-qttools, pciutils, usbutils, fwupd, dnf5, flatpak
Requires:   gamemode, mangohud, gamescope, lutris, wine, vulkan-tools, steam
Requires:   langpacks-es, glibc-langpack-es, kde-l10n-es
Requires:   langpacks-en, glibc-langpack-en, helium-bin

%description
Herramientas de TONCEW OS con base Rust, integración KDE, español latinoamericano, Steam y utilidades de escritorio.

%prep
%autosetup

%build
cargo build --release --locked --offline

%install
%make_install
install -Dm755 target/release/toncewctl %{buildroot}%{_bindir}/toncewctl
install -d %{buildroot}/usr/lib/systemd/user/graphical-session.target.wants
ln -s ../nexus-boost.service %{buildroot}/usr/lib/systemd/user/graphical-session.target.wants/

%check
cargo test --release --locked --offline

%posttrans
if [ ! -e /etc/locale.conf ] || grep -Eq '^LANG=(C|C\.UTF-8|en_US\.UTF-8)$' /etc/locale.conf; then
    printf 'LANG=es_MX.UTF-8\nLANGUAGE=es_MX:es\n' > /etc/locale.conf
fi

%files
%{_bindir}/toncewctl
%{_bindir}/nexus
%{_bindir}/nexus-personalizacion
%{_bindir}/nexus-drivers
%{_bindir}/nexus-updates
%{_bindir}/nexus-recovery
%{_bindir}/nexus-setup-gaming
%{_libexecdir}/toncew-first-login
%{_datadir}/applications/nexus-personalizacion.desktop
%{_datadir}/applications/nexus-drivers.desktop
%{_datadir}/applications/nexus-updates.desktop
%{_datadir}/applications/nexus-recovery.desktop
%{_datadir}/nexus-os
%{_datadir}/color-schemes/Nexus*.colors
%{_datadir}/plasma/look-and-feel/org.nexus.desktop
%{_userunitdir}/nexus-boost.service
%{_userunitdir}/graphical-session.target.wants/nexus-boost.service
%config(noreplace) %{_sysconfdir}/locale.conf
%config(noreplace) %{_sysconfdir}/xdg/autostart/toncew-first-login.desktop
%config(noreplace) %{_sysconfdir}/xdg/kdeglobals
%config(noreplace) %{_sysconfdir}/xdg/mimeapps.list
%config(noreplace) %{_sysconfdir}/xdg/plasma-workspace/env/nexus.sh
