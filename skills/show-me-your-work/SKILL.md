---
name: show-me-your-work
description: "Use for requests for a decision log, experiment audit trail or evidence of choices (实验日志、决策记录). Ordinary progress questions need no log."
---

# Decision log

Record observable actions and results, with a short user-facing rationale. Exclude hidden reasoning, credentials, raw transcripts and private paths outside the project.
Use a table in the reply for a one-time summary. For a requested persistent log use the requested project path or experiment-decisions.tsv. Keep the existing header and append only new events. If the schema differs, do not overwrite it.
Use one TSV row per decision with the columns below. Replace embedded tabs and newlines with spaces. Use UTC timestamps, a commit, test or artifact for evidence and a verifiable result or pending. Record reversals as new rows. Check references before reporting.

```tsv
ts	phase	decision	why	evidence	result
```

Adapted from [PStack](https://github.com/backnotprop/pstack/tree/8b6f0a1f7f2bb11009816b76701f03ed5ebb56c7/skills/show-me-your-work) under the [MIT license](LICENSE).
