#!/bin/bash

echo "--- 1. Remove Python Package via Pip ---"
# Uninstall the package, whether installed normally or in 'editable' mode
pip uninstall -y razer-control

echo "--- 2. Remove Manual Entrypoint & Desktop File ---"
rm -f ~/.local/bin/razer-control
rm -f ~/.local/share/applications/de.dalu_wins.RazerControl.desktop

echo "--- 3. Update System Databases ---"
update-desktop-database ~/.local/share/applications
gtk-update-icon-cache -f -t ~/.local/share/icons/hicolor 2>/dev/null || true

echo "-----------------------------------------------"
echo "Uninstallation complete!"
echo "The app has been completely removed from the system."