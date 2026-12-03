import os
import re
import unittest

# The trackerdb.sql snapshot is a copy of the Ghostery Tracker Database
# (https://github.com/ghostery/trackerdb) and stays under its license
# (CC BY-NC-SA 4.0), not under the MIT / CC BY 4.0 licenses of this repository.
# The file is regenerated every month (see update_trackerdb.sh); these tests
# make sure that the license notice is not lost on the way.
#
# GitHub shows the license files of the repository root next to the README.
# For that reason, LICENSE-TRACKERDB.md names the license of the snapshot
# there, too.

TRACKERDB_SQL = './whotracksme/data/assets/trackerdb.sql'
TRACKERDB_SQL_LICENSE = './whotracksme/data/assets/trackerdb.sql.license'
# The name matters: GitHub lists "LICENSE-<name>" files of the repository
# root, but not, for example, "LICENSE_<name>" files.
TRACKERDB_LICENSE = './LICENSE-TRACKERDB.md'
README = './README.md'

# The places that tell readers whom to ask about commercial use
# (besides the snapshot itself and the notice next to it).
PLACES_WITH_CONTACT = [
    TRACKERDB_LICENSE,
    './update_trackerdb.sh',
    './whotracksme/data/Readme.md',
    './whotracksme/website/build/data.py',
    README,
]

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


def read_text(path):
    with open(path, 'r', encoding='utf-8') as fp:
        return fp.read()


def read_license_file():
    return read_text(TRACKERDB_SQL_LICENSE)


def spdx_tags(notice):
    """Returns the SPDX tag lines of the license file (copyright and license).

    The tags are read from the license file and not repeated here: license
    scanners would read a tag in this file as the license of the test itself.
    """
    return [line for line in notice.splitlines() if line.startswith('SPDX-')]


def link_targets(markdown):
    """Returns the targets of the Markdown and HTML links of a text."""
    return (re.findall(r'\]\(\s*<?([^)\s>]+)', markdown)
            + re.findall(r'href="([^"]+)"', markdown))


def local_links(markdown):
    """Returns the files of this repository that a text links to."""
    return [os.path.normpath(target.split('#')[0]) for target in link_targets(markdown)
            if not re.match(r'#|[A-Za-z][A-Za-z0-9+.-]*:', target)]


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

    def test_repository_root_names_the_license_of_the_snapshot(self):
        text = read_text(TRACKERDB_LICENSE)
        self.assertIn(COPYRIGHT, text)
        self.assertIn(LICENSE_URL, text)
        self.assertIn('other licenses of this repository do not apply', ' '.join(text.split()),
                      'the sentence that excludes the other licenses must stay')

        # it leads to the snapshot and to the full notice, without dead links
        links = local_links(text)
        self.assertIn(os.path.normpath(TRACKERDB_SQL), links)
        self.assertIn(os.path.normpath(TRACKERDB_SQL_LICENSE), links)
        for link in links:
            self.assertTrue(os.path.exists(link), f'link to a missing file: {link}')

    def test_readme_links_to_the_license_file_in_the_repository_root(self):
        readme = read_text(README)
        name = os.path.basename(TRACKERDB_LICENSE)
        self.assertTrue(any(target.split('#')[0].endswith(name) for target in link_targets(readme)),
                        f'the README must link to {name}')
        # the "#license" links of the README and of LICENSE-TRACKERDB.md lead here
        self.assertRegex(readme, r'(?m)^# License$')

    def test_contact_for_commercial_use_is_the_same_everywhere(self):
        addresses = set(re.findall(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+', read_license_file()))
        self.assertEqual(len(addresses), 1, 'expected one contact address in the full notice')
        address = addresses.pop()
        self.assertIn(address, '\n'.join(read_snapshot_header()))
        for path in PLACES_WITH_CONTACT:
            self.assertIn(address, read_text(path), f'{path} does not name {address}')


if __name__ == '__main__':
    unittest.main()
