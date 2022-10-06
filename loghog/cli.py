#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import fileinput
import logging
import sys

from . import report


def standalone_main() -> None:
    try:
        main(sys.argv[1:])
    except KeyboardInterrupt:
        raise SystemExit(130)  # Linux Ctrl+c exit code


def main(args) -> None:
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s"
    )

    parser = argparse.ArgumentParser(
        description="Log file long-duration event scanner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument("--quiet", "-q", action="store_true", help="quiet output")
    parser.add_argument("--verbose", "-v", action="store_true", help="verbose output")
    parser.add_argument(
        "--ooo-tolerance", type=float, help="out of order timestamp tolerance (s)"
    )
    parser.add_argument(
        "--min-seconds",
        type=float,
        required=True,
        help="minimum duration to consider (s)",
    )
    parser.add_argument(
        "--timestamp-re",
        type=str,
        default="iso",
        help="timestamp regular expression, parseable time should be "
        'in first capture group, or the special value "iso"',
    )
    parser.add_argument("files", nargs="*", help="files to read instead of stdin")

    args = parser.parse_args(args)

    if args.quiet:
        logging.getLogger().setLevel(logging.WARNING)

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    ooo_tolerance = args.ooo_tolerance
    if ooo_tolerance is None:
        ooo_tolerance = args.min_seconds / 100

    sys.stdout.write(
        report.report(
            lines=fileinput.input(files=args.files),
            minseconds=args.min_seconds,
            ooo_tolerance=ooo_tolerance,
            timestamp_re=args.timestamp_re,
        )
    )


if __name__ == "__main__":
    standalone_main()
