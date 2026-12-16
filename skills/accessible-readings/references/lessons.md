# Lessons from the first fourteen readings

Each item is a bug that happened, and the fix.

## Source and OCR
- **Hyphens lost at line ends in a scan** (the OCR layer dropped them). Run a second OCR pass and take the true hyphens from it.
- **Em dash read as "?" or "-"**. Fix by context rules and a list of typos, and report the list.
- **Small caps lost their spaces** (adjacent small-cap spans in one line). Add a space between them.
- **Retyped copies have slips** (dropped words, wrong letters). Diff against the original, fix, and disclose.
- **Missing text or a missing photograph** in the source: mark the gap in the text, and say so in "About this copy".
- **Printed misspellings** (a name or a word): keep them, and list them in the About box.

## Layout
- **A superscript sorts out of order** because it is a separate line object on the same baseline. Merge fragments on the same baseline first.
- **Block quote vs first-line indent.** A quote starts only when its indent and the next line's indent are both large and the gap before it is large. Smaller type size is a better signal when the book sets quotes smaller.
- **Hanging lists** (items whose later lines are indented deeper than a paragraph indent): treat deeper indent as continuation.
- **Footnotes continue on the next page.** The first small-type lines at the bottom of the next page, with no number, are a continuation.
- **Quote crossing a page** is one quote.
- **`</em> <em>` merging** adds false spaces. Merge only when the gap is empty or whitespace, and keep the whitespace.
- **Table rows**: start a new row when the second column's line gap is larger than a normal line gap (12 pt), not when it is larger than the row's first line. Wrapped first-column labels join the row that starts at or before them.
- **A page with only a table or figure** has no body text for the page marker. Put the marker in the caption.

## Words
- **Suffix pieces** (ing, tion, ed) kept a hyphen after a join. Always join them.
- **Compounds at a line end** (human-centered, cross-cultural): keep the hyphen, using a keep-list plus the hyphenated forms that appear unbroken elsewhere in the text.
- **A name split by a hyphen** (`Savage-` then `Rumbaugh`): keep the hyphen, no space.
- **Words checked against `/usr/share/dict/words`** flag names and accents. Accented letters split a regex word into fragments (`caf`, `zanne`). Those are not bugs.

## Printing
- **Bookmarks land on the wrong page** when two headings share their first characters (a title and its first section). `post.py` uses the first 24 characters. Make them differ, or the heading's own text longer.
- Headings must be larger than 13 pt in the print CSS, or `post.py` cannot find them.
- A figure crop that cuts off labels: crop to the whole page width, not the picture frame.

## Canvas
- **Replacing a file** gives a new id, rewrites page links, and deletes its module item. Re-add the item.
- **A SubHeader created with a file title** by mistake: rename it with a PUT.
- **Uploaded to the wrong course.** If a file is not found, ask which course it went to.
- **The tab signs out** (single sign-on page). Ask the instructor to sign in. Never type their password.
- **A site behind a bot check** (Cloudflare): do not bypass. Say so, ask for the PDF.
- **Citation says one year, copy is another** (author's web version vs a later print): leave the citation as the instructor wrote it, and ask.

## Pipeline numbers (for planning)
A digital chapter of about 40 pages takes one pass and one fidelity check. A scan with figures and notes takes several passes. Expect the proofreading of a scan to dominate the time.
