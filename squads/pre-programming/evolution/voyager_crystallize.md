# voyager_crystallize.md — accumulate competence with use (PROT, leaf)

> Tier-(b) decision protocol that calls the Tier-(a) `lib/skill_library/crystallize.py` (dedup).
> "Improve as you use it": every clean success can become a reusable skill consulted next time.

## Trigger
`crystallize_on: quality_gate_pass` — only when a task passes cleanly (`reflexion_verdict == good`).

## Steps
1. Decide if the solution is **reusable** (a pattern, template, or procedure that would help a future
   task), not a one-off. If not reusable → stop.
2. Distill it to three fields:
   - **purpose** — what problem it solves
   - **interface** — inputs/outputs / when to apply
   - **steps** — the key procedure
3. Call the dedup utility (DET):
   `python lib/skill_library/crystallize.py --purpose "..." --interface "..." --steps "..." --origin-task <task_id>`
   - identical fingerprint → NO-OP, increments `used_count` (never duplicates, never silent-deletes)
   - new → writes `lib/skill_library/learned/<id>.md` + indexes it in `index.yaml`
4. Record the returned skill id in the task's `crystallized_skill_ref` column.

## Consult-before-solving
At task start, check `lib/skill_library/index.yaml` for an existing skill matching the task before
solving from scratch. Promotion of a generic skill to the cross-squad library happens in Phase 7.
