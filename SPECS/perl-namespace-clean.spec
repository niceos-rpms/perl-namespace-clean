# RU: Опциональные тесты (тянут perl-Variable-Magic) выключены по умолчанию.
# EN: Optional tests (pull in perl-Variable-Magic) are disabled by default.
%bcond_without optional_tests

# RU: Исключаем приватный пакет из автогенерации requires.
# EN: Exclude a private package from auto-generated requires.
%global __requires_exclude %{?__requires_exclude:%{__requires_exclude}|}^perl\\(namespace::clean::_Util\\)

Name:           perl-namespace-clean
Version:        0.27
Release:        1%{?dist}
Summary:        Keep your namespace tidy
Summary(ru):    Поддержание порядка в пространстве имён

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/namespace-clean
Source0:        https://cpan.metacpan.org/authors/id/R/RI/RIBASUSHI/namespace-clean-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(B::Hooks::EndOfScope) >= 0.12
BuildRequires:  perl(Package::Stash) >= 0.23
%if %{with optional_tests}
BuildRequires:  perl(Variable::Magic)
%endif

Requires:       perl(B::Hooks::EndOfScope) >= 0.12
Requires:       perl(Package::Stash) >= 0.23

%{?perl_default_filter}

%description
When you define or import functions into a Perl package, they also become
available as methods. This can complicate subclassing and multiple inheritance.
The namespace::clean pragma removes previously declared or imported symbols at
the end of the package's compile cycle: code inside the package still works,
but the functions do not show up as methods on classes or instances.

%description -l ru
При определении или импорте функций в Perl-пакет они становятся доступны и как
методы, что может осложнять наследование и множественное наследование. pragma
namespace::clean удаляет ранее объявленные или импортированные символы в конце
компиляции пакета: внутри самого пакета функции продолжают работать, но не
отображаются как методы класса или экземпляров.

%prep
%autosetup -n namespace-clean-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor

%make_build

%install
make pure_install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%doc Changes t/

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.27-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
