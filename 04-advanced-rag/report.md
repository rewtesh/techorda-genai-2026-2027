# RAG retrieval experiment

The baseline uses unfiltered cosine nearest-neighbor retrieval. The improvement adds `status=current` filtering before selecting three documents. Nothing about the encoder, questions, labels or collection changes between conditions.

| Metric | Baseline | Filtered |
|---|---:|---:|
| Current relevant precision@3 | 0.30556 | 0.33333 |
| Current relevant hit@3 | 0.91667 | 1.00000 |
| Obsolete-context rate | 0.52778 | 0.00000 |

The original precision hypothesis failed: relative gain is 9.09%, with a paired bootstrap absolute-gain interval of [0, 0.08333]. Because each query has only one relevant current record, precision@3 cannot exceed one third on this corpus. That ceiling was an evaluation-design limitation, not a reason to alter labels after seeing the results.

Iteration 2 explicitly adds an obsolete-context metric to measure the failure mode the filter addresses. Its relative reduction is 100%; the paired absolute reduction interval is [0.41667, 0.61111]. This exceeds a 30% reduction for this metric and corpus, but the metric was added after inspecting the first run. The full chronological plans and both result files are preserved. It would be misleading to call this a preregistered 100% accuracy improvement.

The mechanism is simple and useful: archived instructions never reach the model when all metadata labels are correct. It does not make the embedding model more intelligent. It does not prove generated answers are correct. Topic-irrelevant current documents can still occupy context slots; small local generators can still hallucinate. Historical requests need a separate date-aware route.

`evaluate.py` executes both conditions for all twelve questions and stores retrieved IDs and per-query metrics in `results.json`. Bootstrap uses 2,000 paired resamples with seed 2026. The interval describes this small fixed synthetic query set; it does not account for uncertainty in real users, labels or future data.

Recommended next validation: independently collected questions, multiple relevant passages per question, historical queries, deliberately wrong status metadata, and human scoring of generated factual claims and citations. No unmeasured improvement is claimed.
