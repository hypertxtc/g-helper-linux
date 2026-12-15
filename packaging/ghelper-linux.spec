# SPDX-License-Identifier: GPL-3.0-or-later

Name:           ghelper-linux
Version:        %{?gh_version}%{!?gh_version:0.4.7}
Release:        1%{?dist}
Summary:        G-Helper style control centre for ASUS laptops on Linux

License:        GPL-3.0-or-later
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

Requires:       python3 >= 3.10
Requires:       python3-gobject
Requires:       python3-dbus
Requires:       gtk4
Requires:       libadwaita
Requires:       gdk-pixbuf2
Requires:       asusctl
Requires:       cardwire
Recommends:     polkit

BuildRequires:  python3
BuildRequires:  python3-gobject
BuildRequires:  python3-dbus
BuildRequires:  gtk4
BuildRequires:  libadwaita
BuildRequires:  desktop-file-utils
BuildRequires:  appstream

%description
A small GTK4/libadwaita front end for asusd and cardwire. Provides performance
profiles, custom fan curves, power limits, GPU modes, firmware GPU switches,
panel overdrive, refresh-rate control and battery charge limits for ASUS
laptops.

%prep
%setup -q

%build

%install
make install DESTDIR=%{buildroot} PREFIX=/usr

%check
export PYTHONPATH="$PWD/src"
%{__python3} -m unittest discover -s tests -v
desktop-file-validate \
    %{buildroot}%{_datadir}/applications/io.github.ghelperlinux.GHelper.desktop
# The metainfo has its homepage and bug tracker, so validation must pass
# outright; the only remaining note is pedantic (uppercase component ID).
appstreamcli validate --no-net \
    %{buildroot}%{_datadir}/metainfo/io.github.ghelperlinux.GHelper.metainfo.xml

%files
%license LICENSE
%doc README.md
%{_bindir}/ghelper-linux
%{_prefix}/lib/ghelper-linux
%{_datadir}/applications/io.github.ghelperlinux.GHelper.desktop
%{_datadir}/metainfo/io.github.ghelperlinux.GHelper.metainfo.xml
%{_mandir}/man1/ghelper-linux.1*
%{_datadir}/icons/hicolor/scalable/apps/io.github.ghelperlinux.GHelper.svg
%{_datadir}/icons/hicolor/128x128/apps/io.github.ghelperlinux.GHelper.png
%{_prefix}/lib/systemd/user/ghelper-automation.service
%{_prefix}/lib/udev/rules.d/60-ghelper-hotkeys.rules
%{_libexecdir}/ghelper-linux/rescan-pci
%{_libexecdir}/ghelper-linux/setup-fix
%{_datadir}/polkit-1/actions/io.github.ghelperlinux.GHelper.policy

%changelog
* Tue Dec 15 2026 Atlas <atlas@hypertextcoffee.com> - 0.4.7-1
- Migrate built-in update checking, setup.sh, package metadata, and
  documentation from GitHub to Forgejo (git.hypertextcoffee.com)

* Sat Nov 21 2026 Atlas <atlas@hypertextcoffee.com> - 0.4.6-1
- Add background and manual GitHub Releases update checking with an update
  banner, release notes / copy-command dialog, and Settings -> About toggle
- Add ghelper-linux --quit for single-instance shutdown, and teach setup.sh
  to cleanly stop any running instance before relaunching the updated version

* Fri Nov 20 2026 Atlas <atlas@hypertextcoffee.com> - 0.4.5-1
- Fix GNOME Mutter "Can't set layout mode" refresh-rate failure by only sending
  layout-mode when supports-changing-layout-mode is enabled
- Fix AMD iGPU + NVIDIA dGPU telemetry classification in Ultimate MUX mode so
  NVML reports the NVIDIA dGPU temperature and wattage
- Add charge_full_design and current_now * voltage_now fallbacks for
  charge-based batteries (BAT1 health % and live wattage)
- Show a friendly toast when clicking Eco/Optimized/Smart in Ultimate MUX mode,
  and preserve the GPU live readout across periodic refreshes

* Fri Nov 20 2026 Atlas <atlas@hypertextcoffee.com> - 0.4.4-1
- Add one-command setup.sh bootstrap installer for Zorin OS 18 / Ubuntu 24.04+,
  Fedora and Arch, plus a headless Ubuntu 24.04 asusctl .deb build script and
  CI job
- Add an in-app Setup Check / first-run onboarding window and Settings actions
  with NVIDIA, Wayland, BPF LSM and hotkey diagnostics, Copy diagnostics, and
  allowlisted pkexec repairs via ghelper-setup-fix

* Fri Nov 20 2026 Atlas <atlas@hypertextcoffee.com> - 0.4.3-1
- Require cardwire and asusctl at install time alongside python3 >= 3.10,
  gdk-pixbuf2, python3-gobject, python3-dbus, gtk4, and libadwaita, and
  recommend polkit for Rescan dGPU

* Fri Nov 20 2026 Atlas <atlas@hypertextcoffee.com> - 0.4.2-1
- Fix Fans and Power reading the last profile's EPP instead of the active
  profile's EPP, and block programmatic VerticalSlider range clamping from
  triggering unintended PPT commits
- Add live temperature/RPM overlay and readout to fan charts plus a Fan
  Profiles status label (BIOS default, Custom active, Unsaved changes)
- Add optional MID fan chart, hwmon fan3 telemetry, MID fan presets, and
  the fPPT (PL3) power-limit slider on models that expose them

