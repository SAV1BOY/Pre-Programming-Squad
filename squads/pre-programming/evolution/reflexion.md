# reflexion.md — L0 verbal reflection (PROT, leaf)

> Tier-(b) protocol the agent FOLLOWS after every task's quality-gate verdict. Cheap, per-task.
> Turns a pass/fail into a learning signal appended to `data/metrics/evolution_log.tsv`.

## When
Immediately after the Step-11 verification cascade emits a `verification_result` for a task.

## Steps
1. Read the task's gate outcome: `gate_pass` (bool), `first_pass` (passed on first attempt?), `gate_score`.
2. Write a one-paragraph **verbal reflection**:
   - If failed: *what* failed, the *likely cause*, and the *specific change* that would have passed it.
   - If passed-but-weak (score < acceptance_threshold + 0.03): what was marginal.
   - If passed cleanly: what made it work (candidate for crystallization → see `voyager_crystallize.md`).
3. Emit `reflexion_verdict ∈ {good, bad, neutral}` (good = clean pass, bad = fail, neutral = marginal).
4. Append one row to `data/metrics/evolution_log.tsv` with the columns:
   `task_id, timestamp, task_type, gate_pass, first_pass, gate_score, reflexion_verdict, crystallized_skill_ref`.
5. On `good`, hand off to `voyager_crystallize.md` to consider crystallizing the solution.

## Contract
- Reflection is verbal/qualitative (PROT); the **row append is the durable signal** consumed by
  `scripts/reporting/fitness.py` (DET) → `gate_pass_rate`.
- Never edit prior rows (append-only). Never alter the kernel.
