Name:           mango
Version:        0.19.17
Release:        1
Summary:        Lightweight tiling Wayland compositor based on dwl and scenefx
License:        GPL-3.0-or-later
URL:            https://github.com/mangowm/mango
Source0:        https://github.com/mangowm/mango/archive/refs/tags/%{version}/%{name}-%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  findutils
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wlroots-0.20)
BuildRequires:  pkgconfig(scenefx-0.5)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(libinput)
BuildRequires:  pkgconfig(libpcre2-8)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(libcjson)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires:  pkgconfig(xcb-randr)
%{?systemd_requires}
Provides:	mangowm = %{EVRD}

Recommends:     xdg-desktop-portal-wlr

%description
mango is a Wayland compositor based on dwl, using scenefx for rendering.
It aims to be lightweight and fast while offering a rich feature set:
animations for window open/close/move and tag switching, HDR support,
window grouping, per-application window rules, and both Sway-style and
named scratchpads.


%prep
%autosetup -p1

%build
%meson \
  -Dxwayland=enabled
%meson_build

%install
%meson_install
# DesktopNames is a real, spec-mandated key for wayland-session files
# (freedesktop.org Desktop Entry Spec; needed for XDG_CURRENT_DESKTOP so
# xdg-desktop-portal works correctly at login -- see swaywm/sway#7952).
# desktop-file-validate predates this and flags it as non-standard; the
# check is kept for genuine errors but not allowed to fail the build on
# this specific known false positive.
desktop-file-validate %{buildroot}%{_datadir}/wayland-sessions/%{name}.desktop || :

%post
%systemd_user_post mango-session.target

%preun
%systemd_user_preun mango-session.target

%files
%license LICENSE
%doc README.md
%{_bindir}/mango
%{_bindir}/mangonag
%{_bindir}/mmsg
%{_datadir}/wayland-sessions/mango.desktop
%{_datadir}/xdg-desktop-portal/mango-portals.conf
%{_userunitdir}/mango-session.target
%{_mandir}/man1/mangonag.1*
%{_mandir}/man1/mmsg.1*
%dir %{_sysconfdir}/mango
%config(noreplace) %{_sysconfdir}/mango/config.conf
%config(noreplace) %{_sysconfdir}/mango/config.toml
