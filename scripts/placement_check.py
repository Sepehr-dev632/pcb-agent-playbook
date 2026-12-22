#!/usr/bin/env python3
"""Check a placement file for clear zones around ICs, exact rows and equal pitch.

usage: placement_check.py placement.json      exit 0 = clean, 1 = findings, 2 = nothing measured

All boxes are [x0, y0, x1, y1] in mm, in board coordinates, as exported by the CAD:
{"rules": {"clear": 1.0, "clear_bypass": 0.8},
 "parts": {"IC1": {"side": "top", "ic": true, "bypass": ["CA"], "pads": [[...], ...], "body": [...]},
           "CA":  {"side": "top", "pads": [[...], [...]], "body": [...]}}}
"""
import itertools, json, math, sys

DEFAULT = {"clear": 1.0, "clear_bypass": 0.8,   # pad edge to pad edge, IC to other parts
           "row_gap": 2.2,                      # parts closer than this are neighbours in a row
           "exact": 0.01, "near": 1.0,          # off line between these two = "almost in line"
           "many_pads": 5}                      # a part with this many pads should be marked as IC


def hull(boxes):
    return [min(b[0] for b in boxes), min(b[1] for b in boxes),
            max(b[2] for b in boxes), max(b[3] for b in boxes)]


def gap(a, b):
    return math.hypot(max(0, a[0] - b[2], b[0] - a[2]), max(0, a[1] - b[3], b[1] - a[3]))


def check(data):
    r, parts, out = {**DEFAULT, **data.get("rules", {})}, data["parts"], []
    measured = {"clear zone": 0, "rows": 0}
    frame = {n: hull(p["pads"]) for n, p in parts.items()}

    for n, p in parts.items():
        if len(p["pads"]) >= r["many_pads"] and "ic" not in p:
            out.append(("not in IC list", n, f"{len(p['pads'])} pads; set ic to true or false"))

    for n, p in parts.items():                              # A: clear zone
        if not p.get("ic"):
            continue
        for m, q in parts.items():
            if m == n or q["side"] != p["side"] or (q.get("ic") and m < n):
                continue
            measured["clear zone"] += 1
            need = r["clear_bypass"] if m in p.get("bypass", []) else r["clear"]
            for kind, g in (("pad", gap(frame[n], frame[m])), ("body", gap(p["body"], q["body"]))):
                if g < need - 0.005:
                    out.append((f"clear zone, {kind}", f"{n} / {m}", f"{g:.2f} < {need:.2f} mm"))

    small = {}                                              # B: rows of equal two-pad parts
    for n, p in parts.items():
        if len(p["pads"]) == 2:
            w, h = frame[n][2] - frame[n][0], frame[n][3] - frame[n][1]
            small.setdefault((p["side"], round(w, 1), round(h, 1)), []).append(n)
    for group in small.values():
        for ax in (0, 1):                                   # row along x, then along y
            pos = {n: ((frame[n][ax] + frame[n][ax + 2]) / 2,
                       (frame[n][1 - ax] + frame[n][3 - ax]) / 2) for n in group}
            size = frame[group[0]][ax + 2] - frame[group[0]][ax]
            lines = {}
            for a, b in itertools.combinations(group, 2):
                along, off = abs(pos[a][0] - pos[b][0]) - size, abs(pos[a][1] - pos[b][1])
                if 0 <= along <= r["row_gap"]:
                    measured["rows"] += 1
                    if r["exact"] < off < min(r["near"], frame[a][3 - ax] - frame[a][1 - ax]):
                        out.append(("almost in line", f"{a} / {b}", f"{off:.3f} mm off"))
            for n in group:
                key = next((k for k in lines if abs(k - pos[n][1]) <= r["exact"]), pos[n][1])
                lines.setdefault(key, []).append(n)
            for row in lines.values():
                row.sort(key=lambda n: pos[n][0])
                step = [pos[b][0] - pos[a][0] for a, b in zip(row, row[1:])]
                for i in range(len(step) - 1):              # a wide gap ends the row
                    if max(step[i], step[i + 1]) - size <= r["row_gap"] and abs(step[i] - step[i + 1]) > 2 * r["exact"]:
                        out.append(("unequal pitch", " ".join(row[i:i + 3]), f"{step[i]:.2f} / {step[i + 1]:.2f} mm"))
    return out, measured


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        found, n = check(json.load(f))
    for kind, who, what in found:
        print(f"{kind:18} {who:16} {what}")
    print(f"{len(found)} findings; pairs measured: {n['clear zone']} clear zone, {n['rows']} rows")
    sys.exit(1 if found else 2 if not n["clear zone"] or not n["rows"] else 0)
