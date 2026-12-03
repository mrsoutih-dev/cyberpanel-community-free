#!/usr/bin/env bash

# In-place updater for the CyberPanel community fork. This intentionally calls
# the existing CyberPanel upgrade engine so service data and panel settings are
# preserved, while pinning all panel source downloads to this fork and branch.

set -euo pipefail

REPOSITORY="mrsoutih-dev/cyberpanel-community-free"
COMMUNITY_BRANCH="community-free-addons"
UPGRADE_URL="https://raw.githubusercontent.com/${REPOSITORY}/${COMMUNITY_BRANCH}/cyberpanel_upgrade.sh"

if [[ "$(id -u)" -ne 0 ]]; then
    echo "Run this update as root (use: sudo -i)." >&2
    exit 1
fi

if [[ ! -d /etc/cyberpanel || ! -f /usr/local/CyberCP/CyberCP/settings.py ]]; then
    echo "A CyberPanel installation was not found. This script updates an existing server; it does not install CyberPanel." >&2
    exit 1
fi

UPDATE_COMMAND=/usr/local/bin/cyberpanel-community-update
if [[ "$(readlink -f "$0" 2>/dev/null || printf '%s' "$0")" != "$UPDATE_COMMAND" ]]; then
    # Only persist this script when it was invoked from a real copy of the
    # updater. If it was piped directly into bash, $0 would point to bash itself.
    if [[ -f "$0" ]] \
        && head -n 1 "$0" | grep -qx '#!/usr/bin/env bash' \
        && grep -q 'REPOSITORY="mrsoutih-dev/cyberpanel-community-free"' "$0"; then
        install -o root -g root -m 0700 "$0" "$UPDATE_COMMAND"
    fi
fi

temporary_script=$(mktemp /usr/local/cyberpanel-community-upgrade.XXXXXX)
installed_script=/usr/local/cyberpanel_community_upgrade.sh
cleanup() {
    rm -f "$temporary_script" "$installed_script"
}
trap cleanup EXIT

if command -v curl >/dev/null 2>&1; then
    curl --fail --location --silent --show-error --retry 3 \
        "$UPGRADE_URL" --output "$temporary_script" || {
        echo "Could not download the community upgrade script." >&2
        exit 1
    }
elif command -v wget >/dev/null 2>&1; then
    wget --quiet --output-document="$temporary_script" "$UPGRADE_URL" || {
        echo "Could not download the community upgrade script." >&2
        exit 1
    }
else
    echo "Could not download the community upgrade script." >&2
    exit 1
fi

if ! head -n 1 "$temporary_script" | grep -q '^#!/bin/bash$' \
    || ! grep -q 'CYBERPANEL_COMMUNITY_MODE' "$temporary_script" \
    || ! grep -q 'cyberpanel-community-free' "$temporary_script"; then
    echo "The downloaded file did not pass the community-updater checks." >&2
    exit 1
fi

install -o root -g root -m 0700 "$temporary_script" "$installed_script"
export CYBERPANEL_COMMUNITY_MODE=1
export CYBERPANEL_COMMUNITY_BRANCH="$COMMUNITY_BRANCH"

"$installed_script"
