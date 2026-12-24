---
name: correct
description: "Use for recurring mistakes or requests to prevent a demonstrated regression from returning (反复出错、预防回归). A single routine bug fix does not require a history audit."
---

# Correct

Collect minimal examples from the current task, supplied failures or relevant project tests. Distinguish repeated instances from an unconfirmed pattern. Do not mine other sessions or private histories without explicit scope.
State the broken invariant and a small reproducer. Prefer removing an invalid state or duplicate source of truth, then consider types, validation, lint, CI or a regression test. Reserve prose for judgment calls.
Give a case, cause, prevention and verification for each class. If implementation is requested, reproduce the failure before the change where possible and rerun the check after it. Label untested claims. Only change shared agent instructions with explicit approval.

Adapted from [PStack](https://github.com/backnotprop/pstack/tree/8b6f0a1f7f2bb11009816b76701f03ed5ebb56c7/skills/correct) under the [MIT license](LICENSE).
