#!/bin/bash
set -e # Stop on errors

echo "--- 1. Install Python Package (Editable Mode) ---"
# -v shows progress so you can see where it's stuck
pip install .

echo "--- 2. Copy Desktop File ---"
mkdir -p ~/.local/share/applications
cp de.dalu_wins.RazerControl.desktop ~/.local/share/applications/

echo "--- 3. Update Databases ---"
update-desktop-database ~/.local/share/applications
gtk-update-icon-cache -f -t ~/.local/share/icons/hicolor

echo "Finished! If it doesn't appear in the menu, log in once more."