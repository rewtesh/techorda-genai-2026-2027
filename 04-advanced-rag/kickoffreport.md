# Experiment plan (written before evaluation)

The fictional Northstar support handbook contains current and archived procedures. Semantically similar obsolete versions can contaminate answers. The baseline retrieves three documents by cosine similarity without version filtering. The proposed improvement applies a `status=current` metadata filter before selecting the nearest vectors. Both use the same embedding model, corpus, queries and k=3.

Primary metric: current relevant precision@3, the fraction of retrieved documents which both answer the query and are current, averaged across test queries. This measures the quality of evidence supplied to the answer generator. Secondary metric: current relevant hit@3, the fraction of questions receiving at least one valid source. Neither measures generated-answer correctness.

Hypothesis: metadata filtering improves precision by at least 30% relative, without reducing hit rate. A zero baseline makes relative gain undefined and must be reported explicitly. Report all per-query results and bootstrap uncertainty over query pairs (seed 2026, 2000 resamples). Use one fixed held-out paraphrase per topic; do not tune on test results. This small synthetic benchmark tests a specific version-conflict failure mode, not general RAG quality. Further validation needs realistic user questions and human judgments.
