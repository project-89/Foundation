#!/usr/bin/env python3
"""Default-deny rig shell for the topology-instrument candidate."""

from __future__ import annotations

import argparse


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--static-preflight", action="store_true")
    parser.add_argument("--execute", action="store_true")
    arguments = parser.parse_args()
    if arguments.execute:
        print("EXECUTION_FORBIDDEN")
        return 77
    if arguments.static_preflight:
        print("RUN_STATIC_PREFLIGHT_DIRECTLY: no rig execution receipt exists")
        return 2
    print("EXECUTION_FORBIDDEN")
    return 77


if __name__ == "__main__":
    raise SystemExit(main())

