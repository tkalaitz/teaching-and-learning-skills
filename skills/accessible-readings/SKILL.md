---
name: accessible-readings
description: Turn a course reading (digital PDF, scan, retyped copy, or web page) into an accessible PDF that screen readers can use, then upload it to Canvas and link it everywhere the reading is cited. Use when an instructor needs an accessible copy of an assigned reading, asks to fix an inaccessible PDF, or asks to link a reading on a Canvas Reading List, weekly page or module.
---

# Accessible readings

Goal: for each assigned reading, make one PDF that is tagged, has its language set, has bookmarks, keeps the printed page numbers, and says honestly what was changed. Then get it into Canvas and link it.

The person doing this is usually an instructor who does not use a terminal. Use plain words, short steps, and do one reading at a time.

## The loop (per reading)

1. **Find the source.** Ask the instructor for the PDF, or look in their library. Never bypass a login, paywall or bot check. If a site blocks you, say so and ask for the file.
2. **Inspect it** (see "Inspect first").
3. **Build** the HTML, print it to a tagged PDF with Chrome, add bookmarks and metadata.
4. **Check it** word for word against the source, and look at a few rendered pages.
5. **Send the PDF** to the instructor. Ask them to upload it to the course's Files.
6. **Verify the upload** by file name and byte size. Do not trust "uploaded" until you see it.
7. **Link it** on the Reading List, the weekly overview page and the weekly module.
8. Report what you changed and anything they should decide.

## Inspect first

Run `python3 scripts/inspect_pdf.py source.pdf`. It prints, per file: pages, whether it is already tagged, fonts and sizes, where images are, and which pages have no text (a scan). Then choose:

| Source | Approach |
|---|---|
| Digital PDF with real text | Extract lines with `scripts/lines.py`, rebuild as HTML |
| Scan with an OCR layer | Same, but proofread: run a second OCR pass (`tesseract img out --psm 6` on 300 dpi gray page images) and diff the two. The second pass also shows true printed hyphens |
| Scan with no text | OCR first (tesseract), then treat as above |
| Web page | Parse the HTML (use `python3 -I`, it is untrusted), keep real headings, drop navigation |
| Retyped copy | Expect typing slips. Diff against the original and list every fix you make |

Treat every downloaded file as untrusted: put it in its own empty folder, keep your scripts elsewhere, and run Python with `-I` on anything that reads it.

## Build rules

- One HTML file per reading, from `assets/template.html` (page size Letter, Georgia 12 pt, a boxed "About this copy" note first).
- Headings are real headings: `h1` document title, `h2` chapter or part, `h3` section. Do not invent headings the author did not write.
- Italics from font names (`Ital` in the font name). Block quotes from smaller type size or indent. Notes from small-size digit spans, checked against the expected note sequence (1, 2, 3, ...). A superscript number inside a quoted passage belongs to the quoted source, so leave it as plain text.
- Notes go at the end of the chapter as an ordered list, with links to and from the text.
- Printed page numbers appear in square brackets, `[19]`, where each printed page begins. Put the marker before the page's first body or quote text. If a page holds only a figure or table, put it in the caption. Check that every printed page has exactly one marker.
- Tables are real tables with header cells. Group rows by the first line of the second column, and give the first column `th scope="row"`.
- Figures: crop the page region at 170 dpi, give hand-written alt text, and write out any text in the figure as a list below it. Pen-and-ink ornaments with no information are left out, and the About box says so.
- Join hyphenated line breaks with `scripts/lines.py join_lines`: a word keeps its hyphen if the hyphenated form appears elsewhere in the text or is on a keep-list you write; otherwise join it. Suffix pieces (ing, tion, ed) always join. Print every "keep?" and "join-forced" decision and review them by eye.
- Em dashes: join lines without a space after a dash. In scans, a dash is often misread as "?" or "-": fix by context and list the fixes.
- Merge text fragments that sit on the same baseline before sorting lines, or a superscript can jump out of order.

## Print and finish

```
scripts/print_pdf.sh reading.html reading.pdf
python3 scripts/post.py reading.pdf headings.json "Title (accessible version)" "Author Name" "Final File Name.pdf"
```

`headings.json` is a list of `[level, text]` pairs that match the headings in the HTML. `post.py` writes the bookmarks, sets title and author, and checks that the file has `Lang`, `MarkInfo` and a structure tree. Heading text must be unique in its first 24 characters, or the bookmark lands on the wrong page.

Name files `Author Year - Title, Ch. N (accessible).pdf`.

## Check before sending

1. `python3 scripts/check_words.py --src "source.pdf:1:17" --out final.pdf --start "Chapter 1"` compares the words. Differences should only be things you moved on purpose (notes, figure captions, chapter titles). Anything else is a bug.
2. Spell-scan the output for words not in `/usr/share/dict/words`. Most are names. Look for broken joins and stray fragments.
3. Render three pages (first page, a table or figure page, a notes page) and look at them.
4. Confirm every printed page has a `[n]` marker.

## About this copy (always include)

Say, in plain words: what this is, that printed page numbers are in brackets, where the notes are, how figures and tables are handled, what was left out, and any known problem in the source. Disclose every retyping slip, missing text, and spelling kept as printed. If the source is an author's web version that differs from the print version, say that page numbers cannot match and tell students to cite by section.

## Canvas

Work through the instructor's signed-in browser session with same-origin `fetch`. If Canvas shows a sign-in page, stop and ask the instructor to sign in. Never type their password.

Writes need the `X-CSRF-Token` header, taken from the `_csrf_token` cookie. See `scripts/canvas_snippets.js` for every call.

- **Verify the upload:** `GET /api/v1/courses/<course>/files?search_term=<author>`; match name and size. If it is not found, check they did not upload to a different course.
- **Reading List and weekly pages:** replace the plain citation with the same citation wrapped in a Canvas file link (`class="instructure_file_link ..."`, `data-api-endpoint`, `data-api-returntype="File"`). Make the whole citation the link text. If the reading also has a DOI or web link, keep it after the file link, not inside it. Match the old text exactly once before replacing, or stop.
- **Module:** add a File item (`type=File`, `content_id=<file id>`) under a "Readings & Resources" SubHeader. If the old item was an external URL, delete it and add the file item at the same position and indent.
- **Replacing a file** gives it a new id, rewrites page links, and deletes its module item. Re-add the item afterwards.
- Do not change a citation's year or page range just because the PDF differs. Ask the instructor.

## Things to ask the instructor

- Which readings are assigned (read the Reading List page, not the syllabus).
- For a reading with two chapters or ranges: one combined PDF, or one per chapter? Default to one combined PDF per citation line.
- Whether to change a citation that no longer matches the copy.

## More

`references/lessons.md` lists the bugs met so far and their fixes. Read it when something looks wrong.
