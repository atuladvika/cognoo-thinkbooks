"""Page-space bounding boxes for SVG drawing elements, following every parent transform (svgtree.bbox only reads the
element's own transform, which misses icons drawn inside transformed groups)."""
import re
from lxml import etree
NS = '{http://www.w3.org/2000/svg}'

def _mat(e):
    m = re.search(r'matrix\(([^)]*)\)', e.get('transform', ''))
    return [float(v) for v in re.split(r'[ ,]+', m.group(1).strip())] if m else [1, 0, 0, 1, 0, 0]

def _mul(A, B):
    a, b, c, d, e, f = A; a2, b2, c2, d2, e2, f2 = B
    return [a*a2 + c*b2, b*a2 + d*b2, a*c2 + c*d2, b*c2 + d*d2, a*e2 + c*f2 + e, b*e2 + d*f2 + f]

def ctm(e):
    chain = []
    while e is not None and e.tag != NS + 'svg':
        chain.append(e); e = e.getparent()
    M = [1, 0, 0, 1, 0, 0]
    for x in reversed(chain):
        M = _mul(M, _mat(x))
    return M

def drawn(root):
    """Visible path/image elements (not inside defs, clipPath or mask)."""
    for e in root.iter(NS + 'path', NS + 'image'):
        if any(a.tag in (NS + 'clipPath', NS + 'mask', NS + 'defs') for a in e.iterancestors()):
            continue
        yield e

def bbox(e):
    M = ctm(e)
    if e.tag == NS + 'image':
        x, y, w, h = (float(e.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
        pts = [(x, y), (x + w, y + h)]
    else:
        v = [float(t) for t in re.findall(r'-?\d*\.?\d+(?:e-?\d+)?', e.get('d', ''))]   # rough: numbers taken as x,y pairs
        pts = list(zip(v[0::2], v[1::2]))
    if not pts:
        return None
    X = [M[0]*x + M[2]*y + M[4] for x, y in pts]; Y = [M[1]*x + M[3]*y + M[5] for x, y in pts]
    return (min(X), min(Y), max(X), max(Y))

def remove(svg_text, pred):
    """Remove drawn elements whose page bbox satisfies pred(bb, el). Returns (svg_text, count)."""
    root = etree.fromstring(svg_text.encode())
    hits = [e for e in drawn(root) if (bb := bbox(e)) and pred(bb, e)]
    for e in hits:
        e.getparent().remove(e)
    return etree.tostring(root, encoding='unicode'), len(hits)
