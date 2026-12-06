# Razer Control

Clean, modern frontend for the OpenRazer daemon built with libadwaita and GTK 4.

## Features

- **Lighting effects** – Control per‑key and global lighting.
- **Color settings** – Choose colors for devices with ease.
- **Brightness control** – Adjust keyboard backlight brightness.

## Tested Devices

- Razer Huntsman V3 Pro

## Prerequisites

Before installing, make sure:

* The **OpenRazer** daemon is installed and running.
* Your user is a member of the `plugdev` group.
* **Python ≥ 3.10** is available.

## Installation

The repository ships with an `install.sh` script that automates the setup.

```bash
chmod +x install.sh
./install.sh
```

The script performs the following steps:

1. Installs the Python package in editable mode.
2. Copies the desktop entry to `~/.local/share/applications/`.
3. Updates the desktop database so the application appears in menus.

After the script finishes, start the application with:

```bash
razer-control
```

## Uninstallation

To remove the application entirely, run the provided `uninstall.sh` script:

```bash
./uninstall.sh
```

`uninstall.sh` performs the following:

- Uninstalls the Python package via `pip uninstall -y razer-control`.
- Deletes the executable `~/.local/bin/razer-control` and the desktop file
  `~/.local/share/applications/de.dalu_wins.RazerControl.desktop`.
- Updates system databases (`update-desktop-database`, `gtk-update-icon-cache`)
  so the entry and icon are removed from menus.
- Prints a confirmation message when complete.

## License

MIT
