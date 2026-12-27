
Summary: Xkb indicator 
Name: xxkb

%define version 1.6.1
%define prefix	/usr
%define datadir %{_datadir}
%define docdir %{_docdir}

Prefix: %{prefix}
Version: %{version}
Release: 1bc
Group: X11/Utilities
Source: %{name}-%{version}.tgz 

URL: http://www.tsu.ru/~pascal/other/%{name}-%{version}.tgz
Packager: Vladimir Bormotov <bor@vb.dn.ua>
Copyright: Ivan Pascal <pascal@tsu.ru>
BuildRoot: /var/tmp/%{name}-root

%description
small program for inication Xkb mode, store/restore keyboard mode for 
each window. twm, mwm, fvwm95, icewm, wmaker, enlightenment tested.
In versiopn 1.1 work WM docking!

%prep
%setup

%build
xmkmf
make PROJECROOT=%{prefix} PIXMAPDIR=%{datadir}/%{name}

%install
install -d $RPM_BUILD_ROOT%{prefix}/bin
install -d $RPM_BUILD_ROOT%{datadir}/%{name}
install -d $RPM_BUILD_ROOT%{docdir}/doc/%{name}-%{version}
install xxkb $RPM_BUILD_ROOT%{prefix}/bin
install -m 0644 *.xpm $RPM_BUILD_ROOT%{datadir}/%{name}
install -m 0644 README.koi8 XXkb.ad TODO.koi8 XXkb.ad CHANGES.koi8 $RPM_BUILD_ROOT%{docdir}/doc/%{name}-%{version}

%files
%defattr(-,root,root)

%dir %{prefix}/bin
%{prefix}/bin/xxkb
%{datadir}/%{name}/*.xpm

%doc README.koi8 TODO.koi8 XXkb.ad CHANGES.koi8

%changelog
* Mon Oct 30  2000 Serg Oskin <oskin@macomnet.ru>
- Use system specified macros _datadir and _docdir

* Thu Jun  3  1999 Vladimir Bormotov <bor@vb.dn.ua>
- xxkb.spec improvements

* Sat May 26  1999 Vladimir Bormotov <bor@vb.dn.ua>
- create xxkb.spec 

# end of file
