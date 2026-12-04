#!/usr/bin/env bash

# Compatibility entry point for servers and installation notes that still use
# the former bootstrap filename. New instructions use tajilpanel-update.sh.
set -euo pipefail

REPOSITORY="mrsoutih-dev/tajilpanel"
TAJILPANEL_BRANCH="community-free-addons"
UPDATER_URL="https://raw.githubusercontent.com/${REPOSITORY}/${TAJILPANEL_BRANCH}/tajilpanel-update.sh"
temporary_script=$(mktemp /tmp/tajilpanel-update.XXXXXX)
trap 'rm -f "$temporary_script"' EXIT

if command -v curl >/dev/null 2>&1; then
    curl --fail --location --silent --show-error --retry 3 \
        "$UPDATER_URL" --output "$temporary_script"
elif command -v wget >/dev/null 2>&1; then
    wget --quiet --output-document="$temporary_script" "$UPDATER_URL"
else
    echo "Install curl or wget, then run the TajilPanel updater again." >&2
    exit 1
fi

if ! head -n 1 "$temporary_script" | grep -q '^#!/usr/bin/env bash$' \
    || ! grep -q 'REPOSITORY="mrsoutih-dev/tajilpanel"' "$temporary_script"; then
    echo "The downloaded file did not pass the TajilPanel updater checks." >&2
    exit 1
fi

if bash "$temporary_script" "$@"; then
    exit 0
else
    status=$?
    exit "$status"
fi
