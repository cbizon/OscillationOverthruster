"""L0020: energy bookkeeping of grapenuts' spring contacts in every 60,000-sphere run.

For each completed grapenuts run at 60,000 spheres listed in the given results files (written by
tools/tune_collect.py / tune_collect_jobs.py), reads the run's summary.json 'soft' block and records:
spring contacts closed, how many ended with a net energy gain (and their share), the summed gain,
the net work of all contacts (negative = loss), the gain as a fraction of that loss, the largest gain
relative to the energy put into a contact, and grapenuts' count of instant collisions that gained
energy beyond round-off ('energy_gains'). Also 'friction_gain': the sum, over every single kick, of
sliding-friction work where it was positive (energy added), as a fraction of the contacts' net loss;
and the contacts whose sideways (tangential) work alone ended with a gain, with their summed gain.

    uv run --frozen python tools/tune_soft_energy_60k.py evidence/E0213-results.json \
        evidence/L0020-collect-2026-12-03.json evidence/E0229-results.json \
        --out evidence/L0020-soft-energy-60k-2026-12-04.json
"""

import argparse
import hashlib
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows = []
    for f in a.results:
        for r in json.loads(Path(f).read_text())["runs"]:
            if r["code"] != "grapenuts" or r["outcome"] != "completed":
                continue
            p = Path(r["source"]["path"])
            raw = p.read_bytes()
            d = json.loads(raw)
            if d["particle_count"] != 60000:   # older results files have no particle_count; the summary does
                continue
            s = d["soft"]
            loss = -s["contact_work_sum"]
            rows.append(dict(
                job=r["job"], experiment=r["experiment"], stiffness=r["stiffness"], kicks=r["kicks"],
                gamma=d["gamma"], f_star=d["f_star"], seed=r["seed"],
                energy_gaining_collisions=d["energy_gains"],
                contacts_closed=s["contacts_closed"], contacts_gained=s["contacts_gained"],
                share_gained=s["contacts_gained"] / s["contacts_closed"],
                gain_sum=s["contact_gain_sum"], net_contact_loss=loss,
                gain_over_loss=s["contact_gain_sum"] / loss,
                max_gain_relative_to_input=s["contact_max_gain_rel"],
                friction_kick_gain=s["friction_gain"],
                friction_kick_gain_over_loss=s["friction_gain"] / loss,
                contacts_tangential_gained=s["contacts_tangential_gained"],
                share_tangential_gained=s["contacts_tangential_gained"] / s["contacts_closed"],
                tangential_gain_over_loss=s["contact_tangential_gain_sum"] / loss,
                source=dict(path=str(p), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())))
            print(f"{r['job']} {r['stiffness']:.0e}/{r['kicks']:g} G{r['gamma']:g} s{r['seed']}: "
                  f"{rows[-1]['share_gained']:.4%} gained, gain/loss {rows[-1]['gain_over_loss']:.2e}, "
                  f"friction kicks {rows[-1]['friction_kick_gain_over_loss']:.2%}, collisions gaining {d['energy_gains']}")
    rows.sort(key=lambda x: (x["stiffness"], x["kicks"], x["gamma"], x["seed"]))
    Path(a.out).write_text(json.dumps(dict(tool="tools/tune_soft_energy_60k.py " + " ".join(a.results),
                                           runs=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
