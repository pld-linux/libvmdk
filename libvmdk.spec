#
# Conditional build:
%bcond_without	python	# Python (3) bindings
%bcond_without	python3	# CPython 3.x bindings
#
%if %{without python}
%undefine	with_python3
%endif
# see m4/${libname}.m4 />= for required version of particular library
%define		libbfio_ver		20201125
%define		libcdata_ver		20230108
%define		libcerror_ver		20120425
%define		libcfile_ver		20160409
%define		libclocale_ver		20120425
%define		libcnotify_ver		20120425
%define		libcpath_ver		20180716
%define		libcsplit_ver		20120701
%define		libcthreads_ver		20160404
%define		libfcache_ver		20191109
%define		libfdata_ver		20201129
%define		libfvalue_ver		20200711
%define		libuna_ver		20230702
Summary:	Library to access the VMware Virtual Disk (VMDK) format
Summary(pl.UTF-8):	Biblioteka dostępu do formatu VMware Virtual Disk (VMDK)
Name:		libvmdk
Version:	20260714
Release:	1
License:	LGPL v3+
Group:		Libraries
#Source0Download: https://github.com/libyal/libvmdk/releases
Source0:	https://github.com/libyal/libvmdk/releases/download/%{version}/%{name}-alpha-%{version}.tar.gz
# Source0-md5:	db3cfd4223c01bb78408128f0bc1b629
URL:		https://github.com/libyal/libvmdk/
BuildRequires:	autoconf >= 2.71
BuildRequires:	automake >= 1.6
BuildRequires:	gettext-tools >= 0.21
BuildRequires:	libbfio-devel >= %{libbfio_ver}
BuildRequires:	libcdata-devel >= %{libcdata_ver}
BuildRequires:	libcerror-devel >= %{libcerror_ver}
BuildRequires:	libcfile-devel >= %{libcfile_ver}
BuildRequires:	libclocale-devel >= %{libclocale_ver}
BuildRequires:	libcnotify-devel >= %{libcnotify_ver}
BuildRequires:	libcpath-devel >= %{libcpath_ver}
BuildRequires:	libcsplit-devel >= %{libcsplit_ver}
BuildRequires:	libcthreads-devel >= %{libcthreads_ver}
BuildRequires:	libfcache-devel >= %{libfcache_ver}
BuildRequires:	libfdata-devel >= %{libfdata_ver}
BuildRequires:	libfvalue-devel >= %{libfvalue_ver}
# or libfuse >= 2.6
BuildRequires:	libfuse3-devel >= 3.0
BuildRequires:	libuna-devel >= %{libuna_ver}
BuildRequires:	libtool >= 2:2
%{?with_python3:BuildRequires:	python3-devel >= 1:3.10}
BuildRequires:	zlib-devel >= 1.2.5
Requires:	libbfio%{?_isa} >= %{libbfio_ver}
Requires:	libcdata%{?_isa} >= %{libcdata_ver}
Requires:	libcerror%{?_isa} >= %{libcerror_ver}
Requires:	libcfile%{?_isa} >= %{libcfile_ver}
Requires:	libclocale%{?_isa} >= %{libclocale_ver}
Requires:	libcnotify%{?_isa} >= %{libcnotify_ver}
Requires:	libcpath%{?_isa} >= %{libcpath_ver}
Requires:	libcsplit%{?_isa} >= %{libcsplit_ver}
Requires:	libcthreads%{?_isa} >= %{libcthreads_ver}
Requires:	libfcache%{?_isa} >= %{libfcache_ver}
Requires:	libfdata%{?_isa} >= %{libfdata_ver}
Requires:	libfvalue%{?_isa} >= %{libfvalue_ver}
Requires:	libuna%{?_isa} >= %{libuna_ver}
Requires:	zlib%{?_isa} >= 1.2.5
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
libvmdk is a library to access the VMware Virtual Disk (VMDK) image
format.

Read supported formats:
- RAW (flat)
- COWD version 1 (sparse)
- VMDK version 1, 2 and 3 (sparse)

Supported VMDK format features:
* delta links
* grain compression (as of version 20131209)
* data markers (as of version 20140416)

VMDK format features not supported at the moment:
- images that use a physical device
- changed block tracking (CBT) (supported by VMDK version 3 (sparse))
 / change tracking file

Work in progress:
- Dokan library support
- Thread-safety in handle API functions

