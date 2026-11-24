"""Plot the road network graph from 02_compute_detours.py.
Run: python scripts/detours/04_graph_plot.py [--bbox xmin ymin xmax ymax] [--show]"""

import argparse
import importlib.util
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

DIR = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("detours", DIR / "02_compute_detours.py")
detours = importlib.util.module_from_spec(spec)
spec.loader.exec_module(detours)

ap = argparse.ArgumentParser()
ap.add_argument("--bbox", type=float, nargs=4, help="zoom: xmin ymin xmax ymax (UTM 33N)")
ap.add_argument("--show", action="store_true", help="open interactive window, print bbox of the view on close")
args = ap.parse_args()

def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(DIR / "data" / f"{name}.{ext}", dpi=600, bbox_inches="tight")
    print(f"Saved data/{name}.pdf/.png")

graf, _ = detours.build_graph()
xy = graf.coords
groups = {"Hovedveg (E, R, F)": ([], "tab:red", 0.8),
          "Kommunal veg": ([], "tab:gray", 0.4),
          "Ferje": ([], "tab:blue", 0.8)}
for e, (a, b) in enumerate(graf.edge_endpoints):
    key = "Ferje" if graf.edge_ferry[e] else "Hovedveg (E, R, F)" if graf.edge_main_road[e] else "Kommunal veg"
    groups[key][0].append((xy[a], xy[b]))

fig, ax = plt.subplots(figsize=(10, 10))
for label, (lines, color, lw) in groups.items():
    ax.add_collection(LineCollection(lines, colors=color, linewidths=lw, label=label))
ax.scatter(*zip(*xy), s=0.3, c="black", label="Noder")
ax.autoscale()
if args.bbox:
    ax.set_xlim(args.bbox[0], args.bbox[2]); ax.set_ylim(args.bbox[1], args.bbox[3])
ax.set_aspect("equal"); ax.set_axis_off(); ax.legend(loc="lower right", markerscale=10)
if args.show:
    plt.show()
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    print(f"python scripts/detours/04_graph_plot.py --bbox {x0:.0f} {y0:.0f} {x1:.0f} {y1:.0f}")
    raise SystemExit
save(fig, "graf_utsnitt" if args.bbox else "graf")
