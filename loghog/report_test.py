from .report import report, TIMESTAMP_RE_ISO, TIMESTAMP_RE_TIME_ONLY


def test_1():
    # zero-time lines should be dropped
    # final line should be dropped
    assert (
        report(
            """\
15:55:17  > git --version # timeout=10
15:55:17  > git fetch --tags
15:55:46  > build
15:56:58  > archive
15:57:00  > Finished: SUCCESS
""".splitlines(),
            minseconds=1,
            timestamp_re=TIMESTAMP_RE_TIME_ONLY,
        )
        == """\
   72.000 15:55:46  > build
   29.000 15:55:17  > git fetch --tags
    2.000 15:56:58  > archive
"""
    )


def test_2():
    # less than 3 seconds lines should be dropped
    # final line should be dropped
    assert (
        report(
            """\
15:55:17  > git --version # timeout=10
15:55:17  > git fetch --tags
15:55:46  > build
not a log event: no timestamp here
12/23 KB downloaded, not a log event
15:56:58  > archive
15:57:00  > Finished: SUCCESS
""".splitlines(),
            minseconds=3,
            timestamp_re=TIMESTAMP_RE_TIME_ONLY,
        )
        == """\
   72.000 15:55:46  > build
   29.000 15:55:17  > git fetch --tags
"""
    )


def test_3_milliseconds():
    # This timestamp format has the date and milliseconds.
    assert (
        report(
            """\
2022-10-05 10:11:12.007 Something takes no time
2022-10-05 10:11:12.007 Another takes 10 ms time
2022-10-05 10:11:12.017 Here we take 1 ms
2022-10-05 10:11:12.018 Takes 100 ms
2022-10-05 10:11:12.118 Takes 999 ms
2022-10-05 10:11:13.117 Takes 1.0 s
2022-10-05 10:11:14.117 Takes 1.001 s
2022-10-05 10:11:15.118 Takes 0.200 s
2022-10-05 10:11:15.318 Takes 0.300 s
2022-10-05 10:11:15.618 Takes 0.300 s
2022-10-05 10:11:15.918 Takes 0.082 s
2022-10-05 10:11:16.000 Takes 0.500 s
2022-10-05 10:11:16.500 Takes 0.499 s
2022-10-05 10:11:16.999 Takes 2.0 s
2022-10-05 10:11:18.999 Takes 100 ms
2022-10-05 10:11:19.099 Done
""".splitlines(),
            minseconds=0.5,
            timestamp_re=TIMESTAMP_RE_ISO,
        )
        == """\
    2.000 2022-10-05 10:11:16.999 Takes 2.0 s
    1.001 2022-10-05 10:11:14.117 Takes 1.001 s
    1.000 2022-10-05 10:11:13.117 Takes 1.0 s
    0.999 2022-10-05 10:11:12.118 Takes 999 ms
    0.500 2022-10-05 10:11:16.000 Takes 0.500 s
"""
    )