%description -l pl.UTF-8
libvmdk to biblioteka służąca do dostępu do formatu obrazów VMware
Virtual Disk (VMDK).

Obsługuje odczyt formatów:
- RAW (płaski)
- COWD w wersji 1 (rzadki)
- VMDK w wersji 1, 2 i 3 (rzadki)

Obsługiwana funkcjonalność obrazów:
- dowiązania różnic
- kompresja ziarnista (w wersji 20131209)
- znaczniki danych (w wersji 20140416)

Funkcjonalność formatu VMDK obecnie nie obsługiwana:
- obrazy wykorzystujące urządzenia fizyczne
- śledzenie zmienionych bloków (CBT) (obsługiwane przez rzadkie VMDK w
  wersji 3) / pliki śledzenia zmian

W trakcie implementacji:
- obsługa biblioteki Dokan
- obsługa wątków w funkcjach API uchwytów

%package devel
Summary:	Header files for libvmdk library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libvmdk
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	libbfio-devel%{?_isa} >= %{libbfio_ver}
Requires:	libcdata-devel%{?_isa} >= %{libcdata_ver}
Requires:	libcerror-devel%{?_isa} >= %{libcerror_ver}
Requires:	libcfile-devel%{?_isa} >= %{libcfile_ver}
Requires:	libclocale-devel%{?_isa} >= %{libclocale_ver}
Requires:	libcnotify-devel%{?_isa} >= %{libcnotify_ver}
Requires:	libcpath-devel%{?_isa} >= %{libcpath_ver}
Requires:	libcsplit-devel%{?_isa} >= %{libcsplit_ver}
Requires:	libcthreads-devel%{?_isa} >= %{libcthreads_ver}
Requires:	libfcache-devel%{?_isa} >= %{libfcache_ver}
Requires:	libfdata-devel%{?_isa} >= %{libfdata_ver}
Requires:	libfvalue-devel%{?_isa} >= %{libfvalue_ver}
Requires:	libuna-devel%{?_isa} >= %{libuna_ver}
Requires:	zlib-devel%{?_isa} >= 1.2.5

%description devel
Header files for libvmdk library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libvmdk.

%package static
Summary:	Static libvmdk library
Summary(pl.UTF-8):	Statyczna biblioteka libvmdk
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static libvmdk library.

%description static -l pl.UTF-8
Statyczna biblioteka libvmdk.

%package tools
Summary:	Tools to support the VMware Virtual Disk (VMDK) format
Summary(pl.UTF-8):	Narzędzia obsługujące format VMware Virtual Disk (VMDK)
Group:		Applications/File
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	libfuse3%{?_isa} >= 3.0

%description tools
Tools to support the VMware Virtual Disk (VMDK) format.

%description tools -l pl.UTF-8
Narzędzia obsługujące format VMware Virtual Disk (VMDK).

%package -n python3-pyvmdk
Summary:	Python 3 bindings for libvmdk library
Summary(pl.UTF-8):	Wiązania Pythona 3 do biblioteki libvmdk
Group:		Libraries/Python
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description -n python3-pyvmdk
Python 3 bindings for libvmdk library.

%description -n python3-pyvmdk -l pl.UTF-8
Wiązania Pythona 3 do biblioteki libvmdk.

%prep
%setup -q

%build
%{__gettextize}
%{__libtoolize}
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
%configure \
	PYTHON=%{__python3} \
	PYTHON_VERSION=3 \
	%{?with_python3:--enable-python}
%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# obsoleted by pkg-config
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libvmdk.la

%if %{with python3}
%{__rm} $RPM_BUILD_ROOT%{py3_sitedir}/pyvmdk.{la,a}
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog README
%{_libdir}/libvmdk.so.*.*.*
%ghost %{_libdir}/libvmdk.so.1

%files devel
%defattr(644,root,root,755)
%{_libdir}/libvmdk.so
%{_includedir}/libvmdk
%{_includedir}/libvmdk.h
%{_pkgconfigdir}/libvmdk.pc
%{_mandir}/man3/libvmdk.3*

%files static
%defattr(644,root,root,755)
%{_libdir}/libvmdk.a

%files tools
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/vmdkinfo
%attr(755,root,root) %{_bindir}/vmdkmount
%{_mandir}/man1/vmdkinfo.1*
%{_mandir}/man1/vmdkmount.1*

%if %{with python3}
%files -n python3-pyvmdk
%defattr(644,root,root,755)
%{py3_sitedir}/pyvmdk.cpython-*.so
%endif
