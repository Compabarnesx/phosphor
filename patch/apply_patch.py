#!/usr/bin/env python3
"""Phosphor patcher: turns FiiO's stock Echo Nano 3.0.0 NANOV300.IMG into the Phosphor build.

Usage: python apply_patch.py <stock NANOV300.IMG> <phosphor-3.0.0-afterimage.patch> [output path]
"""
import gzip, hashlib, sys
from pathlib import Path

STOCK_SHA = "5970e2653fc098c6e85601f1a5701140fe9c23c2e58a2d022af749c86e342780"
OUT_SHA = "87dcce2954b8ebc9d04115e092c031b1f3ddcc814c92ace0082ea4e1ce6fcc1e"

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    stock = open(sys.argv[1], "rb").read()
    if hashlib.sha256(stock).hexdigest() != STOCK_SHA:
        sys.exit("That file is not the stock Echo Nano 3.0.0 image. Nothing was written.")
    x = gzip.decompress(open(sys.argv[2], "rb").read())
    if len(x) != len(stock):
        sys.exit("The patch does not match this image. Nothing was written.")
    out = bytes(a ^ b for a, b in zip(stock, x))
    if hashlib.sha256(out).hexdigest() != OUT_SHA:
        sys.exit("The patched result failed its checksum. Nothing was written.")
    path = Path(sys.argv[3]) if len(sys.argv) > 3 else Path("Custom/NANOV300.IMG")
    if path.exists():
        sys.exit("The destination already exists. Choose an unused output path.")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as dest:
        dest.write(out)
    print("Done. Wrote", path, "- copy it to the top level of the Nano's internal storage.")

if __name__ == "__main__":
    main()
