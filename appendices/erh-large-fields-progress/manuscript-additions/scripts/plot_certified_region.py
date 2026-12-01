#!/usr/bin/env python3
"""Draw the certified region and rational zero brackets; not a proof checker.

The plotted bounds come from the executed exact certificate. Conversion to
floating point is solely for drawing. Markers represent interval midpoints,
not approximations asserted to equal the zero ordinates.
"""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path,
                        default=root / "certificates/zero_brackets.json")
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text())
    rows = certificate["zero_brackets"]
    intervals = [(r["character_exponent"],
                  *map(Fraction, r["open_height_interval"])) for r in rows]
    assert len(intervals) == 8
    assert all(Fraction(1, 5) < lo < hi < Fraction(1, 2)
               for _, lo, hi in intervals)
    assert all(a[2] <= b[1] for a, b in zip(intervals, intervals[1:]))
    plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42,
                         "font.family": "DejaVu Sans",
                         "axes.spines.top": False,
                         "axes.spines.right": False})
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.1, 3.7),
                                gridspec_kw={"width_ratios": [1.06, 1]})
    blue, green, red = "#e6eef8", "#d8eee2", "#a53034"
    ax.set_facecolor("#f5f5f5")
    ax.add_patch(Rectangle((0, -.5), 1, 1, facecolor=blue, edgecolor="#6789b0"))
    ax.add_patch(Rectangle((0, -.2), 1, .4, facecolor=green, edgecolor="none"))
    ax.axvline(.5, color="#596775", linewidth=1, linestyle="--")
    for _, lo, hi in intervals:
        for sign in [-1, 1]:
            ax.plot([.5, .5], [sign * float(lo), sign * float(hi)],
                    color=red, linewidth=3.3, solid_capstyle="butt")
    ax.text(.5, .03, "No zeros", ha="center", va="center", weight="bold")
    ax.text(.5, -.05, r"$|\mathrm{Im}\,s|\leq 1/5$", ha="center", va="center")
    ax.set(xlim=(-.025, 1.025), ylim=(-.555, .555),
           xticks=[0, .5, 1], yticks=[-.5, -.2, 0, .2, .5],
           xlabel=r"$\mathrm{Re}\,s$", ylabel=r"$\mathrm{Im}\,s$")
    ax.set_title("Certified part of $0<\\mathrm{Re}\\,s<1$\nAll zeros lie on the critical line", fontsize=9.5)
    for i, (j, lo, hi) in enumerate(intervals):
        bx.plot([float(lo), float(hi)], [i, i], color=red, linewidth=2)
        bx.scatter([float(lo), float(hi)], [i, i], s=22,
                   facecolors="white", edgecolors=red, linewidths=1.1, zorder=3)
    bx.set(xlim=(.242, .458), ylim=(-.65, 7.65),
           yticks=range(8), yticklabels=[f"j = {j}" for j, _, _ in intervals],
           xticks=[.25, .30, .35, .40, .45],
           xlabel="Positive zero height (open intervals)")
    bx.invert_yaxis()
    bx.grid(axis="x", color="#d8dce0", linewidth=.6)
    bx.set_axisbelow(True)
    bx.set_title("Eight disjoint certified brackets\nsimple in E; double in H", fontsize=9.5)
    fig.tight_layout(w_pad=2.5)
    dest = root / "figures"
    dest.mkdir(exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(dest / f"certified-region.{ext}", dpi=220,
                    bbox_inches="tight", facecolor="white")
    print(dest / "certified-region.pdf")


if __name__ == "__main__":
    main()
