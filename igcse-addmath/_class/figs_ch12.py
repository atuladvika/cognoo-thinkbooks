"""Figures for Chapter 12 exercises, redrawn in Cognoo colours (Deep Navy lines, Poppins labels).
cuboid.png: Exercise 12.6 Q 8 (a cuboid 2x cm by x cm by y cm, as in the coursebook diagram)."""
import os, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fm.fontManager.addfont(os.path.join(HERE, 'fonts', 'Poppins-Italic.ttf')); fm.fontManager.addfont(os.path.join(HERE, 'fonts', 'Poppins-Regular.ttf'))
NAVY = '#1e436d'
def cuboid():
    fig, ax = plt.subplots(figsize=(3.2, 2.2), dpi=300)
    W, Hh, dx, dy = 3.0, 1.6, 0.9, 0.6
    front = [(0, 0), (W, 0), (W, Hh), (0, Hh), (0, 0)]
    ax.plot(*zip(*front), color=NAVY, lw=1.4)
    ax.plot([0, dx, W + dx, W], [Hh, Hh + dy, Hh + dy, Hh], color=NAVY, lw=1.4)
    ax.plot([W + dx, W + dx, W], [Hh + dy, dy, 0], color=NAVY, lw=1.4)
    kw = dict(color=NAVY, fontsize=9, family='Poppins')
    ax.text(W / 2, -0.32, '2x cm', ha='center', style='italic', **kw)
    ax.text(W + dx / 2 + 0.12, dy / 2 - 0.1, 'x cm', ha='left', style='italic', **kw)
    ax.text(W + dx + 0.1, Hh / 2 + dy, 'y cm', ha='left', style='italic', **kw)
    ax.set_xlim(-0.2, W + dx + 0.9); ax.set_ylim(-0.5, Hh + dy + 0.15); ax.axis('off')
    fig.savefig(os.path.join(HERE, 'assets', 'ch12', 'cuboid.png'), transparent=True, bbox_inches='tight'); plt.close(fig)
cuboid()

# cone.png and bowl.png: Exercise 12.7 Q 13 (an inverted cone) and Q 14 (a hemispherical bowl), with water of height h
import numpy as np
TURQ_L = '#d6f7f3'
def cone():
    fig, ax = plt.subplots(figsize=(2.0, 2.2), dpi=300)
    R, Hh, hw = 1.0, 2.2, 1.3
    t = np.linspace(0, 2 * np.pi, 200)
    rw = R * hw / Hh
    ax.fill([-rw, rw, 0], [hw, hw, 0], color=TURQ_L)
    ax.fill(rw * np.cos(t), hw + 0.15 * rw * np.sin(t), color='#a6e9df')
    ax.plot(R * np.cos(t), Hh + 0.15 * R * np.sin(t), color=NAVY, lw=1.2)
    ax.plot([-R, 0, R], [Hh, 0, Hh], color=NAVY, lw=1.2)
    ax.plot([0, 0], [0, hw], color=NAVY, lw=0.9, ls='--')
    ax.text(0.08, hw / 2, 'h', color=NAVY, fontsize=9, family='Poppins', style='italic')
    ax.set_aspect('equal'); ax.axis('off')
    fig.savefig(os.path.join(HERE, 'assets', 'ch12', 'cone.png'), transparent=True, bbox_inches='tight'); plt.close(fig)
def bowl():
    fig, ax = plt.subplots(figsize=(2.4, 1.6), dpi=300)
    R, hw = 1.4, 0.6
    t = np.linspace(np.pi, 2 * np.pi, 200)
    ax.plot(R * np.cos(t), R + R * np.sin(t), color=NAVY, lw=1.2)
    tt = np.linspace(0, 2 * np.pi, 200); ax.plot(R * np.cos(tt), R + 0.15 * R * np.sin(tt), color=NAVY, lw=1.2)
    rw = np.sqrt(R ** 2 - (R - hw) ** 2); ys = np.linspace(0, hw, 100); xs = np.sqrt(np.maximum(R ** 2 - (R - ys) ** 2, 0))
    ax.fill(np.concatenate([xs, -xs[::-1]]), np.concatenate([ys, ys[::-1]]), color=TURQ_L)
    ax.fill(rw * np.cos(tt), hw + 0.15 * rw * np.sin(tt), color='#a6e9df')
    ax.plot([0, 0], [0, hw], color=NAVY, lw=0.9, ls='--'); ax.text(0.08, hw / 2 - 0.08, 'h', color=NAVY, fontsize=9, family='Poppins', style='italic')
    ax.set_aspect('equal'); ax.axis('off')
    fig.savefig(os.path.join(HERE, 'assets', 'ch12', 'bowl.png'), transparent=True, bbox_inches='tight'); plt.close(fig)
