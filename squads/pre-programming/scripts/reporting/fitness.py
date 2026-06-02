#!/usr/bin/env python3
"""fitness.py (Pre-Programming LEAF) — KPI rollup. STDLIB-ONLY.
KPI = gate_pass_rate = first_pass_gates / total_gates over the last N logged tasks
(matches data/metrics/gate-pass-rate.yaml: 'aprovados na primeira tentativa').
Reports the leaf kernel fitness_hash so a consumer can confirm fitness measures what was sealed.
Usage: python scripts/reporting/fitness.py --last 5
"""
import sys, os, json, argparse, statistics

HERE = os.path.dirname(os.path.abspath(__file__))          # scripts/reporting
SQUAD = os.path.dirname(os.path.dirname(HERE))             # squad root
LOG = os.path.join(SQUAD, "data", "metrics", "evolution_log.tsv")
SEAL = os.path.join(SQUAD, "evolution", "kernel", "kernel.seal.json")
KERNEL_FIT = os.path.join(SQUAD, "evolution", "kernel", "fitness.yaml")
TRUE = {"1", "true", "True", "yes"}


def kernel_flags():
    """Read enforced contract flags from the (hashed) kernel fitness.yaml."""
    f = {"drives_fitness": None, "conformance": None}
    if os.path.exists(KERNEL_FIT):
        for ln in open(KERNEL_FIT, encoding="utf-8"):
            s = ln.strip()
            if s.startswith("#") or ":" not in s:
                continue
            k, v = s.split(":", 1)
            k, v = k.strip(), v.strip().strip('"').lower()
            if k == "drives_fitness":
                f["drives_fitness"] = v in ("true", "1", "yes")
            elif k == "conformance":
                f["conformance"] = v in ("true", "1", "yes")
    return f


def read_rows():
    if not os.path.exists(LOG):
        return []
    with open(LOG, encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("\t")
        rows = []
        for line in f:
            line = line.rstrip("\n")
            if line:
                rows.append(dict(zip(header, line.split("\t"))))
        return rows


def kernel_fitness_hash():
    if not os.path.exists(SEAL):
        return None
    return json.load(open(SEAL, encoding="utf-8")).get("components", {}).get("fitness_hash")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--last", type=int, default=0)
    a = ap.parse_args()
    rows = read_rows()
    if a.last > 0:
        rows = rows[-a.last:]
    if not rows:
        print(json.dumps({"kpi": "gate_pass_rate", "n": 0, "note": "no rows yet"}, indent=2))
        return 0
    n = len(rows)
    first = sum(1 for r in rows if r.get("first_pass") in TRUE)
    passed = sum(1 for r in rows if r.get("gate_pass") in TRUE)
    scores = [float(r["gate_score"]) for r in rows if r.get("gate_score") not in (None, "", "NA")]
    gpr = round(first / n, 4)
    flags = kernel_flags()
    rec = {"kpi": "gate_pass_rate", "n": n, "gate_pass_rate": gpr,
           "first_pass": first, "total": n, "pass_rate": round(passed / n, 4),
           "mean_gate_score": round(statistics.mean(scores), 4) if scores else None,
           "fitness_hash": kernel_fitness_hash(),
           "conformance": flags["conformance"],
           "drives_fitness": flags["drives_fitness"],
           "interpretation": ("mature>=0.85" if gpr >= 0.85 else "ok0.70-0.85" if gpr >= 0.70
                              else "rework0.50-0.70" if gpr >= 0.50 else "immature<0.50")}
    if flags["drives_fitness"] is False:
        rec["selection_note"] = "LOG ONLY — conformance KPI with pending external pair; selection/L1 MUST refuse to use this metric"
    print(json.dumps(rec, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