* Fri Nov 20 2026 Atlas <atlas@hypertextcoffee.com> - 0.4.1-1
- Sync profile switches and AC/battery transitions with tuned-ppd /
  power-profiles-daemon (org.freedesktop.UPower.PowerProfiles) so TuneD's
  balanced-battery profile no longer overwrites asusd on unplug
- Subscribe to asusd PlatformProfile and UPower OnBattery D-Bus signals
  with transition and settle guards to prevent stale-poll reverts and
  UI flicker
- Increment dbusmenu layout revisions on tray updates, initialize dbus-glib
  thread locks, and report PowerProfiles status in --check

* Fri Nov 20 2026 Atlas <atlas@hypertextcoffee.com> - 0.4.0-1
- Add GNOME (Mutter D-Bus), Hyprland (hyprctl) and wlroots (wlr-randr)
  refresh-rate backends, and decouple Panel Overdrive so it works on any
  desktop
- Add proprietary NVIDIA dGPU telemetry via NVML (ctypes) without waking
  runtime-suspended GPUs
- Add ROG Slash Lighting and AniMe Matrix control via asusd D-Bus
  introspection, with main-window and Settings UI plus --check diagnostics

* Fri Nov 20 2026 Atlas <atlas@hypertextcoffee.com> - 0.3.2-1
- Attach the GLib main loop before the first session-bus connection, so the
  KWin helper loading at startup can no longer break the tray icon
- Add regression tests that import the app, tray and KWin helper in separate
  processes and check the default main loop is set

* Fri Nov 20 2026 Atlas <atlas@hypertextcoffee.com> - 0.3.1-1
- Centre the mode card on the whole screen and sit it near the bottom edge
  instead of a fixed fraction of the work area
- Load the KWin placement watcher at startup so the first card after a launch
  is positioned as well

* Fri Nov 20 2026 Atlas <atlas@hypertextcoffee.com> - 0.3.0-1
- Remember the chosen mode per power source; asusd restores it on plug and
  unplug, even while the window is closed
- Show a small bottom-centre card naming the mode when the power source
  changes, and when a hotkey switches the mode while the window is hidden
- Share one profile name/icon table between the windows, the overlay and the
  --profile command

* Wed Nov 18 2026 Atlas <atlas@hypertextcoffee.com> - 0.2.6-1
- Headless UI smoke tests build the real application and every window, and
  fail on any GTK critical
- CI runs the UI tests under Xvfb with private session and system buses

* Tue Nov 17 2026 Atlas <atlas@hypertextcoffee.com> - 0.2.5-1
- Fans and Power: distinct auto-apply labels, Apply Power Limits with the
  sliders, and sliders that use the spare height
- Status text no longer styled like a link
- Hotkeys opens compact with a mapped-keys header and an empty-state hint
- Battery limit labelled separately from live charge; keyboard colour swatch
  has a border and a tooltip

* Tue Nov 17 2026 Atlas <atlas@hypertextcoffee.com> - 0.2.4-1
- Installs work from any prefix: the polkit policy and the launcher follow
  PREFIX, and the automation unit finds the binary through PATH
- --page opens only the requested window; the asusd banner shows the live
  error instead of the startup message
- Settings no longer retries a failed refresh in a tight loop when asusd
  is unavailable
- AC/battery automation resumes after the user leaves Smart or Manual mode;
  the tray keeps profile and GPU radios in separate groups
- nouveau dGPU temperatures are reported when no amdgpu dGPU is present
- CI checks the pip entry point, the desktop entry and installer parity;
  --check reports the resolved rescan helper

* Tue Nov 17 2026 Atlas <atlas@hypertextcoffee.com> - 0.2.3-1
- Refresh-rate control is read-only off KDE Plasma, with an explanation
- AppStream metadata links to the homepage and issue tracker
- CI builds a Debian package as well as the RPM

* Tue Nov 17 2026 Atlas <atlas@hypertextcoffee.com> - 0.2.2-1
- Tray menu switches GPU modes: Eco, Standard, Smart and Optimized
- Boot sound toggle in Settings -> Startup
- GPU section and tray tooltip show when a reboot is required

* Tue Nov 17 2026 Atlas <atlas@hypertextcoffee.com> - 0.2.1-1
- Smart GPU mode: keep the dGPU blocked except for launched apps
- Main window names Smart and Manual instead of claiming Standard
- AC/battery automation leaves Smart and Manual modes alone
- GPU decisions are unit tested; no UI stalls or raw cardwire errors
  when the dGPU is absent
- Installing no longer rewrites the tracked icon

* Tue Nov 17 2026 Atlas <atlas@hypertextcoffee.com> - 0.2.0-1
- Silent / Balanced / Turbo profiles with editable fan curves
- Fan-curve presets, copy between profiles, JSON import/export
- cardwire GPU modes: Eco and Standard switch at runtime, no reboot
- Firmware GPU MUX and dGPU switches, plus a Rescan dGPU action
- Battery charge limit, health, and live charge/wattage/runtime readouts
- Keyboard Aura lighting and animation speed
- Fn / ROG hotkey reading and mapping with a bundled udev rule
- Refresh-rate switching and per-app dGPU launching
- Window opens next to the KDE panel on any screen edge
- AppStream metadata and a man page

* Tue Nov 17 2026 Atlas <atlas@hypertextcoffee.com> - 0.1.0-1
- Initial package
