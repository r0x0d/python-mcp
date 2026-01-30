%global extras cli,rich,ws

Name:           python-mcp
Version:        1.26.0
Release:        %autorelease
Summary:        Model Context Protocol SDK

License:        MIT
URL:            https://modelcontextprotocol.io
Source:         %{pypi_source mcp}

# The uv-dynamic-version library is not present in Fedora 43, only Fedora 44.
# The below patch is replacing the dependency for `hatch-vcs`, as the sole
# purpose is to detect the version for this library.
Patch:          replace-uv-dynamic-version-with-hatchling-vcs.diff

BuildArch:      noarch
BuildRequires:  python3-devel
BuildRequires:  tomcli
# Test dependencies
BuildRequires:  python3-pytest


%global _description %{expand:
The Model Context Protocol allows applications to provide context for LLMs in a
standardized way, separating the concerns of providing context from the actual
LLM interaction. This Python SDK implements the full MCP specification.}

%description %_description

%package -n     python3-mcp
Summary:        %{summary}

%description -n python3-mcp %_description

%pyproject_extras_subpkg -n python3-mcp %{extras}


%prep
%autosetup -p1 -n mcp-%{version}

# relax dependency for pyjwt[crypto] as f43 has 2.8.0 and rawhide has 2.10+.
tomcli set pyproject.toml arrays replace project.dependencies '^pyjwt\[crypto\].*$' "pyjwt[crypto]>=2.8.0,<=2.11.0"


%generate_buildrequires
%pyproject_buildrequires -x %{extras}


%build
%pyproject_wheel


%install
%pyproject_install
# Add top-level Python module names here as arguments, you can use globs
%pyproject_save_files -l mcp


%check
%pyproject_check_import
%pytest


%files -n python3-mcp -f %{pyproject_files}
%license LICENSE
%doc README.md
%doc SECURITY.md

%changelog
%autochangelog
