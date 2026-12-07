"""Chapter 15 figures, redrawn from the coursebook diagrams (Exercises 15.10 and 15.11, pp. 400-408) and one bank figure.
Each graph is drawn from its equation: Deep Navy axes, Ocean Blue curves, Pale Mint shading, dashed boundary lines."""
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for f in fm.findSystemFonts():
    if 'Poppins' in f: fm.fontManager.addfont(f)
plt.rcParams['mathtext.fontset'] = 'stix'
NAVY, OCEAN, PALE, RED = '#1e436d', '#007ea2', '#d6f7f3', '#b5333b'
OUT = os.path.join(HERE, 'assets', 'ch15'); os.makedirs(OUT, exist_ok=True)
pi = np.pi

def graph(name, curves, xr, yr, shade=(), vlines=(), xt=(), yt=(), labels=(), size=(2.3, 1.6), hlines=(), pts=(), O=True, tag=None):
    """curves: [(f, x0, x1)]; shade: [(x0, x1, top, bottom)] (top/bottom are functions or numbers);
    xt/yt: [(value, text)] tick labels; labels: [(x, y, text, ha)]; vlines/hlines: dashed (value, lo, hi)."""
    fig, ax = plt.subplots(figsize=size, dpi=300)
    for x0, x1, top, bot in shade:
        xs = np.linspace(x0, x1, 400)
        T = top(xs) if callable(top) else np.full_like(xs, top); B = bot(xs) if callable(bot) else np.full_like(xs, bot)
        ax.fill_between(xs, T, B, color=PALE, lw=0, zorder=0)
    for f, x0, x1 in curves:
        xs = np.linspace(x0, x1, 600); ys = f(xs)
        ys = np.where((ys > yr[1] + 0.5 * (yr[1] - yr[0])) | (ys < yr[0] - 0.5 * (yr[1] - yr[0])), np.nan, ys)
        ax.plot(xs, ys, color=OCEAN, lw=1.3, zorder=3)
    for v, lo, hi in vlines: ax.plot([v, v], [lo, hi], color=OCEAN, lw=0.8, ls=(0, (3, 2)), zorder=2)
    for v, lo, hi in hlines: ax.plot([lo, hi], [v, v], color=OCEAN, lw=0.8, ls=(0, (3, 2)), zorder=2)
    ax.annotate('', xy=(xr[1], 0), xytext=(xr[0], 0), arrowprops=dict(arrowstyle='-|>', color=NAVY, lw=0.9, mutation_scale=7), zorder=4)
    ax.annotate('', xy=(0, yr[1]), xytext=(0, yr[0]), arrowprops=dict(arrowstyle='-|>', color=NAVY, lw=0.9, mutation_scale=7), zorder=4)
    dx = (xr[1] - xr[0]) / 40; dy = (yr[1] - yr[0]) / 30
    ax.text(xr[1], -1.6 * dy, '$x$', ha='center', va='top', color=NAVY, fontsize=9)
    ax.text(-dx, yr[1], '$y$', ha='right', va='top', color=NAVY, fontsize=9)
    if O: ax.text(-0.6 * dx, -0.8 * dy, '$O$', ha='right', va='top', color=NAVY, fontsize=9)
    for v, t in xt: ax.text(v, -1.2 * dy if not isinstance(t, tuple) else t[1], t if not isinstance(t, tuple) else t[0], ha='center', va='top', color=NAVY, fontsize=8.5)
    for v, t in yt: ax.text(-dx, v, t, ha='right', va='center', color=NAVY, fontsize=8.5)
    for px, py in pts: ax.plot(px, py, 'o', color=NAVY, ms=2.6, zorder=5)
    for lx, ly, t, ha in labels: ax.text(lx, ly, t, ha=ha, va='center', color=NAVY, fontsize=8.5)
    if tag: ax.text(xr[0], yr[1] + dy, tag, ha='left', va='top', color=RED, fontsize=10, family='Poppins', fontweight='bold')
    ax.set_xlim(xr[0], xr[1] + dx); ax.set_ylim(yr[0], yr[1] + dy); ax.axis('off')
    fig.savefig(os.path.join(OUT, name + '.png'), transparent=True, bbox_inches='tight', dpi=300); plt.close(fig)

