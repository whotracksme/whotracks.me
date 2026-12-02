#!/bin/bash
#
# Downloads the latest trackerdb release (from https://github.com/ghostery/trackerdb),
# and updates "whotracksme/data/assets/trackerdb.sql".

# make sure we are in the directory which contains the script
cd "${BASH_SOURCE%/*}"

latest_release=$(curl -s -I https://github.com/ghostery/trackerdb/releases/latest | awk '/^location/ { print $2 }' | tr -d '\r')
if [[ $latest_release =~ ^https:\/\/github\.com\/ghostery\/trackerdb\/releases\/tag\/[0-9]+$ ]]; then
    echo "Latest release found: $latest_release"
else
    echo "ERROR: Failed to find the latest release."
    exit 1
fi

version="${latest_release##*/}"
trackerdb_link="https://github.com/ghostery/trackerdb/releases/download/${version}/trackerdb.db"

tmp=$(mktemp)
tmp2=$(mktemp)
cleanup() {
    rm -f "$tmp"
    rm -f "$tmp2"
}
trap cleanup EXIT

echo "Downloading file from: ${trackerdb_link}"
curl -s -L -o "$tmp" "$trackerdb_link"

target=whotracksme/data/assets/trackerdb.sql
license_file="$target.license"
if ! grep -q '^SPDX-' "$license_file"; then
    echo "ERROR: $license_file is missing or has no SPDX tags."
    exit 1
fi
sqlite3 "$tmp" .dump > "$tmp2"
{
    # NOTE: the "-- Generated from" line must stay the first line of the file
    # (whotracksme/website/api/meta.py parses it).
    #
    # The lines after it carry the notices of the TrackerDB LICENSE file
    # (https://github.com/ghostery/trackerdb/blob/main/LICENSE): the snapshot
    # stays under the license of TrackerDB. Keep them in sync with
    # "whotracksme/data/assets/trackerdb.sql.license"; their presence is
    # checked by tests/test_trackerdb_license.py.
    echo "-- Generated from $trackerdb_link"
    echo "--"
    # The SPDX tags are copied from the license file instead of being spelled
    # out here: license scanners would read a tag in this script as the license
    # of the script itself.
    grep '^SPDX-' "$license_file" | sed 's/^/-- /'
    echo "--"
    echo "-- Snapshot of the Ghostery Tracker Database (https://github.com/ghostery/trackerdb)."
    echo "-- The content is unmodified: the SQLite database of the release named above"
    echo "-- was only converted to SQL text (\"sqlite3 .dump\")."
    echo "--"
    echo "-- Copyright 2017 Ghostery GmbH."
    echo "-- Licensed under the CC-BY-NC-SA-4.0 license: https://creativecommons.org/licenses/by-nc-sa/4.0/"
    echo "-- Distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND."
    echo "-- The full notice is in \"trackerdb.sql.license\" (next to this file) and in"
    echo "-- https://github.com/ghostery/trackerdb/blob/main/LICENSE"
    echo "--"
    echo "-- The MIT and CC BY 4.0 licenses of the whotracks.me repository do not apply to this file."
    echo "-- For commercial use, contact support@ghostery.com."
    cat "$tmp2"
} > "$target"
echo "trackerdb.sql was successfully generated: $target"
