%global tl_name xfrac
%global tl_revision 77682

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	Split-level fractions
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/xfrac
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xfrac.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xfrac.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xfrac.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package uses the interface defined by LaTeX templates to provide
flexible split-level fractions via the \sfrac macro. This is both a
demonstration of the power of the template concept and also a useful
addition to the available functionality in LaTeX2e.

