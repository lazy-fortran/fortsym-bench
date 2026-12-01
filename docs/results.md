# Results

Full agreement between fortsym, SymPy and Mathics has not been established.
The benchmark reports agreement, differences, explicit refusals, timeouts,
execution errors and disagreements between the two reference systems separately.
Agreement between partial reference systems does not prove mathematical
correctness.

A measured result is the JSON report from `fortsym-bench run`, together with
its backend versions and raw-output cache. Compare implementations using the
same corpus, reference outputs, timeout and comparison policy. A larger agreement
count caused by missing or timed-out reference results does not establish an
improvement. Keep such results in the coverage totals and out of timing samples.

[Running the benchmark](running.md) describes report generation and cache
invalidation; [Comparison and outcomes](comparison.md) defines the verdicts.

## Campaign of 13 November 2026

[`results/campaign-20261113/`](../results/campaign-20261113/) holds one
complete campaign over the 382 corpus scripts: fortsym `dbdaf6a`,
fortsym-bench `7dbae36`, GNU Fortran 12.2, Python 3.11, one Slurm node. It
contains the condensed evidence (`compact-evidence.json`), the per-script
delegate ablation (`ablation.tsv`), the classified native records
(`classified.json.xz`), the inspected disagreements and the build and runtime
manifests. `tools/plot_campaign.py` draws the figures from the evidence file.

| Backend | Completed | Partial | Unsupported | Timeout | Error |
|---|---|---|---|---|---|
| fortsym-wl | 107 | 257 | 17 | 1 | 0 |
| Mathics | 288 | 0 | 0 | 32 | 62 |
| SymPy | 376 | 0 | 4 | 2 | 0 |

![Process status per backend](../results/campaign-20261113/backend-status.png)

Of 4,601 named fortsym results, 3,691 agree with the reference backends and
191 differ. For 537 the references disagree with each other and for 182 no
reference result exists. The cause of the differences is still open: all 373
native records in the classification are marked unknown.

![fortsym against the references](../results/campaign-20261113/binding-outcomes.png)

The ablation disables one delegate at a time and counts the named results
that are lost, gained or printed differently relative to the full
configuration of 4,638 results. Disabling all instrumented direct delegates
loses 36 results. SymEngine evaluation alone accounts for 22, and FLINT exact
arithmetic for 14 together with 44 changed texts. Yacas changes nothing, and
disabling FLINT algebraic numbers gains 9 results.

![Delegate ablation](../results/campaign-20261113/delegate-ablation.png)
