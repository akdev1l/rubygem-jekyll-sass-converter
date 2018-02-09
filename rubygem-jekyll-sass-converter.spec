%{!?_pkgdocdir:%global _pkgdocdir %{_docdir}/%{name}-%{version}}
%global git_url https://raw.githubusercontent.com/jekyll/%{gem_name}/master
%global gem_name jekyll-sass-converter

Name:		rubygem-%{gem_name}
Version:	1.5.0
Release:	3%{?dist}
Summary:	Basic Sass converter for Jekyll

License:	MIT
URL:		https://github.com/jekyll/%{gem_name}
Source0:	https://rubygems.org/downloads/%{gem_name}-%{version}.gem
Source1:	%{git_url}/History.markdown#/%{gem_name}-History.markdown
Source2:	%{git_url}/LICENSE.txt#/%{gem_name}-LICENSE.txt
Source3:	%{git_url}/README.md#/%{gem_name}-README.markdown

BuildArch:	noarch
BuildRequires:	rubygems-devel

%description
Let Jekyll build your Sass and SCSS!


%package doc
Summary:	Documentation files for %{name}

%description doc
This package contains the documentation files for %{name}.


%prep
%{__rm} -rf %{gem_name}-%{version}
%{_bindir}/gem unpack %{SOURCE0}
%setup -DTqn %{gem_name}-%{version}
%{_bindir}/gem spec %{SOURCE0} -l --ruby > %{gem_name}.gemspec


%build
%{_bindir}/gem build %{gem_name}.gemspec
%gem_install


%install
%{__mkdir} -p %{buildroot}%{gem_dir}
%{__cp} -a ./%{gem_dir}/* %{buildroot}%{gem_dir}
%{__install} -pm0644 %{SOURCE1} ./History.markdown
%{__install} -pm0644 %{SOURCE2} ./LICENSE
%{__install} -pm0644 %{SOURCE3} ./README.markdown


%files
%exclude %{gem_cache}
%license LICENSE
%doc History.markdown README.markdown
%{gem_instdir}
%{gem_spec}

%files doc
%doc %{_pkgdocdir}
%doc %{gem_docdir}


%changelog
* Fri Feb 09 2018 Fedora Release Engineering <releng@fedoraproject.org> - 1.5.0-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_28_Mass_Rebuild

* Thu Jul 27 2017 Fedora Release Engineering <releng@fedoraproject.org> - 1.5.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_27_Mass_Rebuild

* Sun Apr 09 2017 Björn Esser <besser82@fedoraproject.org> - 1.5.0-1
- Update to 1.5.0 (rhbz#1395000)

* Sat Feb 11 2017 Fedora Release Engineering <releng@fedoraproject.org> - 1.4.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_26_Mass_Rebuild

* Tue Aug 23 2016 Björn Esser <fedora@besser82.io> - 1.4.0-1
- initial import (#1368846)

* Sun Aug 21 2016 Björn Esser <fedora@besser82.io> - 1.4.0-0.1
- initial rpm-release (#1368846)
