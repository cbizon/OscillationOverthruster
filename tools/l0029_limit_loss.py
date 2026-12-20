"""Work lost at a job's time limit: time from each loop's newest save to the job's end.

usage: python3 tools/l0029_limit_loss.py SAVE_SNAPSHOT.json OUT.json [ENDED_ON YYYY-MM-DD]

Jobs with no record yet (still running) are skipped; with ENDED_ON, only jobs whose end falls on that day count.

SAVE_SNAPSHOT.json is a `tools/l0029_save_snapshot.py` output taken after the
jobs ended; the job's end comes from its record evidence/<exp>/hatteras-<job>.json
(`submitted_at` + `elapsed`; `ended_at` is when the record was written, minutes later).  The jobs run on one core, so wall hours lost ~ CPU hours lost.
The save time is the newest step summary's file time in the mirror (the summary
is rewritten at every save), so this is the loss the next continuation repeats.
"""
import datetime as dt
import json
import sys


def t(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def main(snap_path, out_path, ended_on=None):
    snap = json.load(open(snap_path))
    out = []
    for r in snap["rows"]:
        exp, job = r["job"].split("/")
        try:
            rec = json.load(open(f"evidence/{exp}/{job}.json"))
        except FileNotFoundError:
            continue
        d, hms = rec["elapsed"].split("-") if "-" in rec["elapsed"] else ("0", rec["elapsed"])
        h, m, sec = map(int, hms.split(":"))
        end = t(rec["submitted_at"]) + dt.timedelta(days=int(d), hours=h, minutes=m, seconds=sec)
        if ended_on and end.strftime("%Y-%m-%d") != ended_on:
            continue
        lost = (end - t(r["summary_mtime_utc"])).total_seconds() / 3600
        out.append({"f_star": r["f_star"], "job": r["job"], "state": rec["state"],
                    "gamma": r["gamma"], "cycles_completed": r["cycles_completed"],
                    "newest_save_utc": r["summary_mtime_utc"], "job_end_utc": end.strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "hours_lost": round(lost, 2)})
        print(r["f_star"], r["gamma"], r["summary_mtime_utc"], end, round(lost, 2))
    tot = round(sum(o["hours_lost"] for o in out), 1)
    json.dump({"source": snap_path, "total_hours_lost": tot, "rows": out}, open(out_path, "w"), indent=1)
    print("total", tot, "wrote", out_path)


if __name__ == "__main__":
    main(*sys.argv[1:4])
