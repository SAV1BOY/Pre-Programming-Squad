# Evolution Layer (Section 19) — Pre-Programming LEAF

Self-improvement for this squad. Mirrors the HRM substrate contract; this file documents the
**trust boundary** for a leaf-only operator (the audit flagged that leaf-local docs were missing).

## Loops (this leaf)
- **L0 (active, per task):** gate verdict → `reflexion.md` → append row to `data/metrics/evolution_log.tsv`
  → `voyager_crystallize.md` (on clean pass) → `scripts/reporting/fitness.py` rolls up `gate_pass_rate`.
- **L1/L2 (DISARMED):** mutation loops require `evolution/harness_lock.py guard` = PASS, which needs a
  human git SIGNED tag (`git tag -s kernel-seal-<hash>`) re-verified live by `git tag -v`; no env var
  or hand-edited flag can arm. Until armed, only L0 runs.

## Trust boundary (IMPORTANT — tamper-EVIDENT, not tamper-proof)
- `harness_lock.py verify` detects any kernel byte change (combined_hash over fitness/gates/meta +
  `scripts/reporting/fitness.py` + harness_lock itself).
- **Enforcement requires the external git hook.** This leaf is its OWN git repo
  (`Pre-Programming-Squad/.git`). Run `bash evolution/install_hooks.sh` to install the
  `pre-commit` kernel-guard into this repo, or the kernel is *evidence-only* (no committer-side block).
- Arming requires a **human git SIGNED tag** over `combined_hash` (`git tag -s kernel-seal-<hash>`),
  re-verified live by `guard` (`git tag -v`). `guard` **ignores the stored `armed` flag and accepts NO
  env token** — a hand-edited flag or a self-chosen `$HRM_KERNEL_SEAL_TOKEN` CANNOT arm. With no signing
  key the leaf stays disarmed (fail-closed). The agent cannot self-arm (env-token hole is closed).

## KPI contract (enforced, not just commented)
`gate_pass_rate` is a **conformance** KPI (internal checklist). `fitness.yaml` sets
`drives_fitness: false` (hashed into the kernel). `fitness.py` emits `drives_fitness:false` +
`selection_note`; L1 selection MUST refuse to optimize a metric with `drives_fitness:false` until an
external-outcome pair (`rework_rate`) is instrumented and the kernel is re-sealed to `true`.

## Commands
```
python evolution/harness_lock.py verify        # exit 0 intact / 3 tamper
python evolution/harness_lock.py guard         # exit 4 disarmed (expected until human-sealed)
python scripts/reporting/fitness.py --last 5   # gate_pass_rate rollup (LOG ONLY)
bash evolution/install_hooks.sh                # deploy the external kernel-guard hook into this repo
```
