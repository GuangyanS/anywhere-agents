---
name: benchmark-checklist
description: "Use when measuring or reporting latency, throughput, memory or a performance regression, or asking whether a speedup is credible (性能测试、加速比、实验可信度). Exclude unrelated scoring benchmarks."
---

# Benchmark checklist

1. State the exact claim, baseline, metric, units and workload. For existing results, first audit supplied evidence. Mark missing measurements unknown. Only launch new experiments within the requested scope and compute budget.
2. Compare the same inputs, outputs and quality tolerance. Record commit, device, runtime, batch, shapes, precision, seeds and tuning for both sides. Count errors, skipped work, cached results and outliers. Reject timings of incorrect or incomplete work.
3. Separate setup, warmup, device transfers and steady state. For asynchronous GPU work, use correctly ordered CUDA events for device time or synchronize all relevant streams around wall timing. Record competing load and memory peaks. Profile bottlenecks separately from timed runs.
4. Prefer five or more independent, alternating paired trials when feasible. Report sample count, median, spread and raw log location. Label a single run exploratory. For latency divide baseline by candidate, for throughput invert that ratio. Check resource limits and distinguish kernel gains from end-to-end gains.
5. Return a verdict (supported, inconclusive or contradicted), a compact comparison, evidence and the smallest missing check. Never extrapolate from a microbenchmark to the whole pipeline.

Adapted from [PStack](https://github.com/backnotprop/pstack/tree/8b6f0a1f7f2bb11009816b76701f03ed5ebb56c7/skills/benchmark-checklist) under the [MIT license](LICENSE).
