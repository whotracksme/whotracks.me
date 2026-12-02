import unittest

# The trackerdb.sql snapshot is a copy of the Ghostery Tracker Database
# (https://github.com/ghostery/trackerdb) and stays under its license
# (CC BY-NC-SA 4.0), not under the MIT / CC BY 4.0 licenses of this repository.
# The file is regenerated every month (see update_trackerdb.sh); these tests
# make sure that the license notice is not lost on the way.

TRACKERDB_SQL = './whotracksme/data/assets/trackerdb.sql'
TRACKERDB_SQL_LICENSE = './whotracksme/data/assets/trackerdb.sql.license'

LICENSE_ID = 'CC-BY-NC-SA-4.0'
COPYRIGHT = 'Copyright 2017 Ghostery GmbH.'
LICENSE_URL = 'https://creativecommons.org/licenses/by-nc-sa/4.0/'


def read_snapshot_header():
    """Returns the SQL comment lines at the top of the snapshot."""
    header = []
    with open(TRACKERDB_SQL, 'r', encoding='utf-8') as fp:
        for line in fp:
            if not line.startswith('--'):
                break
            header.append(line.rstrip('\n'))
    return header


def read_license_file():
    with open(TRACKERDB_SQL_LICENSE, 'r', encoding='utf-8') as fp:
        return fp.read()


def spdx_tags(notice):
    """Returns the SPDX tag lines of the license file (copyright and license).

    The tags are read from the license file and not repeated here: license
    scanners would read a tag in this file as the license of the test itself.
    """
    return [line for line in notice.splitlines() if line.startswith('SPDX-')]


class TestTrackerDbLicense(unittest.TestCase):

    def test_first_line_names_the_trackerdb_release(self):
        header = read_snapshot_header()
        self.assertTrue(header, 'the snapshot must start with a comment header')
        self.assertRegex(
            header[0],
            r'^-- Generated from https://github\.com/ghostery/trackerdb/releases/download/\d+/trackerdb\.db$')

    def test_snapshot_carries_the_trackerdb_license_notice(self):
        header_lines = read_snapshot_header()
        header = '\n'.join(header_lines)
        for tag in spdx_tags(read_license_file()):
            self.assertIn(f'-- {tag}', header_lines)
        self.assertIn(COPYRIGHT, header)
        self.assertIn(LICENSE_URL, header)
        self.assertIn('WITHOUT WARRANTIES', header)

    def test_license_file_is_shipped_next_to_the_snapshot(self):
        notice = read_license_file()
        tags = spdx_tags(notice)
        self.assertEqual(len(tags), 2, 'expected one copyright tag and one license tag')
        self.assertIn(LICENSE_ID, [tag.split(': ', 1)[1] for tag in tags])
        self.assertIn(COPYRIGHT, notice)
        self.assertIn(LICENSE_URL, notice)
        self.assertIn('WITHOUT WARRANTIES', notice)


if __name__ == '__main__':
    unittest.main()
