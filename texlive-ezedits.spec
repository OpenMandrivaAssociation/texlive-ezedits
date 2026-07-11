%global tl_name ezedits
%global tl_revision 72849

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	Commands for tracking document changes and notes
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/ezedits
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/ezedits.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/ezedits.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a package built for collaboratively editing LaTeX documents and
tracking changes. Through highly customizable commands, the user can
choose how their and their collaborators' modifications appear in the
document. Additional tools are provided to help keep track of where the
edits are made within the pdf.

