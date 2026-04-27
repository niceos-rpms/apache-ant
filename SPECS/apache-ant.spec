%global _hardened_build 1

%global hamcrest_ver     2.2
%global maven_tasks_ver  2.1.3

%global ant_prefix       %{_var}/opt/%{name}
%global ant_bindir       %{ant_prefix}/bin
%global ant_libdir       %{ant_prefix}/lib

Name:           apache-ant
Version:        1.10.15
Release:        1%{?dist}
Summary:        Apache Ant - a tool for automating project builds
Summary(ru):    Apache Ant — инструмент для автоматизации сборки проектов
License:        Apache-2.0 AND BSD-3-Clause
URL:            http://ant.apache.org
Source0:        https://archive.apache.org/dist/ant/source/apache-ant-%{version}-src.tar.xz
Source1:        https://repo1.maven.org/maven2/org/hamcrest/hamcrest/%{hamcrest_ver}/hamcrest-%{hamcrest_ver}.jar
Source2:        https://packages.vmware.com/photon/photon_sources/1.0/maven-ant-tasks-%{maven_tasks_ver}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  (openjdk11 or openjdk17 or openjdk22)
Requires:       (openjdk11 or openjdk17 or openjdk22)

BuildArch:      noarch

%description
Apache Ant is a Java library and command-line tool for automating software build
processes. It is commonly used to compile, assemble, test, and deploy Java
applications using XML build files.

%description -l ru
Apache Ant — это библиотека и утилита командной строки на Java для автоматизации
сборки программного обеспечения. Обычно используется для компиляции, сборки,
тестирования и развёртывания приложений с помощью XML-файлов сборки.

%package        -n ant-scripts
Summary:        Build scripts for Apache Ant
Summary(ru):    Скрипты сборки для Apache Ant
Requires:       %{name} = %{version}-%{release}
Requires:       python3

%description -n ant-scripts
The ant-scripts subpackage contains helper scripts for building projects with
Apache Ant. These scripts can be used to automate common build tasks and related
workflows.

%description -l ru -n ant-scripts
Подпакет ant-scripts содержит вспомогательные скрипты для сборки проектов с помощью
Apache Ant. Эти скрипты помогают автоматизировать типовые задачи сборки и связанные
с ними операции.

%prep
%setup -q -T -D -b0 -a2

%build

%install
ANT_DIST_DIR=%{buildroot}%{ant_prefix}
cp %{SOURCE1} ./lib/optional

export JAVA_HOME=$(echo %{_libdir}/jvm/OpenJDK-*)

mkdir -p -m 700 ${ANT_DIST_DIR}
./bootstrap.sh && ./build.sh -Ddist.dir=${ANT_DIST_DIR}

cp %{_builddir}/%{name}-%{version}/maven-ant-tasks-%{maven_tasks_ver}/maven-ant-tasks-%{maven_tasks_ver}.jar \
    %{buildroot}%{ant_libdir}

mkdir -p %{buildroot}%{_datadir}/java/ant %{buildroot}%{_bindir}

for jar in %{buildroot}%{ant_libdir}/*.jar; do
  jarname=$(basename "$jar" .jar)
  ln -sfv %{ant_libdir}/${jarname}.jar %{buildroot}%{_datadir}/java/ant/${jarname}.jar
done

rm -f %{buildroot}%{ant_bindir}/*.bat \
      %{buildroot}%{ant_bindir}/*.cmd

for b in %{buildroot}%{ant_bindir}/*; do
  binaryname=$(basename "$b")
  ln -sfv %{ant_bindir}/${binaryname} %{buildroot}%{_bindir}/${binaryname}
done

MAVEN_ANT_TASKS_DIR=%{buildroot}%{ant_prefix}/maven-ant-tasks
mkdir -p -m 700 ${MAVEN_ANT_TASKS_DIR}

cp %{_builddir}/%{name}-%{version}/maven-ant-tasks-%{maven_tasks_ver}/LICENSE \
   %{_builddir}/%{name}-%{version}/maven-ant-tasks-%{maven_tasks_ver}/NOTICE \
   %{_builddir}/%{name}-%{version}/maven-ant-tasks-%{maven_tasks_ver}/README.txt \
   ${MAVEN_ANT_TASKS_DIR}

chown -R root:root ${MAVEN_ANT_TASKS_DIR}
chmod 644 ${MAVEN_ANT_TASKS_DIR}/*

%check
export JAVA_HOME=$(echo %{_libdir}/jvm/OpenJDK-*)
bootstrap/bin/ant -v run-tests

%files
%defattr(-,root,root)
%dir %{ant_bindir}
%dir %{ant_libdir}
%dir %{_datadir}/java/ant
%dir %{ant_prefix}/maven-ant-tasks
%{_bindir}/ant
%{_bindir}/antRun
%{ant_bindir}/ant
%{ant_bindir}/antRun
%{ant_libdir}/*
%{_datadir}/java/ant/*.jar
%license %{ant_prefix}/maven-ant-tasks/LICENSE
%doc %{ant_prefix}/maven-ant-tasks/README.txt
%doc %{ant_prefix}/maven-ant-tasks/NOTICE

%files -n ant-scripts
%defattr(-,root,root)
%{_bindir}/antRun.pl
%{_bindir}/complete-ant-cmd.pl
%{_bindir}/runant.py
%{_bindir}/runant.pl
%{ant_bindir}/antRun.pl
%{ant_bindir}/complete-ant-cmd.pl
%{ant_bindir}/runant.py
%{ant_bindir}/runant.pl

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.10.15-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
