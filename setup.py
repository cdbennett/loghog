#!/usr/bin/env python3

from setuptools import setup

setup(
    name='loghog',
    version='0.1',
    description='Log file analysis tool finding long events',
    author='Colin Bennett',
    author_email='colin.bennett@enel.com',
    license='MIT',
    packages=['loghog'],
    entry_points = {
        'console_scripts': ['loghog=loghog.cli:main'],
    },
    setup_requires=[
        'pytest-runner'
    ],
    tests_require=[
        'pytest'
    ],
    install_requires=[
        'python-dateutil',
    ],
    zip_safe=True)
