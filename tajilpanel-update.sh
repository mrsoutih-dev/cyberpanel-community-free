#!/usr/bin/env bash

# In-place updater for TajilPanel. It intentionally calls the compatible panel
# upgrade engine so service data and settings are preserved while pinning source
# downloads to the TajilPanel repository and maintained release branch.

set -euo pipefail

REPOSITORY="mrsoutih-dev/tajilpanel"
TAJILPANEL_BRANCH="community-free-addons"
UPGRADE_URL="https://raw.githubusercontent.com/${REPOSITORY}/${TAJILPANEL_BRANCH}/cyberpanel_upgrade.sh"

if [[ "$(id -u)" -ne 0 ]]; then
    echo "Run this update as root (use: sudo -i)." >&2
    exit 1
fi

if [[ ! -d /etc/cyberpanel || ! -f /usr/local/CyberCP/CyberCP/settings.py ]]; then
    echo "A compatible TajilPanel installation was not found. This updater only updates an existing installation." >&2
    exit 1
fi

UPDATE_COMMAND=/usr/local/bin/tajilpanel-update
LEGACY_UPDATE_COMMAND=/usr/local/bin/cyberpanel-community-update
if [[ "$(readlink -f "$0" 2>/dev/null || printf '%s' "$0")" != "$UPDATE_COMMAND" ]]; then
    # Only persist this script when it was invoked from a real copy of the
    # updater. If it was piped directly into bash, $0 would point to bash itself.
    if [[ -f "$0" ]] \
        && head -n 1 "$0" | grep -qx '#!/usr/bin/env bash' \
        && grep -q 'REPOSITORY="mrsoutih-dev/tajilpanel"' "$0"; then
        install -o root -g root -m 0700 "$0" "$UPDATE_COMMAND"
        ln -sfn "$UPDATE_COMMAND" "$LEGACY_UPDATE_COMMAND"
    fi
fi

temporary_script=$(mktemp /usr/local/tajilpanel-upgrade.XXXXXX)
installed_script=/usr/local/cyberpanel_community_upgrade.sh
cleanup() {
    rm -f "$temporary_script" "$installed_script"
}
trap cleanup EXIT

if command -v curl >/dev/null 2>&1; then
    curl --fail --location --silent --show-error --retry 3 \
        "$UPGRADE_URL" --output "$temporary_script" || {
        echo "Could not download the TajilPanel upgrade script." >&2
        exit 1
    }
elif command -v wget >/dev/null 2>&1; then
    wget --quiet --output-document="$temporary_script" "$UPGRADE_URL" || {
        echo "Could not download the TajilPanel upgrade script." >&2
        exit 1
    }
else
    echo "Could not download the TajilPanel upgrade script." >&2
    exit 1
fi

if ! head -n 1 "$temporary_script" | grep -q '^#!/bin/bash$' \
    || ! grep -q 'CYBERPANEL_COMMUNITY_MODE' "$temporary_script" \
    || ! grep -Fq 'Git_User="mrsoutih-dev"' "$temporary_script" \
    || ! grep -Fq 'Git_Clone_URL="https://github.com/${Git_User}/tajilpanel.git"' "$temporary_script"; then
    echo "The downloaded file did not pass the TajilPanel updater checks." >&2
    exit 1
fi

install -o root -g root -m 0700 "$temporary_script" "$installed_script"
export CYBERPANEL_COMMUNITY_MODE=1
export CYBERPANEL_COMMUNITY_BRANCH="$TAJILPANEL_BRANCH"

"$installed_script"
