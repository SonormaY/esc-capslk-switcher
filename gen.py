#!/usr/bin/env python3
versions = [
    "26.3",
]
import os

for v in versions:
    print("==========================================")
    print(v)
    print("==========================================")
    os.system(f"./gradlew buildFor_{v.replace('.', '_')}")
