"""Split the 93-94 contact gap change in seed 1's last stack span (evidence/E0195/s1_trace.json)
into: change inside each piece of motion (gap_end - gap0), change at joins between pieces
(next gap0 - this gap_end), and the change the contact's own gap velocity g1 and acceleration g2
predict (g1*h + g2*h^2/2). Writes evidence/E0195/s1_drift_decomposition.json."""
import json, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'evidence/E0195/s1_trace.json'
out = sys.argv[2] if len(sys.argv) > 2 else 'evidence/E0195/s1_drift_decomposition.json'
d = json.load(open(src))
rows = []
for x in d['spans']:
    s = [q for q in x['segs'] if q['contact']]
    if not s:
        continue
    rows.append(dict(
        t0=x['t0'], t_end=x['t_end'], end_kind=x['end_kind'], pieces=len(s),
        gap_start=s[0]['gap0'], gap_end=s[-1]['gap_end'],
        change_inside_pieces=sum(q['gap_end'] - q['gap0'] for q in s),
        change_at_joins=sum(s[i + 1]['gap0'] - s[i]['gap_end'] for i in range(len(s) - 1)),
        change_predicted_by_contact_equations=sum(q['g1'] * q['hk'] + 0.5 * q['g2'] * q['hk'] ** 2 for q in s),
        largest_change_in_one_piece=max(abs(q['gap_end'] - q['gap0']) for q in s),
        largest_change_at_one_join=max([abs(s[i + 1]['gap0'] - s[i]['gap_end']) for i in range(len(s) - 1)] or [0.0]),
        deepest_gap=min(q['min_gap'] for q in s)))
json.dump(dict(source=src, pair=d['pair'], stop=d['stop'], spans=rows), open(out, 'w'), indent=1)
