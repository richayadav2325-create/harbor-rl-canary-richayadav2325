# Harbor RL Canary Assessment

## Project: Transaction Reconciliation Debugging

This task evaluates an AI agent's ability to identify and fix three planted bugs in a Python transaction reconciliation program.

### Bugs
1. Incorrect command-line argument validation.
2. Incorrect handling of PENDING transactions.
3. Incorrect chronological comparison of timestamps with timezone offsets.

### Baseline Experiment

| Metric | Result |
|---|---:|
| Agent | terminus-2 |
| Model | gemini-3.5-flash-lite |
| Trials | 3 |
| Exceptions | 0 |
| Mean reward | 1.000 |
| Pass@2 | 1.000 |

Baseline job: `2026-12-14__15-07-51`

### Ablation Experiment

The instruction was modified by adding an explicit UTC timestamp comparison example. The corresponding run artifacts are included in `jobs_summary/2026-12-14__15-18-34/`.

### Model Availability Note

The assessment originally specified Gemini 2.5 Flash. It was unavailable to this API account, so Gemini 3.5 Flash Lite was used as a replacement. This substitution is disclosed for reproducibility.

### Reinforcement Learning Concepts

- **Agent:** The AI coding system attempting to solve the task.
- **Environment:** The task files, execution environment, and verifier.
- **Observation:** Instructions, source code, and tool outputs available to the agent.
- **Action:** Reading files, editing code, and executing commands.
- **Reward:** A numerical score assigned by the verifier based on correctness.
- **Trajectory:** The sequence of observations and actions taken by the agent.
- **Ablation:** Changing one task variable to study its effect on agent performance.
- **Dense reward:** Partial credit for independently passing individual checks.

### Anti-Cheat

`solution/hack.sh` contains a deliberately fixed-output implementation. It does not perform genuine CSV reconciliation and should fail the diverse verifier cases.

### Submission Contents

- `tasks/reconcile-bug/` — task, environment, solution, and tests.
- `jobs_summary/` — experiment result and trajectory artifacts.
- `ai_transcripts/` — AI coding tool transcripts.

### Loom Demonstration

Add the public Loom recording link here before submission.

## Ablation Results

The task instruction was modified by adding an explicit example
for comparing timezone-aware timestamps in UTC.

The ablation experiment was run using:
- Agent: terminus-2
- Model: gemini-3.5-flash-lite
- Job: 2026-12-14__15-18-34

See the corresponding result.json and trajectory files in jobs_summary.
