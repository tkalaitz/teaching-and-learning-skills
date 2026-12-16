"""Compare the words of the source pages with the words of the finished PDF.
Usage: python3 check_words.py --src "a.pdf:1:17" [--src "b.pdf:1:38"] --out final.pdf --start "Chapter 1: Intro"
--src file:first_page_index:last_page_index (0-based, inclusive). Lines above y=45 or below y=600
are treated as running heads and banners; change with --top/--bottom.
Differences should be only things moved on purpose (notes, captions, chapter titles)."""
import argparse, re, difflib, pymupdf
ap = argparse.ArgumentParser()
ap.add_argument("--src", action="append", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--start", required=True); ap.add_argument("--top", type=float, default=45); ap.add_argument("--bottom", type=float, default=600)
a = ap.parse_args()
lines = []
for spec in a.src:
    f, i0, i1 = spec.rsplit(":", 2); d = pymupdf.open(f)
    for i in range(int(i0), int(i1) + 1):
        for b in d[i].get_text("dict")["blocks"]:
            if b["type"] != 0: continue
            for l in b["lines"]:
                if a.top < l["bbox"][1] < a.bottom:
                    lines.append("".join(s["text"] for s in l["spans"]).replace("­", ""))
S = re.sub(r"-\s+(?=\S)", "- ", " ".join(lines))
norm = lambda s: [w.lower() for w in re.findall(r"[A-Za-z0-9’‘'“”]+", re.sub(r"[-—–]", " ", s))]
out = pymupdf.open(a.out); T = "\n".join(p.get_text() for p in out)
T = T[T.index(a.start):]
T = re.sub(r"(?<!\w)\[\d{1,3}\](?!\w)", " ", T)   # page markers (also removes real [2012]-style brackets)
T = re.sub(r"\n\d+\n", " ", T)                     # printed footer page numbers
sw, tw = norm(S), norm(T)
n = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, sw, tw, autojunk=False).get_opcodes():
    if tag == "equal" or "".join(sw[i1:i2]) == "".join(tw[j1:j2]): continue
    n += 1; print(tag, sw[i1:i2][:25], "->", tw[j1:j2][:25])
print("differences:", n, "| source words", len(sw), "| output words", len(tw))
