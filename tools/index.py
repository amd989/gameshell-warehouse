#!/usr/bin/env python3
"""Makes index.json, the list that Warehouse on a GameShell reads, from games/*/game.json.

  python tools/index.py           writes index.json
  python tools/index.py --check   changes nothing; fails when index.json is out of date
  python tools/index.py --links   also asks whether every download is there
"""
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/amd989/gameshell-warehouse/master/"
TYPES = {"launcher": (".tar.gz", ".tgz"), "pico8": (".p8.png", ".p8"), "tic80": (".tic",)}
NEEDED = ("title", "type", "file", "author", "license")


def address(folder, name, root):
    """A full address stays; the name of a file beside game.json becomes its address on GitHub."""
    if name.startswith("https://"):
        return name
    path = folder / name
    if "/" in name or "\\" in name or not path.is_file():
        raise ValueError("%s: no file %s" % (folder.name, name))
    return RAW + urllib.parse.quote(path.relative_to(root).as_posix())


def entry(folder, root):
    game = json.loads((folder / "game.json").read_text(encoding="utf-8"))
    missing = [k for k in NEEDED if not isinstance(game.get(k), str) or not game[k].strip()]
    if missing:
        raise ValueError("%s: game.json lacks %s" % (folder.name, ", ".join(missing)))
    title, kind = game["title"], game["type"]
    if kind not in TYPES:
        raise ValueError("%s: type has to be one of %s" % (folder.name, ", ".join(TYPES)))
    if title.startswith(".") or "/" in title or "\\" in title:      # it becomes a folder's name on the GameShell
        raise ValueError("%s: the title cannot be a folder's name" % folder.name)
    if not game["file"].endswith(TYPES[kind]):
        raise ValueError("%s: a %s game ends in %s" % (folder.name, kind, " or ".join(TYPES[kind])))
    found = {"title": title, "type": kind, "file": address(folder, game["file"], root)}
    if game.get("shots"):
        found["shots"] = address(folder, game["shots"], root)
    return found


def build(root=ROOT):
    rows = [entry(f.parent, root) for f in sorted((root / "games").glob("*/game.json"))]
    titles = [r["title"].lower() for r in rows]
    if len(set(titles)) != len(titles):
        raise ValueError("two games have the same title")
    return json.dumps({"list": sorted(rows, key=lambda r: r["title"].lower())}, indent=1, ensure_ascii=False) + "\n"


def main(args):
    try:
        text = build()
    except ValueError as x:
        sys.exit("error: %s" % x)
    index = ROOT / "index.json"
    if "--check" in args or "--links" in args:
        if not index.is_file() or index.read_text(encoding="utf-8") != text:
            sys.exit("error: index.json is out of date, run python tools/index.py")
    else:
        index.write_text(text, encoding="utf-8", newline="\n")
    if "--links" in args:
        for row in json.loads(text)["list"]:
            for url in (row["file"], row.get("shots")):
                if url:
                    with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30) as r:
                        print(r.status, r.headers.get("Content-Length"), url)
    print("%d game(s)" % len(json.loads(text)["list"]))


if __name__ == "__main__":
    main(sys.argv[1:])
