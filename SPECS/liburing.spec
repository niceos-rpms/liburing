Name:           liburing
Version:        2.11
Release:        1%{?dist}
Summary:        Library for asynchronous I/O using io_uring
Summary(ru):    Библиотека для асинхронного ввода-вывода с использованием io_uring

License:        (GPL-2.0-only WITH Linux-syscall-note OR MIT) AND (LGPL-2.0-or-later OR MIT)
URL:            https://git.kernel.dk/cgit/liburing/
Source0:        https://brick.kernel.dk/snaps/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig

%description
liburing provides a userspace interface to Linux io_uring, enabling efficient
asynchronous I/O operations for applications.

%description -l ru
Библиотека liburing предоставляет пользовательский интерфейс к Linux io_uring,
позволяя приложениям эффективно выполнять асинхронные операции ввода-вывода.

%package devel
Summary:        Development files for liburing
Summary(ru):    Файлы для разработки с liburing
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Headers, pkg-config files, and symlinks required to build applications with
liburing.

%description -l ru -n %{name}-devel
Заголовочные файлы, pkg-config и симлинки, необходимые для разработки приложений
с использованием liburing.

%prep
%autosetup -p1

%build
%set_build_flags
./configure \
    --prefix=%{_prefix} \
    --libdir=%{_libdir} \
    --libdevdir=%{_libdir} \
    --mandir=%{_mandir} \
    --includedir=%{_includedir} \
    --use-libc

%make_build

%install
%make_install

%{_fixperms} %{buildroot}/*

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%{_libdir}/liburing.so.*
%{_libdir}/liburing-ffi.so.*

%files devel
%{_includedir}/liburing
%{_includedir}/liburing/*
%{_includedir}/liburing.h
%{_libdir}/liburing.so
%{_libdir}/liburing-ffi.so
%exclude %{_libdir}/liburing.a
%exclude %{_libdir}/liburing-ffi.a
%{_libdir}/pkgconfig/*
%{_mandir}/man2/*
%{_mandir}/man3/*
%{_mandir}/man7/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 2.11-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
