"""Compare two grapenuts long-contact output folders bitwise (audit rows, quantities, fields, final checkpoint, summary).

usage: python tools/l0029_resume_compare.py RUN_A RUN_B   (E0286)
"""
import json, sys, numpy as np
a, b = sys.argv[1], sys.argv[2]
out = {}
out["audit_equal"] = json.load(open(a+"/audit.json")) == json.load(open(b+"/audit.json"))
for f in ("quantities.npz", "fields.npz", "checkpoint.npz"):
    x, y = np.load(a+"/"+f), np.load(b+"/"+f)
    keys = sorted(set(x.files) & set(y.files))
    diff = [k for k in keys if not (x[k].shape == y[k].shape and np.array_equal(x[k], y[k]))]
    out[f] = {"keys_compared": len(keys), "keys_differing": diff,
              "only_in_one": sorted(set(x.files) ^ set(y.files))}
sa, sb = json.load(open(a+"/summary.json")), json.load(open(b+"/summary.json"))
out["summary_fields_differing"] = sorted(k for k in sa if k not in ("wall_seconds","cpu_seconds","engine") and sa.get(k) != sb.get(k))
print(json.dumps(out))
