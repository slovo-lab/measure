"""Download the NIST StRD data files used by Measure and check their SHA-256.

The files are not kept in this repository: NIST Standard Reference Data is
copyrighted by the U.S. Secretary of Commerce (15 U.S.C. 290e), and the NIST
licence page gives no redistribution grant for SRD. Each user downloads them
from NIST. `sources.json` lists every URL with the SHA-256 of the file as it
was downloaded on 3 December 2026; a file that has changed since is reported.

Run: python3 sweeps/strd/fetch.py        (writes sweeps/strd/data/, git-ignored)
Written by Claude (AI).
"""
import hashlib
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
# NIST answers 403 to Python's default user agent; say who is asking.
AGENT = "slovo-lab-measure/0.2 (+https://github.com/slovo-lab/measure)"


def load_sources():
    with open(os.path.join(HERE, "sources.json"), encoding="utf-8") as handle:
        return json.load(handle)


def sha256(path):
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def main():
    os.makedirs(DATA, exist_ok=True)
    changed = 0
    for entry in load_sources()["files"]:
        path = os.path.join(DATA, entry["name"] + ".dat")
        if not os.path.exists(path):
            request = urllib.request.Request(entry["url"], headers={"User-Agent": AGENT})
            with urllib.request.urlopen(request, timeout=60) as response:
                body = response.read()
            with open(path, "wb") as handle:
                handle.write(body)
            time.sleep(1)
        digest = sha256(path)
        ok = digest == entry["sha256"]
        changed += not ok
        print(f"{entry['name']:10} {'ok' if ok else 'CHANGED ' + digest}")
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main())
