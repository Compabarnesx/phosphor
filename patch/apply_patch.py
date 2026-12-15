#!/usr/bin/env python3
"""Phosphor patcher: turns FiiO's stock Echo Nano 3.0.0 NANOV300.IMG into the Phosphor build.

Usage: python apply_patch.py <stock NANOV300.IMG> <phosphor-3.0.0-nine.patch> [output path]
"""
import gzip, hashlib, sys

STOCK_SHA = "5970e2653fc098c6e85601f1a5701140fe9c23c2e58a2d022af749c86e342780"
OUT_SHA = "9ad039f80cf82bd0b1cc0b10dce51323c775e0e8c8e79f616ba3c7dba88b192e"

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
    path = sys.argv[3] if len(sys.argv) > 3 else "NANOV300.IMG"
    open(path, "wb").write(out)
    print("Done. Wrote", path, "- copy it to the top level of the Nano's internal storage.")

if __name__ == "__main__":
    main()
