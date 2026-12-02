#!/usr/bin/env python3
"""Group Polish keyword variants (inflected forms, word order) into topics.

Input: a text file (or stdin with "-") with one keyword per line, optionally
followed by a tab or semicolon and a number (search volume or clicks), e.g. a
GSC export.

  pl_keyword_forms.py keywords.txt
  pl_keyword_forms.py keywords.txt --json

Mode "spacy" (accurate) is used when spaCy and the pl_core_news_sm model are
installed:  pip install spacy && python -m spacy download pl_core_news_sm
Otherwise mode "approximate" uses diacritic folding and suffix stripping. It
is good enough to merge "buty damskie / butów damskich" but can over-merge
short words, so check the groups before reporting them.
"""
import argparse
import json
import re
import sys
import unicodedata
from collections import OrderedDict

STOPWORDS = {"w", "we", "z", "ze", "na", "do", "dla", "i", "oraz", "od", "po", "o", "u", "przy", "pod", "nad",
             "a", "lub", "czy", "jak", "się", "sie", "to", "the"}
# Longest first. Applied after diacritics are folded to ASCII.
SUFFIXES = ["owie", "ami", "ach", "ego", "emu", "ymi", "imi", "ych", "ich", "owi", "ym", "im", "om", "ow",
            "ej", "ie", "ia", "iu", "a", "e", "i", "o", "u", "y"]
MIN_STEM = 3


def fold(s):
    s = s.replace("ł", "l").replace("Ł", "L")
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


# Stem alternations that plain suffix stripping misses: personal plurals and
# locatives in -erzy/-erze (fryzjerzy, fryzjerze -> fryzjer; kelnerzy -> kelner).
ALTERNATIONS = [("erzy", "er"), ("erze", "er")]


def approx_stem(word):
    w = fold(word.lower())
    for end, repl in ALTERNATIONS:
        if w.endswith(end) and len(w) - len(end) >= MIN_STEM:
            return w[: -len(end)] + repl
    for suf in SUFFIXES:
        if w.endswith(suf) and len(w) - len(suf) >= MIN_STEM:
            return w[: -len(suf)]
    return w


def load(path):
    fh = sys.stdin if path == "-" else open(path, encoding="utf-8")
    rows = []
    for line in fh:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = re.split(r"[\t;]", line)
        kw = parts[0].strip()
        vol = None
        if len(parts) > 1:
            try:
                vol = float(parts[1].replace(" ", "").replace(",", "."))
            except ValueError:
                vol = None
        rows.append((kw, vol))
    return rows


def make_keyer():
    try:
        import spacy  # noqa: F401
        nlp = spacy.load("pl_core_news_sm", disable=["parser", "ner"])

        def key(kw):
            lem = [t.lemma_.lower() for t in nlp(kw) if t.is_alpha and t.text.lower() not in STOPWORDS]
            return " ".join(sorted(fold(x) for x in lem))
        return "spacy", key
    except Exception:
        def key(kw):
            toks = [t for t in re.findall(r"[\wąćęłńóśźżĄĆĘŁŃÓŚŹŻ]+", kw.lower()) if t not in STOPWORDS]
            return " ".join(sorted(approx_stem(t) for t in toks))
        return "approximate", key



def _utf8_stdio():
    """Polish text must print on Windows consoles too, whose default code page cannot encode it."""
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass

def main():
    _utf8_stdio()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", help="keyword file, or - for stdin")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    rows = load(args.path)
    mode, key = make_keyer()
    groups = OrderedDict()
    for kw, vol in rows:
        groups.setdefault(key(kw), []).append((kw, vol))

    out = []
    for k, members in groups.items():
        vols = [v for _, v in members if v is not None]
        # Representative: highest volume, else the shortest form.
        rep = max(members, key=lambda m: (m[1] or 0, -len(m[0])))[0] if vols else min(members, key=lambda m: len(m[0]))[0]
        out.append({"topic": rep, "key": k, "variants": [m[0] for m in members],
                    "total_volume": sum(vols) if vols else None})
    out.sort(key=lambda g: (-(g["total_volume"] or 0), -len(g["variants"])))

    if args.json:
        print(json.dumps({"mode": mode, "keywords": len(rows), "topics": len(out), "groups": out},
                         ensure_ascii=False, indent=2))
    else:
        print(f"mode: {mode}   keywords: {len(rows)}   topics: {len(out)}\n")
        for g in out:
            vol = "" if g["total_volume"] is None else f"  [{g['total_volume']:g}]"
            print(f"* {g['topic']}{vol}")
            for v in g["variants"]:
                if v != g["topic"]:
                    print(f"    - {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
