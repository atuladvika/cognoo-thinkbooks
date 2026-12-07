"""Page plan shared by build_chapter.py and adapt_front.py (29 Nov 2026).
Chapters are numbered continuously from page 12 in the order the files are given. A Chapter Summary or an exercise opener
must start on an even (left-hand) page: when the page before it ends on an even page, a Notes page is added automatically
(its text names the previous exercise), so no chapter file has to be edited to fix the page parity of the next one."""
import importlib.util, os

def load(f):
    sp = importlib.util.spec_from_file_location('m', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

def plan(files, first=12):
    """Return [(file, module, first_page, notes_page or None)] in book order."""
    out, p, prev = [], first, None
    for f in files:
        m = load(f)
        notes = None
        if m.PAGES and m.PAGES[0][0] in ('summary1', 'opener1') and p % 2 == 1 and prev is not None:
            notes = p; p += 1
        out.append((f, m, p, notes))
        p += len(m.PAGES); prev = f
    return out

def last_page(entries):
    f, m, p, _ = entries[-1]
    return p + len(m.PAGES) - 1
