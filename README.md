# Cognoo ThinkBooks (CBSE CT Classes 3–8 and Cambridge IGCSE Add Maths)

Source of record for the Cognoo CT ThinkBook Companions and the IGCSE Additional Mathematics ThinkBook Guide.
One folder per class; each is built with `python3 make.py <output.pdf>` from inside that folder
(needs Python 3, PyMuPDF and Playwright with Chromium).

| Folder | Contents | Latest approved |
|---|---|---|
| `class3/` | Class 3, Chapter 1 sample | v9 (24 Nov 2026) |
| `class4/` | Class 4, Chapter 1 | v1 (24 Nov 2026) |
| `class5/` | Class 5, Chapter 1 | v1 (24 Nov 2026, for review) |
| `class6/` | Class 6, Chapter 1 | v1 (25 Nov 2026, for review) |
| `class7/` | Class 7, Chapter 1 | v1 (25 Nov 2026, for review) |
| `class8/` | Class 8, Chapter 1 | v1 (25 Nov 2026, for review) |

## Where things are (for Atul)

| Folder | What it is |
|---|---|
| `inputs/<book>/` (not in Git) | **You put files here**: handbooks, coursebook pages, question banks, QR Manager exports. `<book>` is `class3` … `class8` or `igcse-addmath` |
| `outputs/books/` | **Finished books**: latest PDFs and source zips (superseded ones in `outputs/books/older/`) |
| `outputs/lectures/<book>/` | **Finished lecture videos** (MP4) with a copy of each script (older versions in `older/`) |
| `outputs/youtube/<book>/<unit>/` | **YouTube upload packs**: upload text, thumbnail, captions (kept in Git) |
| `QR_Code_Map_*.csv` in each book folder | QR record: add each video link here after uploading |
| `_to_delete/` (not in Git) | Old files waiting for you to delete in Finder |

Everything else in `class3/` … `class8/` and `igcse-addmath/` (pages, overlays, assets, fonts, chapters, `_class/`, and the scripts in `lectures/` and `youtube/`) is Claude's build source.

- Never rebuild a book from a PDF; edit the pages/overlays here and rebuild.
- Print stock: front cover, inside front, inside back and back cover on card; all other pages on paper, kept even.
- QR codes: Cognoo QR Manager only; see each class's `QR_Code_Map_Class<N>.csv`.