Z = 0
# ---------- Exercise 15.10 ----------
f = lambda x: x**3 - 6*x**2 + 9*x
graph('e10_1a', [(f, -0.25, 3.7)], (-0.5, 4.3), (-1, 5.2), shade=[(0, 3, f, Z)], xt=[(3, '3')], labels=[(2.2, 4.6, '$y = x^3 - 6x^2 + 9x$', 'left')], tag='a')
f = lambda x: 3*np.sqrt(np.maximum(x, 0)) - x
graph('e10_1b', [(f, 0, 10.3)], (-0.8, 11.5), (-1.2, 3.2), shade=[(0, 9, f, Z)], xt=[(9, '9')], labels=[(6.6, 2.7, r'$y = 3\sqrt{x} - x$', 'left')], tag='b')
f = lambda x: 3*x + 6/x**2 - 5
graph('e10_1c', [(f, 0.62, 3.6)], (-0.3, 4.0), (-0.8, 9.5), shade=[(1, 3, f, Z)], vlines=[(1, 0, f(1)), (3, 0, f(3))], xt=[(1, '1'), (3, '3')],
      labels=[(1.6, 7.6, r'$y = 3x + \dfrac{6}{x^2} - 5$', 'left')], tag='c')
f = lambda x: np.exp(x) + 2*np.exp(-x)
graph('e10_1d', [(f, 0, 1.3)], (-0.15, 1.5), (-0.4, 4.4), shade=[(0, 1, f, Z)], vlines=[(1, 0, f(1))], xt=[(1, '1')],
      labels=[(0.08, 4.15, r'$y = \mathrm{e}^x + 2\mathrm{e}^{-x}$', 'left')], tag='d')
f = lambda x: 2*np.sin(x) + 3*np.cos(x)
graph('e10_1e', [(f, 0, 1.95)], (-0.15, 2.2), (-0.5, 4.3), shade=[(0, pi/2, f, Z)], vlines=[(pi/2, 0, f(pi/2))], xt=[(pi/2, r'$\dfrac{\pi}{2}$')],
      labels=[(0.3, 4.15, r'$y = 2\sin x + 3\cos x$', 'left')], tag='e')
f = lambda x: 1 + np.sin(2*x)
graph('e10_1f', [(f, 0, 2.15)], (-0.15, 2.4), (-0.3, 2.5), shade=[(pi/4, pi/2, f, Z)], vlines=[(pi/4, 0, 2), (pi/2, 0, 1)],
      xt=[(pi/4, r'$\dfrac{\pi}{4}$'), (pi/2, r'$\dfrac{\pi}{2}$')], labels=[(1.05, 2.2, r'$y = 1 + \sin 2x$', 'left')], tag='f')
f = lambda x: x*(x - 2)
graph('e10_2a', [(f, -0.7, 2.7)], (-0.9, 3.2), (-1.4, 2.6), shade=[(0, 2, Z, f)], xt=[(2, '2')], labels=[(0.8, 2.2, '$y = x(x - 2)$', 'left')], tag='a')
f = lambda x: x - 5*np.cos(x/2)
graph('e10_2b', [(f, 0, 2.6)], (-0.2, 3.4), (-5.3, 1.3), shade=[(pi/3, pi/2, Z, f)], vlines=[(pi/3, f(pi/3), 0), (pi/2, f(pi/2), 0)],
      xt=[(pi/3, (r'$\dfrac{\pi}{3}$', 1.05)), (pi/2, (r'$\dfrac{\pi}{2}$', 1.05))], labels=[(2.7, 0.75, r'$y = x - 5\cos\dfrac{x}{2}$', 'left')], tag='b')
