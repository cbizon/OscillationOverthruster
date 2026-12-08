"""Own CPU of the restarted second Gamma 4.6 cycles (L0015, E0288 -> E0291).

On --resume the engine carries the step's CPU on from summary.json
(referee/long_contact.py: cpu_before = previous["cpu_seconds"]), so a step
whose unfinished cycle was lost still counts the lost attempt. The restarted
cycle's own CPU is the step CPU now minus the step CPU in the summary the
restart resumed from (the offset). Each offset is read from the summary file
the earlier evidence cites, and its checksum is checked against that evidence.

Cross-check: the offset is also estimated as (step CPU in the first
continuation's last summary) minus (that summary's write time minus the job's
start), with 1 CPU per job; the two agree to within the job start-up time.

usage: uv run python tools/l0015_rerun_cost.py OUT.json SNAPSHOT_CHECK.json
"""
import datetime, hashlib, json, sys

LIMIT_H = 300.0  # E0288 (i): falsified for a loop if a restarted cycle passes this unfinished

# f*: (summary the restart resumed from, evidence that cites it, first
#      continuation job record, its last summary state at cancel)
OFFSETS = {
    0.44: ("/Users/bizon/Projects/experiments/sequel-data/mirror/E0185/hatteras-166869/out/loop/step-084-g4.6/summary.json",
           "evidence/E0185/progress-20261207.json", "evidence/E0288/hatteras-168460.json", "hatteras-168460"),
    0.5: ("/Users/bizon/Projects/experiments/sequel-data/mirror/E0185/hatteras-166879/out/loop/step-084-g4.6/summary.json",
          "evidence/E0185/progress-20261207.json", "evidence/E0288/hatteras-168461.json", "hatteras-168461"),
    0.38: ("/Users/bizon/Projects/experiments/sequel-data/mirror/E0185/hatteras-166884/out/loop/step-084-g4.6/summary.json",
           "evidence/E0185/limit-20261207.json", "evidence/E0288/hatteras-168526.json", "hatteras-168526"),
}
AT_CANCEL = "evidence/E0291/at-cancel-20261207.json"


def ts(s):
    return datetime.datetime.strptime(s[:16], "%Y-%m-%dT%H:%M").replace(tzinfo=datetime.timezone.utc)


def hms(s):
    d, _, rest = s.partition("-") if "-" in s else ("0", "", s)
    h, m, sec = (int(x) for x in rest.split(":"))
    return int(d) * 86400 + h * 3600 + m * 60 + sec


def main():
    out, check = sys.argv[1], json.load(open(sys.argv[2]))
    cancel = json.load(open(AT_CANCEL))["jobs"]
    rows = []
    for L in check["loops"]:
        f = L["f_star"]
        if f not in OFFSETS:
            continue
        path, cited_in, job_rec, job_key = OFFSETS[f]
        b = open(path, "rb").read()
        sha = hashlib.sha256(b).hexdigest()
        cited = sha in open(cited_in).read()
        offset_h = json.loads(b)["cpu_seconds"] / 3600
        jr = json.load(open(job_rec))
        start = ts(jr["ended_at"]) - datetime.timedelta(seconds=hms(jr["elapsed"]))
        lat = cancel[job_key]["latest"]
        ran_h = (ts(lat["summary_mtime_utc"]) - start).total_seconds() / 3600
        own = L["cpu_h_now"] - offset_h
        rows.append({
            "f_star": f, "job": L["job"], "step": L["step_now"],
            "cycles_completed": L["cycles_now"], "outcome": L["outcome_now"],
            "step_cpu_h_now": L["cpu_h_now"], "summary_now": L["summary_now"],
            "offset_h": round(offset_h, 3),
            "offset_from": {"path": path, "bytes": len(b), "sha256": sha,
                            "cited_in": cited_in, "checksum_matches_citation": cited},
            "offset_crosscheck_h": round(lat["cpu_hours"] - ran_h, 2),
            "offset_crosscheck_how": f"{job_key} step CPU {lat['cpu_hours']} h at its summary write {lat['summary_mtime_utc']} minus {ran_h:.2f} h since its start {start:%Y-%m-%dT%H:%M:%SZ} ({job_rec}, {AT_CANCEL})",
            "restarted_cycle_own_cpu_h": round(own, 2),
            "saves_inside_cycle": L["saves_inside_cycle_now"],
            "slow_stretches": L["slow_stretches_now"],
            "headroom_to_300h_limit_h": round(LIMIT_H - own, 1),
        })
    json.dump({"experiment_id": "E0291",
               "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
               "what": "own CPU of the restarted second Gamma 4.6 cycles at f* 0.38, 0.44, 0.50 = step CPU now minus the step CPU of the summary the restart resumed from (engine carries CPU from summary.json on --resume)",
               "from_check": sys.argv[2], "rows": rows}, open(out, "w"), indent=1)
    for r in rows:
        print(r["f_star"], r["step_cpu_h_now"], r["offset_h"], r["offset_crosscheck_h"],
              r["restarted_cycle_own_cpu_h"], r["saves_inside_cycle"], r["offset_from"]["checksum_matches_citation"])


main()
