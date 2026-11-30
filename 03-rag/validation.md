# Validation — 30 November 2026

- Ingested all 36 documents into persistent local Qdrant using real 384-dimensional FastEmbed vectors.
- Ran both retrieval conditions for all 12 labeled questions; complete measurements are in `../04-advanced-rag/results.json`.
- Ran three unit checks in `test_contracts.py`: unique IDs/current relevance labels, the remote JSON request/response contract using an in-memory HTTP transport, and rejection of a plain-HTTP remote endpoint. All passed. The mock transport is not a live provider test.
- Ran the complete local retrieval-and-generation pipeline with Qwen2.5-1.5B-Instruct. For the temporary-database-access question, the answer correctly included AccessHub, business justification, data-owner approval and expiry after eight hours, with `[access-2026]`. Captured output: `demo-output.txt`.
- Ran an unanswerable question about bringing pets into the office. The local model responded `Insufficient evidence.` Captured output: `unanswerable-output.txt`.

These two generation smoke checks are not a comprehensive accuracy benchmark. Earlier 0.5B generation failed and is preserved in `failed-demo-output.txt`; it is not the final model's output. No live DIAL account, external paid API or video submission was tested.
