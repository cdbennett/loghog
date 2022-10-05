from datetime import timedelta
import dateutil.parser
import logging
import re

TIMESTAMP_RE_TIME_ONLY=r'^(\d+:\d+:\d+)\s'
TIMESTAMP_RE_ISO=r'^(\d{4}-\d{2}-\d{2}[T ]\d{1,2}:\d{1,2}:\d{1,2}([.,]\d{1,9})?)'

def report(lines, minseconds, timestamp_re):
    lasttime = None
    lastline = None
    mindelta = timedelta(seconds=minseconds)
    logging.debug("loghog report")
    logging.debug("mindelta: %s", mindelta)
    logging.debug("timestamp_re: %s", timestamp_re)
    timestamp_pattern = re.compile(timestamp_re)
    reportlines = []
    for line in lines:
        match = timestamp_pattern.search(line)
        if match:
            timestamp_str = match.group(1)
            try:
                thistime = dateutil.parser.parse(timestamp_str)
                logging.debug("this time: %s", thistime)
                if lasttime is None:
                    lasttime = thistime
                    lastline = line
                else:
                    if thistime < lasttime:
                        logging.warning("out of order times %s < %s", thistime, lasttime)
                    duration = thistime - lasttime
                    logging.debug("  duration: %s", duration)
                    if duration >= mindelta:
                        logging.debug("  satisfies min delta")
                        reportlines.append({ 'duration': duration, 'line': lastline })
                    lasttime = thistime
                    lastline = line
            except ValueError:
                pass

    reportlines.sort(key=lambda x: x['duration'], reverse=True)
    return '\n'.join(
        ['{:>9.3f} {}'.format(x['duration'].total_seconds(), x['line']) for x in reportlines]
        ) + '\n'
