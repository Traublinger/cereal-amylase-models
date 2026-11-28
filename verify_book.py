"""Verify the corrected German book files and the public correction supplement."""
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent

def main():
    if not __debug__:
        raise SystemExit('Run Python without -O or -OO; verification uses assertions.')
    checker=ROOT/'corrections/2026-11-28/programme/verify_zenodo.py'
    books=ROOT/'book/de/1.1-r20261128'
    return subprocess.call([sys.executable,str(checker),'--book-dir',str(books)])

if __name__=='__main__':
    raise SystemExit(main())
