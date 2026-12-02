"""L0020: grapenuts at 60,000 spheres against the spread of sequel's engine seeds.

Gamma 6, f* 0.84 (N 60000, L 100, depth 5.42). Every run, engine and grapenuts,
is measured with bulk.py measure over the same cycles (20 to 120 and 60 to 120,
period 2), so method and baseline share their comparison window. For each bulk
quantity the engine seeds give a mean and a seed-to-seed standard deviation;
each grapenuts run is placed against them (difference / seed SD), and its
setting's mean over seeds likewise, and an ordinary two-sample t-test
(pooled variance) of the setting's seeds against the engine seeds is given. Each engine seed is also judged with the
referee's rule (bulk.py judge) against the seed-1 10-block baseline (blocks as
long as the window, from its first cycle), to show
whether the engine itself passes seed to seed.

    uv run --frozen python tools/tune_spread_60k.py --out evidence/E0212-spread.json
"""

import argparse
import json
import math
import statistics as st
from pathlib import Path

from tune_judge import fetch, file_record, load_bulk

ENGINE = {1: "A0706", 2: "A0798", 4: "A0796"}
GRAPENUTS = {
    "1e8/20": {1: "A0663", 2: "A0813", 3: "A0816"},
    "1e10/20": {1: "A0801", 2: "A0800", 3: "A0802"},
    "1e10/320": {1: "A0779"},
}
WINDOWS = [(20, 100), (60, 60)]


def t_two_sided_p(t, df, n=4000):
    """Two-sided p-value of Student's t with df degrees of freedom (Simpson's rule on the density)."""
    t = abs(t)
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
    h = t / n
    area = f(0) + f(t) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    return max(0.0, 1 - 2 * area * h / 3)


def two_sample_t(a, b):
    """Ordinary two-sample t-test (pooled variance), grapenuts seeds a against engine seeds b."""
    na, nb = len(a), len(b)
    if na < 2 or nb < 2:
        return None
    sp2 = ((na - 1) * st.variance(a) + (nb - 1) * st.variance(b)) / (na + nb - 2)
    t = (st.mean(a) - st.mean(b)) / math.sqrt(sp2 * (1 / na + 1 / nb))
    df = na + nb - 2
    return dict(t=t, df=df, p_two_sided=t_two_sided_p(t, df))


def parse_pairs(items):
    out = {}
    for it in items:
        seed, art = it.split("=")
        out[int(seed)] = art
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", nargs="*", help="seed=artifact pairs, replacing the defaults")
    ap.add_argument("--grapenuts", action="append", default=[],
                    help="setting:seed=artifact,seed=artifact (adds or replaces a setting)")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    engine = parse_pairs(args.engine) if args.engine else dict(ENGINE)
    gn = {k: dict(v) for k, v in GRAPENUTS.items()}
    for g in args.grapenuts:
        name, pairs = g.split(":")
        gn[name] = parse_pairs(pairs.split(","))
    bulk = load_bulk()
    paths = {a: fetch(a, "out/run") for a in list(engine.values()) + [a for s in gn.values() for a in s.values()]}
    out = dict(tool="tools/tune_spread_60k.py",
               condition=dict(dim=3, gamma=6.0, f_star=0.84, N=60000, L=100, depth=5.42),
               engine_seeds=engine, grapenuts=gn, inputs=[file_record(p) for p in paths.values()], windows=[])
    for start, cycles in WINDOWS:
        full = {a: bulk.measure(paths[a], start, cycles, 2) for a in paths}
        meas = {a: m["quantities"] for a, m in full.items()}
        base = bulk.baseline(paths[engine[1]], start, cycles, 10, 2)
        qs = list(meas[engine[1]].keys())
        w = dict(from_cycle=start, cycles=cycles, quantities={}, engine_seed_judged={})
        for s, a in engine.items():
            if s == 1:
                continue
            v = bulk.judge(base, full[a])
            w["engine_seed_judged"][s] = dict(passes=all(x["passes"] for x in v.values()),
                                              sigmas={k: x["sigmas"] for k, x in v.items()})
        for q in qs:
            em = {s: meas[a][q]["mean"] for s, a in engine.items()}
            mu, sd = st.mean(em.values()), st.stdev(em.values())
            row = dict(engine_seed_means=em, engine_mean=mu, engine_seed_sd=sd,
                       engine_seed_sd_percent=100 * sd / abs(mu), settings={})
            for name, seeds in gn.items():
                gm = {s: meas[a][q]["mean"] for s, a in seeds.items()}
                m = st.mean(gm.values())
                row["settings"][name] = dict(
                    seed_means=gm, mean=m, diff_percent=100 * (m - mu) / abs(mu),
                    seed_sds_from_engine={s: (v - mu) / sd for s, v in gm.items()},
                    mean_sds_from_engine=(m - mu) / sd,
                    seed_sd=st.stdev(gm.values()) if len(gm) > 1 else None,
                    t_test=two_sample_t(list(gm.values()), list(em.values())))
            w["quantities"][q] = row
        out["windows"].append(w)
    args.out.write_text(json.dumps(out, indent=1, default=float) + "\n")
    for w in out["windows"]:
        print("window", w["from_cycle"], w["cycles"], "engine seeds judged:",
              {s: v["passes"] for s, v in w["engine_seed_judged"].items()})
        for q, r in w["quantities"].items():
            print(f"  {q:15s} engine {r['engine_mean']:.6g} sd {r['engine_seed_sd_percent']:.3f}%  " +
                  "  ".join(f"{n}: {v['diff_percent']:+.3f}% ({v['mean_sds_from_engine']:+.1f} sd" +
                            (f", p {v['t_test']['p_two_sided']:.3f})" if v["t_test"] else ")")
                            for n, v in r["settings"].items()))


if __name__ == "__main__":
    main()
