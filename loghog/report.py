from datetime import timedelta
import logging
import re
from typing import Iterable, List

import dateutil.parser

TIMESTAMP_RE_TIME_ONLY = r"^(\d+:\d+:\d+)\s"
TIMESTAMP_RE_ISO = r"^(\d{4}-\d{2}-\d{2}[T ]\d{1,2}:\d{1,2}:\d{1,2}([.,]\d{1,9})?)"


class Record:
    duration = None  # type: float
    line = None  # type: str

    def __init__(self, duration: float, line: str) -> None:
        self.duration = duration
        self.line = line


def report(
    lines: Iterable[str], minseconds: float, timestamp_re: str, ooo_tolerance=0.0
) -> str:
    lasttime = None
    lastline = None
    mindelta = timedelta(seconds=minseconds)
    logging.debug("loghog report")
    logging.debug("mindelta: %s", mindelta)
    logging.debug("timestamp_re: %s", timestamp_re)
    iso_mode = timestamp_re == "iso" or timestamp_re == TIMESTAMP_RE_ISO
    if timestamp_re == "iso":
        timestamp_re = TIMESTAMP_RE_ISO
    timestamp_pattern = re.compile(timestamp_re)
    reportlines = []  # type: List[Record]
    for line in lines:
        match = timestamp_pattern.search(line)
        if match:
            timestamp_str = match.group(1)
            try:
                if iso_mode:
                    # We use the isoparse() method because it is an order of
                    # magnitude faster than the generic parse() method.
                    # Just need to know if we are dealing with ISO 8601 date
                    # formats.
                    thistime = dateutil.parser.isoparse(timestamp_str)
                else:
                    thistime = dateutil.parser.parse(timestamp_str)
                logging.debug("this time: %s", thistime)
                if lasttime is None:
                    lasttime = thistime
                    lastline = line
                else:
                    if thistime < lasttime:
                        delta_s = (lasttime - thistime).total_seconds()
                        if delta_s > ooo_tolerance:
                            logging.warning(
                                "out of order delta %.3f times %s < %s",
                                delta_s,
                                thistime,
                                lasttime,
                            )
                        else:
                            logging.debug(
                                "ignoring minor out of order delta %.3f times %s < %s",
                                delta_s,
                                thistime,
                                lasttime,
                            )
                    duration = thistime - lasttime
                    logging.debug("  duration: %s", duration)
                    if duration >= mindelta:
                        logging.debug("  satisfies min delta")
                        reportlines.append(
                            Record(duration=duration.total_seconds(), line=lastline)
                        )
                    lasttime = thistime
                    lastline = line
            except ValueError:
                pass

    reportlines.sort(key=lambda x: x.duration, reverse=True)
    return (
        "\n".join(["{:>9.3f} {}".format(x.duration, x.line) for x in reportlines])
        + "\n"
    )
