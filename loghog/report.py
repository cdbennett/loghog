from datetime import timedelta
import dateutil.parser
import re

TIMESTAMP_RE_TIME_ONLY=r'^(\d+:\d+:\d+)\s'

def report(lines, minseconds, timestamp_re):
    lasttime = None
    lastline = None
    mindelta = timedelta(seconds=minseconds)
    timestamp_pattern = re.compile(timestamp_re)
    reportlines = []
    for line in lines:
        match = timestamp_pattern.search(line)
        if match:
            timestamp_str = match.group(1)
            try:
                thistime = dateutil.parser.parse(timestamp_str)
                if lasttime is None:
                    lasttime = thistime
                    lastline = line
                else:
                    duration = thistime - lasttime
                    if duration > mindelta:
                        reportlines.append({ 'duration': duration, 'line': lastline })
                    lasttime = thistime
                    lastline = line
            except ValueError:
                pass

    reportlines.sort(key=lambda x: x['duration'], reverse=True)
    return '\n'.join(
        ['{:>5.0f} {}'.format(x['duration'].total_seconds(), x['line']) for x in reportlines]
        ) + '\n'
