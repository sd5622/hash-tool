#!/usr/bin/env python3
"""hash-tool — hash strings or files with md5/sha1/sha256/sha512."""
from __future__ import annotations

import argparse
import hashlib
import sys

ALGOS = ["md5", "sha1", "sha256", "sha512"]


def hash_stream(stream, algo: str) -> str:
    digest = hashlib.new(algo)
    while chunk := stream.read(1024 * 1024):
        digest.update(chunk)
    return digest.hexdigest()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="hash-tool")
    parser.add_argument("algo", choices=ALGOS)
    parser.add_argument("target", help="file path, or '-' for stdin")
    args = parser.parse_args(argv)
    if args.target == "-":
        print(hash_stream(sys.stdin, args.algo))
    else:
        try:
            with open(args.target, "rb") as handle:
                print(hash_stream(handle, args.algo))
        except OSError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
