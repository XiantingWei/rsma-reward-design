"""Render the README figure from data/ using Matplotlib."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from statistics import mean
root = Path(__file__).resolve().parent
def load(name):
    with (root / "data" / name).open(encoding="utf8") as file:
        return list(csv.DictReader(file))
plt.rcParams.update({"font.size": 11, "text.color":"#18324c", "axes.labelcolor":"#18324c",
                     "axes.spines.right":False,"axes.spines.top":False, "axes.edgecolor":"#bbc9d5"})
fig, axes = plt.subplots(1, 2, figsize=(11, 3.9), layout="constrained")
for ax in axes:
    ax.grid(axis="y",color="#e5ebef")
    ax.set_axisbelow(True)
rows = load("training.csv")
for label, name, color in [("D0","Original","#758596"),("D1","Initial","#2776bf"),("D2","Refined","#c85022")]:
    sample = [r for r in rows if r["design"] == label]
    for ax, key in zip(axes, ("sum_rate", "joint_pct")):
        ax.plot([int(r["step"]) for r in sample],[float(r[key]) for r in sample],
                color=color, label=label+"  "+name, lw=2)
axes[0].set_title("Sum rate (bit/s/Hz)",loc="left",weight="bold")
axes[1].set_title("Joint violation rate (%)",loc="left",weight="bold")
for ax in axes:
    ax.set_xlabel("Training step")
axes[0].legend(frameon=False,loc="lower right")
fig.savefig(root / "results.png", dpi=165)