cone(); bowl()

# Exercise 12.10 figures, redrawn from the coursebook diagrams (pp. 315-318)
KW = dict(color=NAVY, fontsize=9, family='Poppins')
def _save(fig, name):
    fig.savefig(os.path.join(HERE, 'assets', 'ch12', name + '.png'), transparent=True, bbox_inches='tight'); plt.close(fig)
def garden():   # Q 2: rectangle, fence on three sides, wall (hatched) on the top side; bottom side x m
    fig, ax = plt.subplots(figsize=(2.6, 1.4), dpi=300)
    ax.plot([0, 0, 3, 3], [1.4, 0, 0, 1.4], color=NAVY, lw=1.3)
    ax.plot([-0.25, 3.25], [1.4, 1.4], color=NAVY, lw=1.3)
    for xx in np.arange(-0.2, 3.25, 0.15): ax.plot([xx, xx + 0.1], [1.4, 1.52], color=NAVY, lw=0.8)
    ax.text(1.5, -0.28, 'x m', ha='center', style='italic', **KW); 
    ax.set_xlim(-0.4, 3.4); ax.set_ylim(-0.45, 1.65); ax.set_aspect('equal'); ax.axis('off'); _save(fig, 'garden')
def sector():   # Q 5: sector of radius r, angle theta
    fig, ax = plt.subplots(figsize=(2.0, 2.2), dpi=300)
    th = 1.0; t = np.linspace(0, th, 100); R = 2.0
    ax.plot([0, R], [0, 0], color=NAVY, lw=1.3); ax.plot([0, R * np.cos(th)], [0, R * np.sin(th)], color=NAVY, lw=1.3)
    ax.plot(R * np.cos(t), R * np.sin(t), color=NAVY, lw=1.3)
    ax.plot(0.45 * np.cos(t), 0.45 * np.sin(t), color=NAVY, lw=0.9)
    ax.text(0.5, 0.17, r'$\theta$', color=NAVY, fontsize=10)
    ax.text(R / 2, -0.25, 'r', ha='center', style='italic', **KW)
    ax.text(R * np.cos(th) / 2 - 0.22, R * np.sin(th) / 2 + 0.05, 'r', ha='center', style='italic', **KW)
    ax.set_aspect('equal'); ax.axis('off'); _save(fig, 'sector')
def window():   # Q 6: rectangle 2r by h with a semicircle of radius r on top
    fig, ax = plt.subplots(figsize=(2.0, 2.3), dpi=300)
    r, hh = 1.0, 1.3; t = np.linspace(0, np.pi, 120)
    ax.plot([-r, -r, r, r], [hh, 0, 0, hh], color=NAVY, lw=1.3); ax.plot([-r, r], [hh, hh], color=NAVY, lw=1.0)
    ax.plot(r * np.cos(t), hh + r * np.sin(t), color=NAVY, lw=1.3)
    ax.plot([0, r * np.cos(.9)], [hh, hh + r * np.sin(.9)], color=NAVY, lw=1.0); ax.plot(0, hh, 'o', color=NAVY, ms=3)
    ax.text(0.12, hh + 0.62, 'r m', style='italic', ha='right', **KW)
    ax.annotate('', (r + 0.2, 0), (r + 0.2, hh), arrowprops=dict(arrowstyle='<->', color=NAVY, lw=0.9))
    ax.text(r + 0.3, hh / 2, 'h m', style='italic', va='center', **KW)
    ax.annotate('', (-r, -0.18), (r, -0.18), arrowprops=dict(arrowstyle='<->', color=NAVY, lw=0.9))
    ax.text(0, -0.42, '2r m', style='italic', ha='center', **KW)
    ax.set_xlim(-1.15, 1.75); ax.set_ylim(-0.5, 2.4); ax.set_aspect('equal'); ax.axis('off'); _save(fig, 'window')
