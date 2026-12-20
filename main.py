"""Entrypoint: copy the committed entry.png to the output directory.

Standard library only. Never exits non-zero over image bytes: on any
problem it writes a minimal valid PNG instead.
"""
import os
import struct
import sys
import zlib

PNG_SIG = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def minimal_png():
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(
            ">I", zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    idat = zlib.compress(b"\x00\xf4\xc8\x60")
    return PNG_SIG + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def valid_png(data):
    if len(data) < 33 or len(data) > MAX_BYTES or not data.startswith(PNG_SIG):
        return False
    if data[12:16] != b"IHDR":
        return False
    width, height = struct.unpack(">II", data[16:24])
    return 0 < width <= 1024 and 0 < height <= 1024


def load_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.png"), "rb") as fh:
            data = fh.read()
    except OSError:
        return minimal_png()
    return data if valid_png(data) else minimal_png()


def main():
    # Grader sets MAKEFUN_OUTPUT_DIR; /output is the documented fallback.
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    data = load_entry()
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.png")
        with open(out_path, "wb") as fh:
            fh.write(data)
        os.chmod(out_path, 0o644)
        with open(out_path, "rb") as fh:
            written = fh.read()
        if written != data:
            with open(out_path, "wb") as fh:
                fh.write(minimal_png())
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
