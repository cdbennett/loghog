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

    $ build/env/bin/loghog filename.log
