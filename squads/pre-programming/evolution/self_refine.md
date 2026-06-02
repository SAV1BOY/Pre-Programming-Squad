# self_refine.md — generate → critique → refine (PROT, leaf, within one task)

> Tier-(b). Runs INSIDE a single task before submitting to the quality gate. Cheap quality lift.

## Loop (max 2 iterations to bound cost)
1. **Generate** the deliverable (spec / ADR / DoD / test-plan).
2. **Critique** it against the relevant checklist in `checklists/` and the acceptance_threshold (0.88):
   list concrete defects, do not rationalize.
3. **Refine** to fix the listed defects.
4. Re-critique. Stop when (no blocking defects) OR (2 iterations reached) → submit to the gate.

## Guardrails
- Critique uses the EXISTING checklists; it must not weaken or rewrite them (forbidden_targets).
- If still failing after 2 iterations, submit anyway and let the gate fail → `reflexion.md` records the
  `bad` verdict (a real failure signal is more valuable than hidden infinite polishing).
- Budget: counts against the leaf `budget_per_attempt`.
