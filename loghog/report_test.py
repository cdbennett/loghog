from datetime import timedelta

from .report import report, TIMESTAMP_RE_TIME_ONLY


def test_1():
    # zero-time lines should be dropped
    # final line should be dropped
    assert report('''\
15:55:17  > git --version # timeout=10
15:55:17  > git fetch --tags
15:55:46  > build
15:56:58  > archive
15:57:00  > Finished: SUCCESS
'''.splitlines(), minseconds=1, timestamp_re=TIMESTAMP_RE_TIME_ONLY) == '''\
   72 15:55:46  > build
   29 15:55:17  > git fetch --tags
    2 15:56:58  > archive
'''

def test_2():
    # less than 3 seconds lines should be dropped
    # final line should be dropped
    assert report('''\
15:55:17  > git --version # timeout=10
15:55:17  > git fetch --tags
15:55:46  > build
not a log event: no timestamp here
12/23 KB downloaded, not a log event
15:56:58  > archive
15:57:00  > Finished: SUCCESS
'''.splitlines(), minseconds=3, timestamp_re=TIMESTAMP_RE_TIME_ONLY) == '''\
   72 15:55:46  > build
   29 15:55:17  > git fetch --tags
'''
