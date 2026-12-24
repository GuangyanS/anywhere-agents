---
name: arena
description: "Use when asked to compete, compare independent implementations of the same task or select the best design (多方案竞赛、独立方案对比). For unrelated subtasks use prun."
---

# Arena

1. Define the common deliverable, constraints, baseline, acceptance tests and three to six criteria before seeing solutions. Include correctness as a gate.
2. Compare supplied candidates first. If working solo, describe alternatives and label them as one model’s proposals. Never imply independent workers ran. Before a parallel run require explicit authorization for fan-out and respect model and cost limits.
3. For authorized independent attempts use the existing prun workflow with identical inputs, isolated output paths and no shared writes. Do not start a second dispatcher. Workers never launch workers. Stop if the requested independent evaluation cannot run.
4. Evaluate under the same tests. Separate measured results from predictions, record failed candidates and explain tradeoffs. For speed claims use benchmark-checklist. Return a scorecard, winner or tie, and evidence.
5. Only integrate when requested. Start from the strongest passing solution, bring over useful changes individually, rerun the checks and report any regression.

Adapted from [PStack](https://github.com/backnotprop/pstack/tree/8b6f0a1f7f2bb11009816b76701f03ed5ebb56c7/skills/arena) under the [MIT license](LICENSE).
