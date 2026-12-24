#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 profiles.py
python3 verify.py
