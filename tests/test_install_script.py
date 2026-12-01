"""Tests for scripts/install.ps1 copy behaviour.

The installer must copy each script from its own source path. Copying
hunt.ps1 over install.ps1 would leave the installed installer containing
the hunt script body.
"""
import os

INSTALL_PATH = os.path.join("scripts", "install.ps1")


def _read():
    with open(INSTALL_PATH, "r", encoding="utf-8") as f:
        return f.read()


def test_installer_resolves_its_own_source():
    content = _read()
    assert '$InstallSource = Join-Path "$PSScriptRoot" "install.ps1"' in content


def test_installer_does_not_copy_hunt_over_itself():
    content = _read()
    # The install.ps1 copy must not be sourced from $HuntSource.
    assert "Copy-Item -Path $HuntSource -Destination $InstallTarget" not in content


def test_installer_copies_both_scripts():
    content = _read()
    assert "Copy-Item -Path $HuntSource -Destination $HuntTarget" in content
    assert "Copy-Item -Path $InstallSource -Destination $InstallTarget" in content
