%def_with check

Name: tg-ws-proxy
Version: 1.12.0
Release: alt1

Summary: Local MTProto proxy server for partial bypassing of Telegram loading
Group: Other
License: MIT
Url: https://github.com/Flowseal/tg-ws-proxy
Vcs: https://github.com/Flowseal/tg-ws-proxy.git
BuildArch: noarch

Source0: %name-%version.tar
Source1: %name.desktop

Patch: %name-alt-disable-updates.patch

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-hatchling
BuildRequires: ImageMagick
%if_with check
BuildRequires: python3-module-pyperclip
BuildRequires: python3-module-certifi
BuildRequires: python3-module-httpx
BuildRequires: python3-module-h2
BuildRequires: python3-module-psutil
BuildRequires: python3-module-cryptography
BuildRequires: python3-module-Pillow
BuildRequires: python3-module-customtkinter
BuildRequires: python3-module-pystray
%endif

%description
%summary.

%prep
%setup
%patch -p1

%build
%pyproject_build

%install
%pyproject_install
magick icon.ico[0] %name.png
install -Dm644 %name.png %buildroot%_iconsdir/hicolor/256x256/apps/%name.png
install -Dm644 %SOURCE1 %buildroot%_desktopdir/%name.desktop
touch %buildroot%python3_sitelibdir/utils/.externally_managed
rm -f %buildroot%python3_sitelibdir/__pycache__/{windows,macos}.* 
rm -f %buildroot%_bindir/%name-tray-{win,macos}
rm -f %buildroot%python3_sitelibdir/{windows,macos}.py

%check
%pyproject_run_unittest

%files
%doc docs/README.md LICENSE
%_desktopdir/%name.desktop
%_iconsdir/hicolor/256x256/apps/%name.png
%_bindir/%name
%_bindir/%name-tray-linux
%python3_sitelibdir/linux.py
%python3_sitelibdir/proxy/
%python3_sitelibdir/utils/
%python3_sitelibdir/ui/
%python3_sitelibdir/*.dist-info/
%python3_sitelibdir/__pycache__/linux.*

%changelog
* Sat Nov 21 2026 Maxim Olyunin <kislyipi@altlinux.org> 1.12.0-alt1
- Initial build for ALT Linux.
