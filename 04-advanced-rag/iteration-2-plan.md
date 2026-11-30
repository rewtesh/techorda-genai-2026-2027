# Iteration 2: evaluate the actual failure mode

The first run improved current relevant precision@3 only from 0.30556 to 0.33333 (+9.09%); the paired interval included zero. The original >=30% precision hypothesis failed. Do not hide or replace that result.

Before the second run, add obsolete-context rate: archived retrieved documents divided by the fixed context budget of three, averaged across queries. Lower is better. This measures the specific risk of giving the generator outdated instructions. Report relative reduction plus the paired bootstrap interval for the absolute reduction. Preserve the original metrics and queries without changing labels or documents.

This is a post-hoc metric addition motivated by the failure analysis, not a preregistered hypothesis or a new held-out test. The filter guarantees zero archived documents when metadata is correct; this is a useful enforced invariant, not evidence of semantic model improvement. Incorrect metadata and mixed-date questions remain limitations. No answer-quality claim follows from this metric.
