# variant_generate.md — L1 variant proposal (PROT, leaf)

> Tier-(b). One L1 generation: pick a parent (DET), reflectively mutate it (LLM), score it on a
> held-out battery (real pipeline pass), archive it (DET). Only the mutation is LLM; everything
> measurable is deterministic.

## One generation
1. **Select parent** (DET): `python evolution/selection.py --emit parent --seed <s>` → `parent_id`
   (score_child_prop: damps over-explored + low-novelty genomes).
2. **Mutate reflectively** (this protocol): read the parent's genome (a template/overlay this leaf is
   allowed to evolve — see `config.yaml evolution.meta.targets`), read recent `reflexion` notes +
   failure rows, and propose ONE targeted change. NEVER touch `forbidden_targets` (kernel, base
   checklists, harness_lock).
3. **Score** (real rollout): run the candidate against a fixed held-out task battery; record
   `gate_score` / `gate_pass` rows (same columns as L0).
4. **Gate the metric** (DET): if the squad's KPI has `drives_fitness:false` (conformance pending),
   the candidate may be archived for exploration but MUST NOT be promoted to default.
5. **Archive** (DET): `python evolution/archive.py --add --variant-id <id> --parent <parent_id>
   --score <s> --novelty <n> --quality .. --cost .. --latency .. --diversity ..`
   → bumps parent children, appends a chained lineage edge, recomputes the Pareto front.
6. **Check stagnation** (DET): `python evolution/stagnation.py` → `continue | fire_l1 | fire_l2`.

## Guardrails
- Promotion to default is a SAFETY-gated step (canary + staged rollout), built for HRM in Phase 5;
  leaves promote a variant only after it dominates the incumbent on the held-out battery.
- L1 will not run at all until `harness_lock.py guard` passes (kernel human-sealed) — disarmed today.