def parab_rect():   # Q 7: y = 4 - x^2 with rectangle ABCD, A and B on the x-axis, base 2p
    fig, ax = plt.subplots(figsize=(2.9, 2.0), dpi=300)
    xs = np.linspace(-2.3, 2.3, 200); ax.plot(xs, 4 - xs ** 2, color=NAVY, lw=1.3)
    ax.annotate('', (2.8, 0), (-2.8, 0), arrowprops=dict(arrowstyle='->', color=NAVY, lw=1.0))
    ax.annotate('', (0, 4.7), (0, -1.0), arrowprops=dict(arrowstyle='->', color=NAVY, lw=1.0))
    p = 1.0; ax.plot([-p, -p, p, p], [0, 4 - p * p, 4 - p * p, 0], color=NAVY, lw=1.0, ls='--')
    ax.text(-p - 0.1, -0.45, 'A', ha='right', style='italic', **KW); ax.text(p + 0.1, -0.45, 'B', style='italic', **KW)
    ax.text(p + 0.12, 4 - p * p + 0.15, 'C', style='italic', **KW); ax.text(-p - 0.12, 4 - p * p + 0.15, 'D', ha='right', style='italic', **KW)
    ax.annotate('', (-p, -0.75), (p, -0.75), arrowprops=dict(arrowstyle='<->', color=NAVY, lw=0.8)); ax.text(0, -1.25, '2p units', ha='center', style='italic', **KW)
    ax.text(2.0, 1.6, 'y = 4 − x²', style='italic', **KW); ax.text(2.85, -0.1, 'x', style='italic', va='center', **KW); ax.text(0.12, 4.6, 'y', style='italic', **KW)
    ax.set_xlim(-2.9, 3.4); ax.set_ylim(-1.5, 4.9); ax.axis('off'); _save(fig, 'parab_rect')
def _ell(ax, cx, cy, a, b, ls='-', half=None):
    t = np.linspace(0, 2 * np.pi, 200) if half is None else (np.linspace(np.pi, 2 * np.pi, 100) if half == 'front' else np.linspace(0, np.pi, 100))
    ax.plot(cx + a * np.cos(t), cy + b * np.sin(t), color=NAVY, lw=1.1, ls=ls)
def hemicyl():   # Q 9: hemisphere of radius r on a cylinder of radius r and height h
    fig, ax = plt.subplots(figsize=(1.7, 2.4), dpi=300)
    r, hh, b = 1.0, 1.8, 0.22; t = np.linspace(0, np.pi, 120)
    ax.plot(r * np.cos(t), hh + r * np.sin(t), color=NAVY, lw=1.2)
    _ell(ax, 0, hh, r, b, '--', 'back'); _ell(ax, 0, hh, r, b, '-', 'front'); _ell(ax, 0, 0, r, b, '--', 'back'); _ell(ax, 0, 0, r, b, '-', 'front')
    ax.plot([-r, -r], [0, hh], color=NAVY, lw=1.2); ax.plot([r, r], [0, hh], color=NAVY, lw=1.2)
    ax.annotate('', (0, 0), (r, 0), arrowprops=dict(arrowstyle='<->', color=NAVY, lw=0.8)); ax.text(r / 2, 0.06, 'r', ha='center', style='italic', **KW)
    ax.annotate('', (r + 0.2, 0), (r + 0.2, hh), arrowprops=dict(arrowstyle='<->', color=NAVY, lw=0.8)); ax.text(r + 0.3, hh / 2, 'h', style='italic', va='center', **KW)
    ax.set_xlim(-1.1, 1.6); ax.set_ylim(-0.35, 2.9); ax.set_aspect('equal'); ax.axis('off'); _save(fig, 'hemicyl')
