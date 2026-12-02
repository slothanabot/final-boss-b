#!/usr/bin/env python3
# make.fun entry: Name the Final Boss (u-shino-name-the-final-boss-bba81f6d)
# Writes one original final-boss name to /output/entry.txt.
import os

NAME = "The Hollow Requiem"
TARGET = "/output/entry.txt"

os.makedirs(os.path.dirname(TARGET), exist_ok=True)

with open(TARGET, "w", encoding="utf-8") as fh:
    fh.write(NAME)

print("entry written:", NAME)
