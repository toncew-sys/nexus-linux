DESTDIR ?=
S = $(DESTDIR)/usr/share

install:
	cargo build --release --locked --offline
	install -d $(S)/nexus-os/nexus $(S)/nexus-os/wallpapers $(S)/color-schemes $(S)/plasma/look-and-feel $(S)/applications
	install -m644 applications/nexus/*.py $(S)/nexus-os/nexus/
	install -m644 wallpapers/nexus.svg $(S)/nexus-os/wallpapers/
	install -m644 desktop/color-schemes/*.colors $(S)/color-schemes/
	cp -r desktop/look-and-feel/org.nexus.desktop $(S)/plasma/look-and-feel/
	install -Dm755 target/release/toncewctl $(DESTDIR)/usr/bin/toncewctl
	install -Dm755 applications/nexus.sh $(DESTDIR)/usr/bin/nexus
	install -Dm755 applications/nexus-personalizacion $(DESTDIR)/usr/bin/nexus-personalizacion
	install -Dm644 applications/nexus-personalizacion.desktop $(S)/applications/nexus-personalizacion.desktop
	install -Dm755 applications/nexus-drivers $(DESTDIR)/usr/bin/nexus-drivers
	install -Dm644 applications/nexus-drivers.desktop $(S)/applications/nexus-drivers.desktop
	install -Dm755 applications/nexus-updates $(DESTDIR)/usr/bin/nexus-updates
	install -Dm644 applications/nexus-updates.desktop $(S)/applications/nexus-updates.desktop
	install -Dm755 applications/nexus-recovery $(DESTDIR)/usr/bin/nexus-recovery
	install -Dm644 applications/nexus-recovery.desktop $(S)/applications/nexus-recovery.desktop
	install -Dm755 gaming/nexus-setup-gaming $(DESTDIR)/usr/bin/nexus-setup-gaming
	install -Dm644 gaming/nexus-boost.service $(DESTDIR)/usr/lib/systemd/user/nexus-boost.service
	install -Dm755 applications/toncew-first-login $(DESTDIR)/usr/libexec/toncew-first-login
	install -Dm644 desktop/config/toncew-first-login.desktop $(DESTDIR)/etc/xdg/autostart/toncew-first-login.desktop
	install -Dm644 desktop/config/locale.conf $(DESTDIR)/etc/locale.conf
	install -Dm644 desktop/config/kdeglobals $(DESTDIR)/etc/xdg/kdeglobals
	install -Dm644 desktop/config/nexus-env.sh $(DESTDIR)/etc/xdg/plasma-workspace/env/nexus.sh
	install -Dm644 desktop/config/mimeapps.list $(DESTDIR)/etc/xdg/mimeapps.list

test:
	cargo test --locked --offline
	PYTHONPATH=applications python3 -m unittest discover -s tests -v
	for script in applications/nexus.sh applications/nexus-personalizacion applications/nexus-drivers applications/nexus-updates applications/nexus-recovery applications/toncew-first-login gaming/nexus-setup-gaming scripts/build-iso.sh; do bash -n "$$script"; done

.PHONY: install test
