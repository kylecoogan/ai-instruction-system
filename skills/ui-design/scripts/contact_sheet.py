"""Build an offline, anonymous comparison of equally sized PNG screenshots."""
import argparse
import base64
import html
import struct
from pathlib import Path


def read_png(path):
    data = path.read_bytes()
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"{path} is not a PNG screenshot")
    size = struct.unpack(">II", data[16:24])
    if not all(size):
        raise ValueError(f"{path} has invalid dimensions")
    return size, base64.b64encode(data).decode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("screens", type=Path, nargs="+")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 2 <= len(args.screens) <= 6:
        parser.error("Supply two to six matched screenshots.")
    if args.output.resolve() in {p.resolve() for p in args.screens}:
        parser.error("The output must be separate from every input screenshot.")
    try:
        items = [read_png(path) for path in args.screens]
        size = items[0][0]
        if any(dimensions != size for dimensions, _ in items):
            parser.error("Screenshots must have the same pixel dimensions; capture the same viewport and scale.")
        figures = []
        for i, (_, encoded) in enumerate(items):
            label = chr(ord("A") + i)
            figures.append(f'<figure><figcaption>{label}</figcaption><img alt="Screenshot {label}" src="data:image/png;base64,{encoded}"></figure>')
        markup = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Visual comparison</title><style>*{box-sizing:border-box}body{margin:16px;background:#ececec;color:#171717;font:16px system-ui,sans-serif}header{display:flex;align-items:center;gap:16px;flex-wrap:wrap;margin-bottom:16px}main{display:flex;align-items:flex-start;flex-wrap:wrap;gap:12px}figure{margin:0}figcaption{font-weight:700;margin-bottom:4px}img{display:block;width:200px;height:auto;max-width:100%}body:has(#gray:checked) img{filter:grayscale(1)}body:has(#size:checked) figure{max-width:none}body:has(#size:checked) img{width:auto;max-width:none}label{cursor:pointer}input{width:1.1em;height:1.1em}</style>
<header><strong>Visual comparison</strong><label><input id="gray" type="checkbox"> Grayscale</label><label><input id="size" type="checkbox"> Actual pixels</label><span>DIMENSIONS</span></header><main>FIGURES</main></html>"""
        markup = markup.replace("DIMENSIONS", html.escape(f"{size[0]} × {size[1]} px")).replace("FIGURES", "".join(figures))
        args.output.write_text(markup, encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
