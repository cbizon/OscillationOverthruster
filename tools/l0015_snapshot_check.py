"""E0291 check: did each continued nudge loop carry on from its save, and do
steps completed after the switch keep height snapshots?

usage: uv run python tools/l0015_snapshot_check.py OUT RESUME_CHECK MIRROR_DIR
"""
import datetime, hashlib, json, pathlib, sys

out, prev, mirror = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
prev = json.load(open(prev))
def ref(p):
    b = p.read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
def idx(name):
    return int(name.split("-")[1])
loops = []
for L in prev["loops"]:
    loop = mirror / f"hatteras-{L['new_job']}" / "out" / "loop"
    steps = sorted(p for p in loop.glob("step-*") if p.is_dir())
    cancel_idx = idx(L["step_at_cancel"])
    after = []
    for s in steps:
        if idx(s.name) < cancel_idx or not (s / "counters.json").exists():
            continue
        c = json.load(open(s / "counters.json"))
        sm = json.load(open(s / "summary.json"))
        fr = c.get("field_recorder") or {}
        after.append({
            "step": s.name,
            "outcome": sm.get("outcome"),
            "cycles_completed": sm.get("cycles_completed"),
            "part_way_at_switch": idx(s.name) == cancel_idx,
            "cycles_after_switch": (sm.get("cycles_completed") - L["cycles_at_cancel"]) if idx(s.name) == cancel_idx else sm.get("cycles_completed"),
            "fields_kept": fr.get("fields_kept"),
            "kept_frames": fr.get("kept_frames"),
            "counters": ref(s / "counters.json"),
        })
    cur = steps[-1]
    sm = json.load(open(cur / "summary.json"))
    same_step = cur.name == L["step_at_cancel"]
    cpu_h = sm["cpu_seconds"] / 3600
    saves = sm.get("checkpoints_inside_cycle")
    resumed = (not same_step) or (cpu_h > L["cpu_h_at_cancel"] and sm["cycles_completed"] >= L["cycles_at_cancel"])
    loops.append({
        "f_star": L["f_star"], "job": L["new_job"], "artifact_resumed_from": L["artifact"],
        "step_at_cancel": L["step_at_cancel"], "cycles_at_cancel": L["cycles_at_cancel"],
        "cpu_h_at_cancel": L["cpu_h_at_cancel"], "saves_inside_cycle_at_cancel": L["saves_inside_cycle_at_cancel"],
        "step_now": cur.name, "outcome_now": sm.get("outcome"), "cycles_now": sm["cycles_completed"],
        "cpu_h_now": round(cpu_h, 3), "saves_inside_cycle_now": saves,
        "slow_stretches_now": len(sm.get("slow_episodes") or []),
        "resume_confirmed": bool(resumed),
        "steps_completed_since_switch": after,
        "all_completed_since_switch_keep_snapshots": all((a["fields_kept"] or 0) > 0 and a["kept_frames"] == [0, 8, 16, 24] for a in after) if after else None,
        "summary_now": ref(cur / "summary.json"),
    })
json.dump({"experiment_id": "E0291",
           "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
           "what": "each E0291 continuation from the mirror: carried on from its save (CPU/cycles beyond the cancel state), and height snapshots kept (field_recorder.fields_kept > 0, kept_frames [0,8,16,24]) in every step completed since the switch",
           "loops": loops}, open(out, "w"), indent=1)
for l in loops:
    print(l["f_star"], l["step_now"], l["cycles_now"], l["cpu_h_now"], l["saves_inside_cycle_now"], l["resume_confirmed"],
          len(l["steps_completed_since_switch"]), l["all_completed_since_switch_keep_snapshots"],
          [(a["step"], a["fields_kept"], a["cycles_after_switch"]) for a in l["steps_completed_since_switch"]][:3])