f = lambda x: 4/(x + 2)
graph('e10_2c', [(f, 0, 3.6)], (-0.3, 4.0), (-0.3, 2.4), shade=[(0, 3, f, Z)], vlines=[(3, 0, f(3))], xt=[(3, '3')],
      labels=[(2.3, 1.3, r'$y = \dfrac{4}{x + 2}$', 'left')], tag='c')
f = lambda x: x + 2/(2*x + 3)
graph('e10_2d', [(f, -1.42, 1.7)], (-1.6, 2.0), (-0.3, 3.4), shade=[(-1, 1, f, Z)], vlines=[(-1, 0, f(-1)), (1, 0, f(1))],
      xt=[(-1, '−1'), (1, '1')], labels=[(0.55, 2.6, r'$y = x + \dfrac{2}{2x + 3}$', 'left')], O=False, tag='d')
f = lambda x: (x + 2)*(x + 1)*(x - 1)
graph('e10_3', [(f, -2.45, 1.45)], (-2.7, 1.9), (-3.2, 3.6), shade=[(-2, -1, f, Z), (-1, 1, Z, f)], xt=[(-2, '−2'), (-1, '−1'), (1, '1')],
      labels=[(-1.2, 4.25, '$y = (x + 2)(x + 1)(x - 1)$', 'center')], size=(2.6, 1.9))
f = lambda x: x*np.exp(x)
graph('e10_7', [(f, -0.3, 2.25)], (-0.4, 2.5), (-0.6, 19), shade=[(0, 2, f, Z)], vlines=[(2, 0, f(2))], xt=[(2, '2')], labels=[(1.3, 17.5, r'$y = x\mathrm{e}^x$', 'left')])
f = lambda x: 4/(2*x - 1)
graph('e10_8', [(f, 0.62, 5.5)], (-0.3, 5.8), (-0.3, 13), shade=[(1, 3.3, f, Z)], vlines=[(1, 0, 13), (3.3, 0, f(3.3))], xt=[(1, '1'), (3.3, '$k$')],
      labels=[(1.6, 9, r'$y = \dfrac{4}{2x - 1}$', 'left')])
f = lambda x: np.log(x)
graph('e10_9', [(f, 0.7, 5.6)], (-0.3, 6.2), (-0.6, 1.9), shade=[(1, 5, f, Z)], vlines=[(5, 0, f(5))], xt=[(1, '1'), (5, '5')], labels=[(4.4, 1.9, r'$y = \ln x$', 'left')])
f = lambda x: x*np.sin(x)
graph('e10_10', [(f, 0, 3.25)], (-0.2, 3.6), (-0.3, 2.2), shade=[(pi/2, pi, f, Z)], vlines=[(pi/2, 0, f(pi/2))], xt=[(pi/2, r'$\dfrac{\pi}{2}$'), (pi, r'$\pi$')],
      labels=[(2.3, 2.0, r'$y = x\sin x$', 'left')])
# ---------- Exercise 15.11 ----------
f = lambda x: 1 + np.cos(x)
graph('e11_1', [(f, -pi, pi), (lambda x: 1 + 0*x, -pi, pi)], (-3.4, 3.6), (-0.2, 2.5), shade=[(-pi/2, pi/2, f, 1)],
      labels=[(0.6, 2.25, r'$y = 1 + \cos x$', 'left'), (pi + 0.1, 1.15, '$y = 1$', 'left')], size=(2.8, 1.4))
f = lambda x: 2 + 3*x - x**2
graph('e11_2', [(f, -0.6, 3.9)], (-0.8, 4.4), (-1.0, 5.0), shade=[(0, 2, f, 2)], hlines=[(2, 0, 2)], vlines=[(2, 0, f(2))], xt=[(2, '2')], yt=[(2, '2')],
      labels=[(2.9, 3.2, '$y = 2 + 3x - x^2$', 'left')])
