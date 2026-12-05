"""Entrypoint for the 6 December 2026 news front page.

The page itself is painted by render_frontpage.py and kept as
``entry.png`` next to this file. This script only checks that image
and hands an exact copy of its bytes to the output folder::

    $MAKEFUN_OUTPUT_DIR/entry.png   (or /output/entry.png by default)

Standard library only. Nothing here touches the network, rolls dice,
or stamps a time into anything: the file that comes out is byte for
byte the file that went in, so repeated runs always agree.
"""

import hashlib
import os
import struct
import sys
import zlib

MAGIC = b"\x89PNG\r\n\x1a\n"
SIZE_LIMIT = 1_048_576
SIDE_LIMIT = 1024


class PngProblem(Exception):
    """Raised when entry.png fails any structural check."""


def _next_chunk(data, pos):
    """Read the chunk starting at pos; return (kind, body, next_pos).

    Also verifies the chunk does not run past the end of the file and
    that its stored CRC matches the bytes it covers.
    """
    if pos + 8 > len(data):
        raise PngProblem("chunk header cut off at offset %d" % pos)
    length = struct.unpack(">I", data[pos:pos + 4])[0]
    kind = data[pos + 4:pos + 8]
    start = pos + 8
    end = start + length
    if end + 4 > len(data):
        raise PngProblem("chunk %r runs past the end of the file" % kind)
    body = data[start:end]
    stored = struct.unpack(">I", data[end:end + 4])[0]
    if stored != zlib.crc32(kind + body) & 0xFFFFFFFF:
        raise PngProblem("bad CRC in chunk %r" % kind)
    return kind, body, end + 4


def check_png(data):
    """Walk a PNG's chunks and return its (width, height).

    Rejects files over the size cap, bad signatures, truncated or
    overrunning chunks, bad CRCs, tIME chunks (a timestamp would break
    determinism), a first chunk that is not IHDR, dimensions over
    1024, a missing IEND, and trailing bytes after IEND.
    """
    if len(data) > SIZE_LIMIT:
        raise PngProblem("PNG is %d bytes, over the 1 MiB cap"
                         % len(data))
    if data[:8] != MAGIC:
        raise PngProblem("not a PNG: wrong signature")
    pos = 8
    width = height = None
    first_chunk = True
    closed = False
    while pos < len(data):
        kind, body, pos = _next_chunk(data, pos)
        if kind == b"tIME":
            raise PngProblem("tIME chunk found: timestamps break "
                             "determinism")
        if first_chunk and kind != b"IHDR":
            raise PngProblem("first chunk is %r, not IHDR" % kind)
        first_chunk = False
        if kind == b"IHDR":
            width, height = struct.unpack(">II", body[:8])
            if width > SIDE_LIMIT or height > SIDE_LIMIT:
                raise PngProblem("image is %dx%d, over the 1024 cap"
                                 % (width, height))
        if kind == b"IEND":
            closed = True
            break
    if not closed:
        raise PngProblem("no IEND chunk")
    if pos != len(data):
        raise PngProblem("trailing bytes after IEND")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    width, height = check_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as fh:
        fh.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print("entry.png: %dx%d, %d bytes, sha256 %s"
          % (width, height, len(data), digest))
    print("wrote %s" % dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
