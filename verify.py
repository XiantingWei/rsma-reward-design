"""Check the reported summary statistics from the archived CSV files."""
import csv
from pathlib import Path
from statistics import mean, stdev

DATA = Path(__file__).resolve().parent / "data"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


power = {(r["dbm_per_rb"], r["design"]): r for r in rows("power.csv")}
for dbm in ("47", "50", "53"):
    base, refined = (power[dbm, d] for d in ("D0", "D2"))
    gain = 100 * (float(refined["sum_rate"]) / float(base["sum_rate"]) - 1)
    sic = float(base["sic_pct"]) - float(refined["sic_pct"])
    qos = float(base["qos_pct"]) - float(refined["qos_pct"])
    print(f"{dbm} dBm/RB: D2 vs D0 rate {gain:+.3f}%, QoS drop {qos:.3f} pp, SIC drop {sic:.3f} pp")
    if dbm == "50":
        assert (round(gain, 2), round(qos, 3), round(sic, 3)) == (4.17, 5.66, 27.62)

new = rows("new_seeds.csv")
stats = {}
for label in ("D0", "D1", "D2", "D3"):
    group = [r for r in new if r["design"] == label]
    assert len(group) == 5 and {int(r["seed"]) for r in group} == {194, 430, 545, 629, 920}
    rate, joint = (mean(float(r[key]) for r in group) for key in ("sum_rate", "joint_pct"))
    stats[label] = rate, joint
    print(f"{label}: rate {rate:.4f} bit/s/Hz, joint violations {joint:.3f}%")
assert round(100 * (stats["D2"][0]/stats["D0"][0]-1), 2) == 1.82
assert round(stats["D0"][1]-stats["D2"][1], 3) == 24.515
print("Checks passed.")
