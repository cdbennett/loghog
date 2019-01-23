#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import fileinput
import logging
import sys

from . import report


def main():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s %(levelname)s %(message)s')

    parser = argparse.ArgumentParser(
        description='Log file long-duration event scanner',
        formatter_class=argparse.RawDescriptionHelpFormatter)

    parser.add_argument(
        '--quiet', '-q', action='store_true',
        help='quiet output')
    parser.add_argument(
        '--verbose', '-v', action='store_true',
        help='verbose output')
    parser.add_argument(
        'files', nargs='*',
        help='files to read instead of stdin')

    args = parser.parse_args()

    if args.quiet:
        logging.getLogger().setLevel(logging.WARNING)

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    sys.stdout.write(report.report(fileinput.input(files=args.files)))


if __name__ == '__main__':
    main()
