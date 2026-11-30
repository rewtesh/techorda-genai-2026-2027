# Northstar Support RAG

## Purpose and scope

A command-line assistant answers questions about a fictional company's support procedures from a local, versioned handbook. It shows its evidence and can call a local language model or a configured HTTP chat endpoint. It is an AI-assisted educational implementation, not an EPAM policy assistant.

## Dataset

`data/documents.json` contains 36 synthetic, human-readable documents: twelve topics with one current and two archived versions each. Every record includes `id`, `topic`, `title`, `text`, `status`, `version` and provenance. Topics cover access, incidents, backup, travel, support and routine operations. Each short policy paragraph is one retrieval unit; splitting such small records further would lose context.

`data/test_queries.json` contains twelve paraphrased questions with explicit current-document relevance labels. Labels express the use case: users want today's policy. The data and labels were generated with AI assistance, not collected from real users. It is deliberately a version-conflict benchmark, with limited diversity and no private company information.

## Architecture

Ingestion: JSON documents -> BAAI/bge-small-en-v1.5 embeddings (384 dimensions) -> persistent local Qdrant collection with cosine similarity and metadata.

Question answering: CLI question -> query embedding -> nearest documents (optional current-version filter) -> prompt containing question plus retrieved text -> local Qwen2.5-1.5B-Instruct or configured chat-completions endpoint -> response plus source records.

FastEmbed supplies ONNX embeddings on CPU. Qdrant local mode avoids a separate database server. The CLI is the user interface. `--baseline` disables the status filter. `--top-k` changes context size; the evaluation uses a fixed k=3. A single-topic local demo uses k=1 to reduce irrelevant context.

## Requirements and operation

Python 3.13 was used on Windows. Install `requirements.txt` for vector search and a remote endpoint; install `requirements-local.txt` for local generation too. Model weights are downloaded on first use; allow several GB of disk space and sufficient RAM (the 1.5B generator uses float32 CPU weights). Keep the state directory outside version control. Do not run two processes against the same local Qdrant directory simultaneously.

Remote settings: `RAG_CHAT_URL` is the full HTTPS chat-completions endpoint, `RAG_CHAT_MODEL` is the provider deployment/model identifier, and `RAG_CHAT_KEY` is optional for authenticated services. Default authorization is Bearer; use `RAG_KEY_HEADER=api-key` when required by a provider. This generic adapter has not been verified against a live remote account; the local pipeline is the demonstration path. Never commit keys.

## Limitations

The small local generator can hallucinate, omit citations or combine unrelated procedures. The first 0.5B model did invent UI steps and confuse backup policy with access policy; an actual failure transcript is preserved in `failed-demo-output.txt`. Narrower context and a larger model are mitigations, not guarantees. Retrieved evidence remains visible for review. No claim of production readiness or perfect answer accuracy is made. Retrieval evaluation does not establish generation quality. There is no calibrated abstention threshold, access-control layer, multi-turn memory, or multilingual benchmark.

The metadata filter depends on correct status labels and should not be used for historical questions. Re-ingestion replaces only this application's `runbooks` collection. A backup/export process is needed before adapting this to valuable data.

## References

- [FastEmbed quickstart](https://qdrant.tech/documentation/fastembed/fastembed-quickstart/)
- [Qdrant Python client](https://github.com/qdrant/qdrant-client)
- [Qwen2.5-1.5B-Instruct model card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)

## Submission status

[Watch or download the narrated demonstration (2:56)](https://github.com/rewtesh/techorda-genai-2026-2027/blob/main/03-rag/RAG_demo_with_voice.mp4).

The video shows the actual local CLI through a demonstration console, with Arman Sherim's narration. Inference waiting and speech pauses were shortened. The shown answer omits an inline citation; its source is displayed separately. Reviewer access to this repository is required.

