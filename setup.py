#!/usr/bin/env python3

from setuptools import setup


def read_requirements(filename):
    with open(filename) as f:
        return f.read().splitlines()


setup(
    name="loghog",
    version="1.2.0",
    description="Log file analysis tool finding long events",
    author="Colin Bennett",
    author_email="colin@gibibit.com",
    license="MIT",
    packages=["loghog"],
    # packages=find_packages("."),
    entry_points={
        "console_scripts": ["loghog=loghog.cli:standalone_main"],
    },
    setup_requires=["pytest-runner"],
    tests_require=["pytest"],
    install_requires=read_requirements("requirements.txt"),
    extras_require={
        # Used when you run pip install -e ".[dev]".
        "dev": read_requirements("requirements-dev.txt")
    },
    zip_safe=True,
)