def cyl_sphere():   # Q 11: cylinder of radius r, height 2h inside a sphere of radius 5
    fig, ax = plt.subplots(figsize=(2.2, 2.2), dpi=300)
    R = 5.0; hh = 3.0; r = 4.0; b = 0.9; t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(R * np.cos(t), R * np.sin(t), color=NAVY, lw=1.2)
    _ell(ax, 0, hh, r, b); _ell(ax, 0, -hh, r, b, '--', 'back'); _ell(ax, 0, -hh, r, b, '-', 'front')
    ax.plot([-r, -r], [-hh, hh], color=NAVY, lw=1.2); ax.plot([r, r], [-hh, hh], color=NAVY, lw=1.2)
    ax.plot([0, r], [hh, hh], color=NAVY, lw=0.9); ax.plot(0, hh, 'o', color=NAVY, ms=3); ax.text(r / 2, hh + 0.25, 'r', ha='center', style='italic', **KW)
    ax.plot([0, r], [0, hh], color=NAVY, lw=0.9); ax.plot(0, 0, 'o', color=NAVY, ms=3); ax.text(2.3, 1.0, '5', **KW)
    ax.annotate('', (5.7, -hh), (5.7, hh), arrowprops=dict(arrowstyle='<->', color=NAVY, lw=0.8)); ax.text(5.95, 0, '2h', style='italic', va='center', **KW)
    ax.set_xlim(-5.2, 7.2); ax.set_ylim(-5.2, 5.2)
    ax.set_aspect('equal'); ax.axis('off'); _save(fig, 'cyl_sphere')
def cone_cyl():   # Q 12: hollow cone, base radius 12, height 24, with a cylinder of radius r standing on its base
    fig, ax = plt.subplots(figsize=(2.4, 2.3), dpi=300)
    R, H, r = 12.0, 24.0, 8.0; hc = 2 * (12 - r); b = 2.2
    ax.plot([-R, 0, R], [0, H, 0], color=NAVY, lw=1.2); _ell(ax, 0, 0, R, b)
    _ell(ax, 0, hc, r, b * r / R); _ell(ax, 0, 0, r, b * r / R, '--', 'back'); _ell(ax, 0, 0, r, b * r / R, '-', 'front')
    ax.plot([-r, -r], [0, hc], color=NAVY, lw=1.1); ax.plot([r, r], [0, hc], color=NAVY, lw=1.1)
    ax.plot([0, 0], [0, H], color=NAVY, lw=0.8, ls='--'); ax.plot([0, r], [0, 0], color=NAVY, lw=0.8, ls='--'); ax.plot(0, 0, 'o', color=NAVY, ms=3)
    ax.text(r / 2, -1.0, 'r', ha='center', va='center', style='italic', **KW)
    ax.annotate('', (R + 2, 0), (R + 2, H), arrowprops=dict(arrowstyle='<->', color=NAVY, lw=0.8)); ax.text(R + 2.6, H * .6, '24 cm', va='center', **KW)
    ax.annotate('', (0, -b - 1.6), (R, -b - 1.6), arrowprops=dict(arrowstyle='<->', color=NAVY, lw=0.8)); ax.text(R / 2, -b - 4.2, '12 cm', ha='center', **KW)
    ax.set_xlim(-12.5, 21); ax.set_ylim(-7.5, 25); ax.set_aspect('equal'); ax.axis('off'); _save(fig, 'cone_cyl')
def cone_sphere():   # Q 13: cone of base radius r and height h inside a sphere of radius 10
    fig, ax = plt.subplots(figsize=(2.2, 2.2), dpi=300)
    R = 10.0; hh = 15.0; r = np.sqrt(20 * hh - hh * hh); yb = R - hh; b = 1.8; t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(R * np.cos(t), R * np.sin(t), color=NAVY, lw=1.2)
    ax.plot([-r, 0, r], [yb, R, yb], color=NAVY, lw=1.2); _ell(ax, 0, yb, r, b)
    ax.plot([0, 0], [yb, R], color=NAVY, lw=0.8, ls='--'); ax.plot([0, r], [yb, yb], color=NAVY, lw=0.8, ls='--'); ax.plot(0, yb, 'o', color=NAVY, ms=3)
    ax.plot([0, 0.9, 0.9], [yb + 0.9, yb + 0.9, yb], color=NAVY, lw=0.7)
    ax.text(-0.5, yb + hh * .6, 'h', ha='right', style='italic', **KW); ax.text(r / 2 + 0.5, yb - 1.3, 'r', ha='center', style='italic', **KW)
    ax.set_aspect('equal'); ax.axis('off'); _save(fig, 'cone_sphere')
garden(); sector(); window(); parab_rect(); hemicyl(); cyl_sphere(); cone_cyl(); cone_sphere()
