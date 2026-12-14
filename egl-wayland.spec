%global wayland_protocols_version 1.49

Name:           egl-wayland
Version:        1.1.24
Release:        2%{?dist}
Summary:        EGLStream-based Wayland external platform
License:        MIT
URL:            https://github.com/NVIDIA/%{name}

Source0:        %{url}/archive/%{version}/%{name}-%{version}.tar.gz

# Wayland protocols are too old on RHEL 8/9:
Source1:        https://gitlab.freedesktop.org/wayland/wayland-protocols/-/releases/%{wayland_protocols_version}/downloads/wayland-protocols-%{wayland_protocols_version}.tar.xz

BuildRequires:  cmake
BuildRequires:  meson
BuildRequires:  libtool
BuildRequires:  pkgconfig(egl) >= 1.5
BuildRequires:  pkgconfig(eglexternalplatform) >= 1.1
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-egl-backend) >= 3
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-server)

# Required for directory ownership
Requires:       libglvnd-egl%{?_isa}

%description
EGL External Platform library to add client-side Wayland support to EGL on top
of EGLDevice and EGLStream families of extensions.

This library implements an EGL External Platform interface to work along with
EGL drivers that support the external platform mechanism.

%package devel
Summary:        EGLStream-based Wayland external platform development files
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
EGL External Platform library to add client-side Wayland support to EGL on top
of EGLDevice and EGLStream families of extensions.

This library implements an EGL External Platform interface to work along with
EGL drivers that support the external platform mechanism.

This package contains development files.

%prep
%autosetup -a 1

mkdir pkgconfig
cat > pkgconfig/wayland-protocols.pc << EOF
pkgdatadir=$(pwd)/wayland-protocols-%{wayland_protocols_version}

Name: Wayland Protocols
Description: Wayland protocol files
Version: %{wayland_protocols_version}
EOF

%build
export PKG_CONFIG_PATH=$(pwd)/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}
%meson
%meson_build

%install
%meson_install
find %{buildroot} -name '*.la' -delete

%files
%doc README.md
%license COPYING
%{_libdir}/libnvidia-egl-wayland.so.1
%{_libdir}/libnvidia-egl-wayland.so.1.*
%{_datadir}/egl/egl_external_platform.d/10_nvidia_wayland.json

%files devel
%{_datadir}/pkgconfig/wayland-eglstream-protocols.pc
%{_datadir}/wayland-eglstream/
%{_libdir}/libnvidia-egl-wayland.so
%{_libdir}/pkgconfig/wayland-eglstream.pc

%changelog
* Mon Dec 14 2026 Simone Caronni <negativo17@gmail.com> - 1.1.24-2
- Bundle wayland-protocols 1.49 instead of single protocol files.

* Thu Oct 08 2026 Simone Caronni <negativo17@gmail.com> - 1.1.24-1
- Update to 1.1.24.

* Wed Sep 30 2026 Simone Caronni <negativo17@gmail.com> - 1.1.23-1
- Update to 1.1.23.
- Bundle linux-dmabuf-v1 protocol from wayland-protocols 1.49.

* Fri Sep 04 2026 Simone Caronni <negativo17@gmail.com> - 1.1.22-1
- Update to 1.1.22.

* Wed Dec 10 2025 Simone Caronni <negativo17@gmail.com> - 1.1.21-1
- Update to 1.1.21.

* Thu Aug 07 2025 Simone Caronni <negativo17@gmail.com> - 1.1.20-1
- Update to 1.1.20.
- Do not patch in xml protocol definition, add it as source.

* Wed Apr 23 2025 Simone Caronni <negativo17@gmail.com> - 1.1.19-2
- Update to 1.1.19 final.

* Mon Mar 17 2025 Simone Caronni <negativo17@gmail.com> - 1.1.19~20250313gitf1fd514-1
- Update to latest snapshot.
- Trim changelog.
- Use a downloaded copy of the DRM syncobj protocol definition.

* Thu Sep 26 2024 Simone Caronni <negativo17@gmail.com> - 1.1.13.1-3
- Drop gbm ICD loader that went in egl-gbm (#163).

* Wed Aug 07 2024 Simone Caronni <negativo17@gmail.com> - 1.1.13.1-2
- Update build requirements.

* Mon Aug 05 2024 Simone Caronni <negativo17@gmail.com> - 1.1.13.1-1
- Update to 1.1.13.1 which includes the backported patch for driver 560+.

* Wed May 29 2024 Simone Caronni <negativo17@gmail.com> - 1.1.13-2
- Backport upstream patch.
