"""Compare equal-size PNG frames at a shared crop, side-by-side and in place."""
import argparse
import html
from pathlib import Path

from contact_sheet import read_png


def render(frames, region):
    x, y, width, height = region
    buttons = []
    crops = []
    for index, (label, data) in enumerate(frames):
        label = html.escape(label)
        buttons.append(f'<button type="button" data-index="{index}" aria-pressed="{str(index == 0).lower()}">{label}</button>')
        crops.append(f'<figure><figcaption>{label}</figcaption><svg role="img" aria-label="{label}" '
                     f'viewBox="{x} {y} {width} {height}"><image width="{data[0][0]}" height="{data[0][1]}" '
                     f'href="data:image/png;base64,{data[1]}"/></svg></figure>')
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>State comparison</title><style>*{box-sizing:border-box}body{margin:20px;font:16px/1.4 system-ui;color:#222;background:#fff}'
            'h1{font-size:1.5rem}h2{font-size:1.1rem}section{display:flex;gap:12px;flex-wrap:wrap}figure{margin:0;max-width:100%}'
            'figcaption{font-weight:600;margin:5px 0}svg{display:block;width:min(var(--crop-width),100%);height:auto;max-width:100%}'
            'nav{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}button{padding:7px 10px;font:inherit;color:inherit}'
            'button[aria-pressed=true]{background:#242424;color:#fff}button:focus-visible{outline:3px solid #1260a0}#viewer svg{max-width:100%}</style>'
            f'<body style="--crop-width:{width}px"><h1>State comparison</h1><section>{"".join(crops)}</section>'
            f'<h2>Inspect in place</h2><nav aria-label="Frame">{"".join(buttons)}</nav><div id="viewer"></div>'
            '<script>const buttons=[...document.querySelectorAll("button")],images=[...document.querySelectorAll("figure svg")];'
            'function select(i){document.querySelector("#viewer").replaceChildren(images[i].cloneNode(true));'
            'buttons.forEach((b,j)=>b.setAttribute("aria-pressed",String(i===j)))}'
            'buttons.forEach((b,i)=>b.onclick=()=>select(i));select(0);</script></body></html>')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frame", nargs=2, action="append", required=True, metavar=("LABEL", "PNG"))
    parser.add_argument("--region", type=int, nargs=4, metavar=("X", "Y", "WIDTH", "HEIGHT"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 2 <= len(args.frame) <= 8:
        parser.error("Choose two to eight frames.")
    if len({name.strip() for name, _ in args.frame}) != len(args.frame) or any(not name.strip() for name, _ in args.frame):
        parser.error("Give every frame a distinct, nonempty label.")
    if args.output.resolve() in {Path(path).resolve() for _, path in args.frame}:
        parser.error("Choose an output separate from the source frames.")
    try:
        frames = [(name.strip(), read_png(Path(path))) for name, path in args.frame]
        width, height = frames[0][1][0]
        if any(frame[0] != (width, height) for _, frame in frames):
            parser.error("Capture every frame at the same pixel dimensions.")
        region = args.region or (0, 0, width, height)
        x, y, w, h = region
        if min(x, y) < 0 or min(w, h) < 1 or x + w > width or y + h > height:
            parser.error("Choose a nonempty crop inside the common frame.")
        args.output.write_text(render(frames, region), encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
