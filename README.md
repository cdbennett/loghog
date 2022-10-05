# loghog - scan a log file for events taking a long time

## Development

### Preparation

Set up a Python venv virtual environment:

    python3 -m venv build/env

Prepare for development:

    build/env/bin/python setup.py develop

### Running unit tests

    build/env/bin/python setup.py test

### Executing the program

    $ loghog --min-seconds 1.5 --timestamp-re '^(\d{4}-\d{2}-\d{2} \d*:\d*:\d*\.\d+)' filename.log
