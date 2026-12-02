#! /usr/bin/env python
# -*- coding: utf-8 -*-


"""
Whotracks.me website development tool.

Usage:
    whotracksme website [serve]
    whotracksme db (create|check_urls|json)
    whotracksme -h | --help

Options:
    serve           Watch for changes and reload.
    -h, --help      Show help message.
"""


from pathlib import Path
import json

import docopt

from whotracksme.website.builder import Builder
from whotracksme.website.serve import serve
from whotracksme.data.db import load_tracker_db, create_tracker_map
from whotracksme.qa.todo import upgrade_to_https, create_task_files


class objectview:
    """Allows to access keys of a dictionary as attributes.

    Example:
        >>> view = objectview({ 'foo': True, 'bar': False })
        >>> view.foo
        True
        >>> view.bar
        False
    """
    def __init__(self, d):
        self.__dict__ = d


def website(args):
    builder = Builder()
    builder.build()

    if args.serve:
        serve(builder)


def main():
    args = objectview(docopt.docopt(__doc__))
    if args.website:
        website(args)
    elif args.db:
        if args.create:
            load_tracker_db(loc='tracker.db')
        elif args.check_urls:
            needqa = Path('needqa')
            if not needqa.exists():
                needqa.mkdir()
            https_upgrade = upgrade_to_https(tracker_db='tracker.db')
            create_task_files(needqa_folder=needqa, **https_upgrade)
        elif args.json:
            db_map = create_tracker_map(load_tracker_db(), with_iab_vendors=True)
            print(json.dumps(db_map, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
