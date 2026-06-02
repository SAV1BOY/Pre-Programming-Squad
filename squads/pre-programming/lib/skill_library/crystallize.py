#!/usr/bin/env python3
"""crystallize.py — Voyager skill-library append with sha256 dedup. STDLIB-ONLY.
On a quality-gate pass, distill the successful solution into lib/skill_library/learned/ + index.yaml.
Re-running with identical (purpose+interface+steps) is a NO-OP that increments used_count (dedup),
never a silent overwrite/delete (anti-DGM). Usage:
  python lib/skill_library/crystallize.py --purpose "..." --interface "..." --steps "..." --origin-task T
"""
import sys, os, json, hashlib, argparse, re

HERE = os.path.dirname(os.path.abspath(__file__))   # lib/skill_library
LEARNED = os.path.join(HERE, "learned")
INDEX = os.path.join(HERE, "index.yaml")
SIDECAR = INDEX + ".json"   # deterministic machine state (yaml is the human view)


def fingerprint(purpose, interface, steps):
    norm = "|".join(re.sub(r"\s+", " ", x.strip().lower()) for x in (purpose, interface, steps))
    return "sha256:" + hashlib.sha256(norm.encode()).hexdigest()[:16]


def load_index():
    if os.path.exists(SIDECAR):
        return json.load(open(SIDECAR, encoding="utf-8"))
    return {"learned_skills": []}


def _write_if_changed(path, content):
    if os.path.exists(path) and open(path, encoding="utf-8").read() == content:
        return  # byte-stable: a true no-op does not rewrite the file
    open(path, "w", encoding="utf-8", newline="").write(content)


def save_index(idx):
    _write_if_changed(SIDECAR, json.dumps(idx, indent=2))
    lines = ["# Voyager learned-skill index (auto-generated; dedup by fingerprint).", "learned_skills:"]
    for e in idx["learned_skills"]:
        lines += [f"  - id: {e['id']}", f"    fingerprint: {e['fingerprint']}",
                  f"    used_count: {e['used_count']}", f"    origin_task: {e['origin_task']}",
                  f"    file: {e['file']}"]
    _write_if_changed(INDEX, "\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--purpose", required=True)
    ap.add_argument("--interface", default="")
    ap.add_argument("--steps", default="")
    ap.add_argument("--origin-task", default="")
    ap.add_argument("--id", default=None)
    a = ap.parse_args()
    os.makedirs(LEARNED, exist_ok=True)
    fp = fingerprint(a.purpose, a.interface, a.steps)
    idx = load_index()
    for e in idx["learned_skills"]:
        if e["fingerprint"] == fp:
            e["used_count"] += 1
            save_index(idx)
            print(f"DEDUP: identical skill exists ({e['id']}); used_count -> {e['used_count']} (no new entry)")
            return 0
    sid = a.id or ("skill-" + fp.split(":")[1][:8])
    rel = f"lib/skill_library/learned/{sid}.md"
    open(os.path.join(LEARNED, sid + ".md"), "w", encoding="utf-8", newline="").write(
        f"# {sid}\n\n**Purpose:** {a.purpose}\n\n**Interface:** {a.interface}\n\n**Steps:** {a.steps}\n\n_Origin: {a.origin_task} | {fp}_\n")
    idx["learned_skills"].append({"id": sid, "fingerprint": fp, "used_count": 1,
                                  "origin_task": a.origin_task, "file": rel})
    save_index(idx)
    print(f"CRYSTALLIZED: new skill {sid} ({fp})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