f = lambda x: 3*x**2 + 2
graph('e11_3', [(f, -0.15, 2.35)], (-0.3, 2.7), (-1.0, 18.5), shade=[(0, 2, 14, f)], hlines=[(14, 0, 2.2)], yt=[(14, '14')], labels=[(0.3, 17.6, '$y = 3x^2 + 2$', 'left')])
f = lambda x: 2*np.sin(2*x) + 3*np.cos(x); g = lambda x: 3 - 6*x/pi
graph('e11_4', [(f, -0.2, 1.85), (g, -0.15, 1.8)], (-0.3, 2.1), (-0.9, 4.4), shade=[(0, pi/2, f, g)], xt=[(pi/2, (r'$\dfrac{\pi}{2}$', -0.35))], yt=[(3, '3')],
      labels=[(0.95, 4.25, r'$y = 2\sin 2x + 3\cos x$', 'left')])
f = lambda x: 3*np.sqrt(np.maximum(x, 0)); g = lambda x: 10 - x
graph('e11_7', [(f, 0, 12.5), (g, -0.6, 11)], (-0.8, 13), (-1, 11.5), shade=[(0, 4, f, Z), (4, 10, g, Z)],
      labels=[(9.6, 11.0, r'$y = 3\sqrt{x}$', 'right'), (7.0, 4.6, '$y = 10 - x$', 'left')])
f = lambda x: 6*x - x**2; g = lambda x: 2*x + 4
graph('e11_8', [(f, -0.3, 6.4), (g, -2.4, 2.6)], (-2.8, 7.0), (-1.2, 10.5), shade=[(-2, 2, g, Z), (2, 6, f, Z)], xt=[(6, '6'), (-2, '$P$')],
      pts=[(2, 8)], labels=[(1.5, 9.1, '(2, 8)', 'right'), (5.0, 9.0, '$y = 6x - x^2$', 'left')], size=(2.5, 1.7))
f = lambda x: np.sqrt(2*x + 1); g = lambda x: x/5 + 13/5
graph('e11_9', [(f, 0, 16), (g, 0, 16)], (-1.2, 17), (-0.6, 6.6), shade=[(0, 12, g, f)], pts=[(12, 5)], yt=[(1, '$P$'), (13/5, '$R$')],
      labels=[(9.0, 5.9, '$Q(12, 5)$', 'left'), (13.5, 4.5, r'$y = \sqrt{2x + 1}$', 'left')], size=(2.6, 1.6))
f = lambda x: 2 + np.cos(2*x); g = lambda x: 1 + 2*np.cos(2*x)
graph('e11_10', [(f, 0, pi), (g, 0, pi)], (-0.2, 3.6), (-1.3, 3.5), shade=[(0, pi, f, g)], vlines=[(pi, 0, 3)], xt=[(pi + 0.12, r'$\pi$')],
      labels=[(pi/2 + 0.05, 2.45, r'$y = 2 + \cos 2x$', 'center'), (pi/2, -1.25, r'$y = 1 + 2\cos 2x$', 'center')], size=(2.5, 1.8))
f = lambda x: 6/(x + 3); g = lambda x: 4 - x
graph('e11_11', [(f, -2.45, 4.6), (g, -2.6, 4.5)], (-2.9, 5.0), (-0.3, 12.5), shade=[(-2, 3, g, f)],
      labels=[(-2.6, 5.0, r'$y = \dfrac{6}{x + 3}$', 'right'), (1.3, 4.0, '$y = 4 - x$', 'left')], size=(2.5, 1.7))
# ---------- Bank question 3810 (Ex 15.10 practice) ----------
f = lambda x: 1/x
graph('b3810', [(f, 0.3, 3.4)], (-0.3, 3.7), (-0.3, 3.4), shade=[(1, np.e, f, Z)], vlines=[(1, 0, 1), (np.e, 0, f(np.e))], xt=[(1, '1'), (np.e, 'e')],
      labels=[(2.9, 0.75, r'$y = \dfrac{1}{x}$', 'left')], size=(2.1, 1.5))
print('ok')
