# Run the RAG demo

From the repository root (PowerShell):

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r 03-rag/requirements-local.txt
.venv/Scripts/python 03-rag/rag.py ingest
.venv/Scripts/python 03-rag/rag.py ask 'How do I request temporary database access?' --local --top-k 1
.venv/Scripts/python 03-rag/rag.py ask 'How do I request temporary database access?' --retrieval-only
.venv/Scripts/python 04-advanced-rag/evaluate.py --state 03-rag/.state
```

On Linux/macOS use `.venv/bin/python`. The first model download is slower; later runs reuse cached weights. The local database is locked while a command runs, so run commands sequentially.

To use a remote model, configure the environment variables documented in `project.md` and omit `--local`. The final output includes retrieved source IDs, text and scores before the generated answer. A source score is similarity, not a probability of correctness.

See `project.md` for design, dataset annotations and limitations. `demo-output.txt` is the captured local run; it must be read critically alongside its source.
