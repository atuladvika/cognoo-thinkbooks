"""Generate every exercise of the given chapter files in order, numbering pages continuously from 12 (pages 3-5 are contents,
6-11 the front matter). A Notes page is added automatically before a Chapter Summary or exercise opener that would otherwise
start on an odd page (see _class/pagemap.py).
Usage: python3 build_chapter.py chapters/ch1_summary.py chapters/ch1_ex1.py ... chapters/ch2_summary.py chapters/ch2_ex1.py ..."""
import os, sys, subprocess
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
sys.path.insert(0, '_class')
from pagemap import plan, last_page
entries = plan(sys.argv[1:])
prev = None
for f, m, p, notes in entries:
    if notes:   # blank Notes page closing the previous unit
        subprocess.run([sys.executable, '_class/guide_gen.py', prev], check=True, env=dict(os.environ, FIRST=str(notes), NOTES_ONLY='1'))
    subprocess.run([sys.executable, '_class/guide_gen.py', f], check=True, env=dict(os.environ, FIRST=str(p)))
    prev = f
print('last page', last_page(entries))
