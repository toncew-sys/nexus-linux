Name:       nexus-desktop
Version:    0.2.1
Release:    1%{?dist}
Summary:    Escritorio y herramientas de NEXUS OS
License:    GPL-3.0-or-later
Source0:    %{name}-%{version}.tar.gz
BuildArch:  noarch
BuildRequires: make, systemd-rpm-macros
Requires:   python3, plasma-workspace, pciutils, flatpak
Requires:   gamemode, mangohud, gamescope, lutris, wine, vulkan-tools

%description
Tema, fondo, Game Boost y monitor de hardware de NEXUS OS.

%prep
%autosetup

%install
%make_install
install -d %{buildroot}/usr/lib/systemd/user/graphical-session.target.wants
ln -s ../nexus-boost.service %{buildroot}/usr/lib/systemd/user/graphical-session.target.wants/

%files
%{_bindir}/nexus
%{_bindir}/nexus-setup-gaming
%{_datadir}/nexus-os
%{_datadir}/color-schemes/Nexus*.colors
%{_datadir}/plasma/look-and-feel/org.nexus.desktop
%{_userunitdir}/nexus-boost.service
%{_userunitdir}/graphical-session.target.wants/nexus-boost.service
%config(noreplace) %{_sysconfdir}/xdg/nexus/kdeglobals
%config(noreplace) %{_sysconfdir}/xdg/plasma-workspace/env/nexus.sh
