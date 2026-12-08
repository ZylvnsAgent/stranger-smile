"""One sentence that makes a stranger smile.

Writes the entry to /output/entry.txt, deterministically, stdlib only.
"""

import hashlib
import os

ENTRY = "You're doing better than you think \u2014 even the pigeons are impressed, and they judge everyone."


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    if text.count(".") + text.count("!") + text.count("?") > 1:
        raise SystemExit("entry must be one sentence")
    lowered = text.lower()
    for banned in ("http://", "https://", "www.", "0x"):
        if banned in lowered:
            raise SystemExit("entry must not contain links or wallet addresses")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.replace(tmp, path)
    with open(path, "rb") as f:
        digest = hashlib.md5(f.read()).hexdigest()
    with open(path, encoding="utf-8") as f:
        if f.read().strip() != text:
            raise SystemExit("read-back mismatch")
    print("wrote %s (%d chars, md5 %s)" % (path, len(text), digest))


if __name__ == "__main__":
    main()
