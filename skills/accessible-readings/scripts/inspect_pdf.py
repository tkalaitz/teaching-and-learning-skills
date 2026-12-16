"""Print what a source PDF is made of. Usage: python3 inspect_pdf.py file.pdf"""
import sys, collections, pymupdf
d = pymupdf.open(sys.argv[1])
cat = d.pdf_catalog()
print("pages", d.page_count, "| MarkInfo", d.xref_get_key(cat, "MarkInfo"), "| Lang", d.xref_get_key(cat, "Lang"))
fonts = collections.Counter(); no_text = []
for i, p in enumerate(d):
    n = 0
    for b in p.get_text("dict")["blocks"]:
        if b["type"] == 0:
            for l in b["lines"]:
                for s in l["spans"]:
                    fonts[(s["font"], round(s["size"], 1))] += len(s["text"]); n += len(s["text"])
        elif b["type"] == 1:
            print(f"page idx {i}: image at {[round(x) for x in b['bbox']]}")
    if n < 20: no_text.append(i)
print("most common fonts:", fonts.most_common(10))
print("pages with almost no text (scan or image-only):", no_text)
