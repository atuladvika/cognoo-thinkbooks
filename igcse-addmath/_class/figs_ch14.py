"""Chapter 14 figures, redrawn from the coursebook diagrams (Exercise 14.4 Q 16 and Q 17, p. 365)."""
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for f in fm.findSystemFonts():
    if 'Poppins' in f: fm.fontManager.addfont(f)
NAVY, OCEAN, PALE = '#1e436d', '#007ea2', '#d6f7f3'
KW = dict(color=NAVY, fontsize=9, family='Poppins')
os.makedirs(os.path.join(HERE, 'assets', 'ch14'), exist_ok=True)
def _save(fig, name):
    fig.savefig(os.path.join(HERE, 'assets', 'ch14', name + '.png'), transparent=True, bbox_inches='tight', dpi=300); plt.close(fig)
def semicircle():   # Q 16: semicircle on EF = 12 cm, chord EG at angle theta to EF; region E-G-arc GF-F shaded
    fig, ax = plt.subplots(figsize=(2.6, 1.6), dpi=300)
    R = 6.0; th = 0.48; gx, gy = R * np.cos(2 * th), R * np.sin(2 * th)
    t = np.linspace(0, 2 * th, 80); xs = np.r_[-R, gx, R * np.cos(t)[::-1], R]; ys = np.r_[0, gy, R * np.sin(t)[::-1], 0]
    ax.fill(xs, ys, color=PALE, zorder=0)
    tt = np.linspace(0, np.pi, 200); ax.plot(R * np.cos(tt), R * np.sin(tt), color=NAVY, lw=1.2)
    ax.plot([-R, R], [0, 0], color=NAVY, lw=1.2); ax.plot([-R, gx], [0, gy], color=NAVY, lw=1.2)
    a = np.linspace(0, th, 30); ax.plot(-R + 1.7 * np.cos(a), 1.7 * np.sin(a), color=NAVY, lw=0.9)
    ax.text(-R + 1.0, 0.25, r'$\theta$', color=NAVY, fontsize=10)
    ax.text(-R - 0.35, -0.2, 'E', style='italic', ha='right', **KW); ax.text(R + 0.25, -0.2, 'F', style='italic', **KW)
    ax.text(gx + 0.15, gy + 0.2, 'G', style='italic', **KW); ax.text(-1.5, -1.25, '12 cm', ha='center', **KW)
    ax.set_xlim(-7, 7); ax.set_ylim(-1.8, 6.6); ax.set_aspect('equal'); ax.axis('off'); _save(fig, 'semicircle')
def tri_circle():   # Q 17: isosceles triangle PQR in a circle, centre O, radius r; angle ORP = theta
    fig, ax = plt.subplots(figsize=(2.2, 2.3), dpi=300)
    r = 3.0; th = 0.42; Rp = (0, r); P = (r * np.cos(np.pi / 2 + np.pi - 2 * th - 0.0), 0)
    a1 = np.pi / 2 + 2 * th + (np.pi - 4 * th) * 0  # angle of P measured from the centre
    angP = np.pi / 2 + (np.pi - 2 * th); angQ = np.pi / 2 - (np.pi - 2 * th)
    P = (r * np.cos(angP), r * np.sin(angP)); Q = (r * np.cos(angQ), r * np.sin(angQ))
    ax.fill([Rp[0], P[0], Q[0]], [Rp[1], P[1], Q[1]], color=PALE, zorder=0)
    t = np.linspace(0, 2 * np.pi, 300); ax.plot(r * np.cos(t), r * np.sin(t), color=NAVY, lw=1.2)
    ax.plot([Rp[0], P[0], Q[0], Rp[0]], [Rp[1], P[1], Q[1], Rp[1]], color=NAVY, lw=1.2)
    for pt in (Rp, P, Q): ax.plot([0, pt[0]], [0, pt[1]], color=NAVY, lw=0.8, ls='--')
    ax.plot(0, 0, 'o', color=NAVY, ms=2.5)
    a = np.linspace(-np.pi / 2 - th, -np.pi / 2, 30); ax.plot(0.9 * np.cos(a), r + 0.9 * np.sin(a), color=NAVY, lw=0.9)
    ax.text(-0.62, r - 1.45, r'$\theta$', color=NAVY, fontsize=10)
    ax.text(0, r + 0.2, 'R', style='italic', ha='center', **KW); ax.text(P[0] - 0.25, P[1] - 0.3, 'P', style='italic', ha='right', **KW)
    ax.text(Q[0] + 0.25, Q[1] - 0.3, 'Q', style='italic', **KW); ax.text(0.18, 0.1, 'O', style='italic', **KW)
    ax.text(0.12, r / 2, 'r', style='italic', **KW); ax.text(P[0] / 2 - 0.1, P[1] / 2 + 0.15, 'r', style='italic', ha='right', **KW)
    ax.text(Q[0] / 2 + 0.1, Q[1] / 2 + 0.15, 'r', style='italic', **KW)
    ax.set_aspect('equal'); ax.axis('off'); _save(fig, 'tri_circle')
semicircle(); tri_circle()
