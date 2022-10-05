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
        '--min-seconds', type=float, required=True,
        help='minimum duration to consider in seconds')
    parser.add_argument(
        '--timestamp-re', type=str, default="iso",
        help='timestamp regular expression, parseable time should be in first capture group, or the special value "iso"')
    parser.add_argument(
        'files', nargs='*',
        help='files to read instead of stdin')

    args = parser.parse_args()

    if args.quiet:
        logging.getLogger().setLevel(logging.WARNING)

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    timestamp_re = args.timestamp_re
    if timestamp_re == "iso":
        timestamp_re = report.TIMESTAMP_RE_ISO

    sys.stdout.write(report.report(
        lines=fileinput.input(files=args.files),
        minseconds=args.min_seconds,
        timestamp_re=args.timestamp_re))


if __name__ == '__main__':
    main()
