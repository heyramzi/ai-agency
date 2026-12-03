"""A Tella project's edit.json read as the blocks candidates.py and restate.py read from a doc.json.

Tella has no paragraphs, so a pause of PARAGRAPH seconds starts a block, the way Descript breaks
one. Each word keeps its clip and time, so a candidate comes back as the span `editor-os drop` takes.
"""
import json

PARAGRAPH = 1.0     # a pause this long starts a new block
LONG_PAUSE = 1.0    # a pause this long inside the kept words is listed for pass 1


def is_edit(doc):
    return isinstance(doc, dict) and "sources" in doc and "timeline" in doc


def read(path, live=False):
    """The script of an edit.json, or None for any other file."""
    if not path.endswith(".json"):
        return None
    doc = json.load(open(path))
    return script(doc, live) if is_edit(doc) else None


def _mid(w):
    return (w["start"] + w["end"]) / 2


def _words(doc, live):
    """Every word in clip order (raw), or only the kept ones in play order (live)."""
    clips = {sid: n for n, sid in enumerate(doc["sources"], 1)}
    ranges = doc["timeline"]["ranges"]

    def tagged(sid, w):
        kept = any(r["source"] == sid and r["kept"] and r["start"] <= _mid(w) < r["end"]
                   for r in ranges)
        return dict(w, source=sid, clip=clips[sid], dropped=not kept)

    if not live:
        return [tagged(sid, w) for sid, src in doc["sources"].items()
                for w in sorted(src["words"], key=lambda w: w["start"])]
    out = []
    for r in ranges:
        if r["kept"]:
            words = sorted(doc["sources"][r["source"]]["words"], key=lambda w: w["start"])
            out += [tagged(r["source"], w) for w in words if r["start"] <= _mid(w) < r["end"]]
    return out


def script(doc, live=False):
    """{"blocks": [str], "words": [[(char start, char end, word)]], "clips": n} for a doc."""
    blocks, words, prev = [], [], None
    for w in _words(doc, live):
        if (prev is None or w["source"] != prev["source"]
                or not 0 <= w["start"] - prev["end"] < PARAGRAPH):
            blocks.append("")
            words.append([])
        at = len(blocks[-1]) + (1 if blocks[-1] else 0)
        blocks[-1] = f"{blocks[-1]} {w['text']}" if blocks[-1] else w["text"]
        words[-1].append((at, at + len(w["text"]), w))
        prev = w
    return {"blocks": blocks, "words": words, "clips": len(doc["sources"])}


def _seconds(s):
    return f"{s:.3f}".rstrip("0").rstrip(".")


def _arg(group, clips):
    clip = "" if clips == 1 else f"{group[0]['clip']}="
    return f"{clip}{_seconds(group[0]['start'])}-{_seconds(group[-1]['end'])}"


def drop_args(script, slices):
    """The `editor-os drop` spans for (block, start, end) character slices: the words starting inside them.

    One span per run of words in one clip, so a slice over a seam or a clip change gives two.
    """
    picked = [w for bi, s, e in slices for at, _, w in script["words"][bi] if s <= at < e]
    groups = []
    for w in picked:
        last = groups[-1][-1] if groups else None
        if last and last["source"] == w["source"] and last["start"] < w["start"]:
            groups[-1].append(w)
        else:
            groups.append([w])
    return [_arg(g, script["clips"]) for g in groups]


def dropped_marks(script):
    """One mark per character the edit already drops, block by block, in the shape candidates.masks gives."""
    marks = [bytearray(len(b)) for b in script["blocks"]]
    for bi, words in enumerate(script["words"]):
        for s, e, w in words:
            if w["dropped"]:
                marks[bi][s:e] = b"\x01" * (e - s)
    return marks


def pauses(script):
    """Long pauses between kept words in one clip, each with the span that trims it."""
    out = []
    kept = [w for words in script["words"] for _, _, w in words if not w["dropped"]]
    for a, b in zip(kept, kept[1:]):
        if a["source"] == b["source"] and b["start"] - a["end"] >= LONG_PAUSE:
            clip = "" if script["clips"] == 1 else f"{a['clip']}="
            out.append((b["start"] - a["end"], a["text"], b["text"],
                        f"{clip}{_seconds(a['end'])}-{_seconds(b['start'])}"))
    return out


def live_time(doc, source, t):
    """Where raw second t of a source plays in the cut, or None when a dropped range holds it."""
    clock = 0.0
    for r in doc["timeline"]["ranges"]:
        if r["kept"] and r["source"] == source and r["start"] <= t < r["end"]:
            return clock + t - r["start"]
        if r["kept"]:
            clock += r["end"] - r["start"]
    return None


def _clock(s):
    return f"{int(s // 60)}:{s % 60:05.2f}"


def window(doc, a, b, live=False):
    """Raw words starting between a and b seconds as text@start (plus /m:ss.ss live), a dropped one in [brackets]."""
    out = []
    for w in _words(doc, False):
        if a <= w["start"] <= b:
            at = f"@{w['start']:.1f}"
            if live and not w["dropped"]:
                at += "/" + _clock(live_time(doc, w["source"], w["start"]))
            out.append((f"[{w['text']}]" if w["dropped"] else w["text"]) + at)
    return " ".join(out)


def _span(args):
    """Seconds from `a b`, `"a b"` or `a-b`, however the shell split them."""
    return [float(x) for x in " ".join(args).replace("-", " ").split()]


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        sys.exit("usage: editwords.py <edit.json> <from> <to> [--live]   (also \"from to\" or from-to; --live adds each kept word's time in the cut)")
    doc = json.load(open(sys.argv[1]))
    live = "--live" in sys.argv
    nums = _span([a for a in sys.argv[2:] if a != "--live"])
    if len(nums) % 2:
        sys.exit(f"editwords.py: {len(nums)} numbers, need from/to pairs")
    for a, b in zip(nums[::2], nums[1::2]):
        print(f"{_seconds(a)}-{_seconds(b)}: {window(doc, a, b, live)}")
