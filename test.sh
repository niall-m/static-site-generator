#!/bin/sh

cd src || exit 1
python3 -m unittest discover -s tests
