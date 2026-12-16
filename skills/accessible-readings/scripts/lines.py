"""Helpers for turning a digital PDF into clean paragraphs. Import from your build script:
    from lines import lines_of, spans_html, join_lines, fin
Typical use per page:
    for l in lines_of(page): ...  # each l has x, y, x1, size, font, text, html
Then group lines into paragraphs: a line starts a new paragraph when its x is the first-line
indent (look at the page: e.g. 66 <= x < 75 when body text starts at x=60), when the previous
item was not body text, or when a list item starts. Indented lines far deeper than the first-line
indent are continuations (hanging lists)."""
import re, html
esc = lambda s: html.escape(s, quote=False)
SUFFIX = ("ing","tion","tions","ed","ment","ments","ness","ity","ities","ly","able","ible","ance","ence",
          "ical","ally","ize","ized","izes","ization","ers","er","es","al","ive","ous")
try:
    DICT = set(w.strip().lower() for w in open("/usr/share/dict/words"))
except OSError:
    DICT = set()

def spans_html(spans, small=False):
    """Italic spans become <em>. Superscript digits become a note marker \\x01N\\x02 (or <sup>N</sup>
    when `small` is true, e.g. inside a quoted passage whose notes are not this book's)."""
    out = ""
    for s in spans:
        t = s["text"].replace("­", "")
        if not t: continue
        sup = (s["flags"] & 1) or (s["size"] < 7.5 and t.strip().isdigit())
        if sup and t.strip().isdigit():
            out += f"<sup>{t.strip()}</sup>" if small else f"\x01{t.strip()}\x02"; continue
        t = esc(t)
        out += f"<em>{t}</em>" if ("Ital" in s["font"] and t.strip()) else t
    return out

def lines_of(page, small_size=None):
    """Lines in reading order, with same-baseline fragments merged (a superscript or a split span
    can otherwise sort out of place). Banners/running heads are NOT removed here: filter by y."""
    res = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0: continue
        for l in b["lines"]:
            sp = [s for s in l["spans"] if s["text"] != ""]
            if not sp or not "".join(s["text"] for s in sp).strip(): continue
            res.append(dict(x=l["bbox"][0], y=l["bbox"][1], x1=l["bbox"][2], sp=sp,
                            font=sp[0]["font"], size=sp[0]["size"], text="".join(s["text"] for s in sp)))
    res.sort(key=lambda l: (l["y"], l["x"])); merged = []
    for l in res:
        for m in merged:
            if abs(m["y"] - l["y"]) < 3 and (0 <= l["x"] - m["x1"] < 12 or 0 <= m["x"] - l["x1"] < 12):
                a, b = (m, l) if m["x"] <= l["x"] else (l, m)
                m.update(sp=a["sp"] + b["sp"], x=a["x"], x1=b["x1"], text=a["text"] + b["text"],
                         y=a["y"], font=a["font"], size=a["size"]); break
        else: merged.append(l)
    merged.sort(key=lambda l: (round(l["y"]), l["x"]))
    for l in merged: l["html"] = spans_html(l["sp"], small=(small_size is not None and l["size"] == small_size))
    return merged

def fin(h):
    h = re.sub(r"\s+", " ", h).strip()
    return re.sub(r"</em>(\s*)<em>", r"\1", h)

def join_lines(lines, keep=(), vocab_hyphenated=(), vocab_plain=(), log=None):
    """Join line html into one paragraph. A line ending in a hyphen:
    - next line starts with a capital: keep hyphen, no space (a name or compound)
    - hyphenated form is in `keep` or `vocab_hyphenated`: keep the hyphen
    - otherwise join, dropping the hyphen. `log` gets (decision, left|right) so you can review them.
    A dash at a line end joins with no space."""
    plain = lambda s: re.sub(r"<[^>]+>", "", s)
    out = lines[0]
    for nxt in lines[1:]:
        if re.search(r"[A-Za-z]-$", plain(out)) and re.match(r"(<[^>]+>)*[a-z]", nxt):
            left = re.search(r"([A-Za-z]+)(</em>)?-(</em>)?$", out).group(1)
            right = re.match(r"(?:<[^>]+>)*([a-z]+)", nxt).group(1)
            hy, joined = (left + "-" + right).lower(), (left + right).lower()
            if hy in keep or hy in vocab_hyphenated:
                why, drop = "keep", False
            else:
                why = "join" if (joined in DICT or joined in vocab_plain or right in SUFFIX) else "join-forced"; drop = True
            if log is not None: log.append((why, left + "|" + right))
            out = (re.sub(r"-(</em>)?$", r"\1", out) + nxt) if drop else out + nxt
        elif re.search(r"[A-Za-z]-$", plain(out)) and re.match(r"(<[^>]+>)*[A-Z]", nxt): out += nxt
        elif re.search(r"[—–]$", plain(out)): out += nxt
        else: out += " " + nxt
    return out
