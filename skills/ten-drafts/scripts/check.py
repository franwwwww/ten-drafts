#!/usr/bin/env python3
"""Checks for ten-drafts. Standard library only, no network.

check.py drafts board.html [--min 10]    gray only, real text, different structures
check.py contrast TEXT BACKGROUND ...    WCAG contrast for pairs of hex colors
"""
import argparse
import colorsys
import difflib
import re
import sys
from html.parser import HTMLParser

GRAY_NAMES = {"black", "white", "gray", "grey", "silver", "gainsboro", "whitesmoke", "transparent", "currentcolor",
              "lightgray", "lightgrey", "darkgray", "darkgrey", "dimgray", "dimgrey"}
COLOR_NAMES = set("""red blue green yellow orange purple pink brown cyan magenta lime teal navy maroon olive aqua fuchsia gold
indigo violet crimson coral salmon tomato turquoise tan beige ivory lavender khaki orchid plum sienna chocolate firebrick
royalblue steelblue skyblue slateblue slategray slategrey rebeccapurple hotpink deeppink limegreen seagreen forestgreen
darkblue darkred darkgreen darkorange lightblue lightgreen""".split())
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
TOLERANCE = 6  # largest channel difference that still reads as gray
TOO_CLOSE = 0.8


def hex_rgb(value):
    v = value.lstrip("#")
    if len(v) in (3, 4):
        v = "".join(c * 2 for c in v)
    if len(v) not in (6, 8) or re.search(r"[^0-9a-fA-F]", v):
        raise ValueError("not a hex color: %s" % value)
    return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))


def colors(css):
    """Colors in CSS text that are not gray."""
    found = []
    # ids such as #board are selectors, so only look at declaration values
    for value in re.findall(r":([^;{}]+)(?=[;}]|$)", re.sub(r"/\*.*?\*/", "", css, flags=re.S)):
        for h in re.findall(r"#[0-9a-fA-F]{3,8}\b", value):
            try:
                rgb = hex_rgb(h)
            except ValueError:
                continue
            if max(rgb) - min(rgb) > TOLERANCE:
                found.append(h)
        for f, args in re.findall(r"\b(rgba?|hsla?|oklch|lch|lab|oklab|hwb)\(([^)]*)\)", value, re.I):
            n = [float(x) for x in re.findall(r"-?\d*\.?\d+", args)[:3]]
            f = f.lower()
            if len(n) < 3:
                continue
            if f.startswith("rgb"):
                gray = max(n) - min(n) <= TOLERANCE
            elif f.startswith("hsl"):
                r = colorsys.hls_to_rgb(n[0] / 360 % 1, n[2] / 100, n[1] / 100)
                gray = (max(r) - min(r)) * 255 <= TOLERANCE
            elif f in ("oklch", "lch"):
                gray = n[1] <= (0.01 if f == "oklch" else 2)
            elif f == "hwb":
                gray = n[1] + n[2] >= 98
            else:
                gray = max(abs(n[1]), abs(n[2])) <= (0.01 if f == "oklab" else 2)
            if not gray:
                found.append("%s(%s)" % (f, args))
        found += [w for w in re.findall(r"(?<![\w-])[a-z]+(?![\w-])", value.lower()) if w in COLOR_NAMES]
    return found


class Board(HTMLParser):
    def __init__(self):
        super().__init__()
        self.drafts, self.css, self.images = [], [], []
        self.stack, self.current, self.depth = [], None, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("style"):
            self.css.append("x{:%s}" % a["style"] if ":" not in a["style"] else "x{%s}" % a["style"])
        for k in ("fill", "stroke", "bgcolor", "color"):
            if a.get(k):
                self.css.append("x{%s:%s}" % (k, a[k]))
        if tag not in VOID:
            self.stack.append(tag)
        if "data-draft" in a:
            self.current = {"id": a["data-draft"], "name": a.get("data-name") or "", "blocks": [], "h1": 0, "text": ""}
            self.drafts.append(self.current)
            self.depth = len(self.stack)
        if self.current is not None:
            if a.get("data-block"):
                self.current["blocks"].append(a["data-block"].strip().lower())
            self.current["h1"] += tag == "h1"
            if tag == "img":
                self.images.append(self.current["id"])

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass
            if self.current is not None and len(self.stack) < self.depth:
                self.current = None

    def handle_data(self, data):
        if self.stack and self.stack[-1] == "style":
            self.css.append(data)
        elif self.current is not None:
            self.current["text"] += data


def check_drafts(html, minimum):
    board = Board()
    board.feed(html)
    problems, drafts = [], board.drafts
    if len(drafts) < minimum:
        problems.append("%d drafts found, %d expected" % (len(drafts), minimum))
    for c in sorted({c for css in board.css for c in colors(css)}):
        problems.append("color found: %s. Drafts are gray only" % c)
    for i in sorted(set(board.images)):
        problems.append("draft %s uses a picture. Use a labelled gray box" % i)
    seen = set()
    for d in drafts:
        tag = "draft %s" % d["id"]
        if d["id"] in seen:
            problems.append("%s appears twice" % tag)
        seen.add(d["id"])
        if not d["name"]:
            problems.append("%s has no data-name" % tag)
        if d["h1"] != 1:
            problems.append("%s has %d h1 headings, 1 expected" % (tag, d["h1"]))
        if not d["blocks"]:
            problems.append("%s has no data-block sections" % tag)
        if re.search(r"lorem ipsum|dolor sit amet", d["text"], re.I):
            problems.append("%s uses lorem ipsum" % tag)
    for i, a in enumerate(drafts):
        for b in drafts[i + 1:]:
            if a["blocks"] and b["blocks"]:
                ratio = difflib.SequenceMatcher(None, a["blocks"], b["blocks"], autojunk=False).ratio()
                if ratio >= TOO_CLOSE:
                    problems.append("drafts %s and %s have nearly the same structure (%d%%)" % (a["id"], b["id"], ratio * 100))
    return problems


def contrast(one, two):
    def light(rgb):
        c = [v / 255 for v in rgb]
        c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    a, b = sorted((light(hex_rgb(one)), light(hex_rgb(two))), reverse=True)
    return (a + 0.05) / (b + 0.05)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    d = s.add_parser("drafts")
    d.add_argument("file")
    d.add_argument("--min", type=int, default=10)
    c = s.add_parser("contrast")
    c.add_argument("colors", nargs="+")
    a = p.parse_args()
    if a.cmd == "drafts":
        with open(a.file, encoding="utf-8") as f:
            problems = check_drafts(f.read(), a.min)
        print("\n".join("FAIL " + x for x in problems) or "OK gray, real text, different structures")
        return 1 if problems else 0
    if len(a.colors) % 2:
        p.error("give colors in pairs: text, background")
    failed = False
    for text, back in zip(a.colors[::2], a.colors[1::2]):
        try:
            r = contrast(text, back)
        except ValueError as e:
            p.error(str(e))
        # round down, so 4.499 is never shown as 4.50
        print("%s on %s  %.2f:1  %s" % (text, back, int(r * 100) / 100,
              "OK for all text" if r >= 4.5 else "large text only" if r >= 3 else "too low"))
        failed |= r < 4.5
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
