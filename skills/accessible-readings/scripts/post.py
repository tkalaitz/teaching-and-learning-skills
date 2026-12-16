"""Add bookmarks and metadata to a Chrome-printed tagged PDF, and check it.
Usage: python3 post.py printed.pdf headings.json "Title" "Author" out.pdf
headings.json: [[1,"Document title"],[2,"Chapter 1"],[3,"Section"], ...]
Each heading is found by its first 24 characters in text larger than 13 pt."""
import pymupdf, json, sys, os
src, heads_file, title, author, out = sys.argv[1:6]
heads = json.load(open(heads_file))
d = pymupdf.open(src)
toc = []; start = 0
for lvl, txt in heads:
    key = txt[:24]
    for pn in range(start, d.page_count):
        hit = any(sp["text"].strip().startswith(key) and sp["size"] > 13
                  for b in d[pn].get_text("dict")["blocks"] if b["type"] == 0
                  for l in b["lines"] for sp in l["spans"])
        if hit:
            toc.append([lvl, txt, pn + 1]); start = pn; break
    else:
        print("NOT FOUND", txt)
if toc and toc[0][0] != 1: sys.exit("first heading must be level 1")
d.set_toc(toc)
d.set_metadata({"title": title, "author": author, "subject": "Accessible reformatted copy",
                "keywords": "", "creator": "", "producer": ""})
d.save(out, deflate=True, garbage=3)
e = pymupdf.open(out)
cat = e.pdf_catalog()
print(e.page_count, "pages;", len(e.get_toc()), "bookmarks")
print("Lang", e.xref_get_key(cat, "Lang"), "| MarkInfo", e.xref_get_key(cat, "MarkInfo"),
      "| StructTreeRoot", "StructTreeRoot" in e.xref_object(cat))
print(os.path.getsize(out), "bytes")
