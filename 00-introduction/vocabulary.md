# Generative AI vocabulary

AI-assisted draft based on the research report. These definitions are not claimed to have been written manually by the student; review and rewrite any unfamiliar term in your own words before discussing the work with a mentor.

| Term | Plain-language explanation | Use in the report |
|---|---|---|
| Generative AI | Models that produce new content from learned patterns and provided input. | All six applications |
| Large language model (LLM) | A model trained on language sequences that predicts and generates tokens; fluent output does not establish truth. | Coding and support |
| Token | A unit of model input or output, often a word fragment rather than an entire word. | Limits on the amount of context |
| Prompt | The input instructions, question and context given to a model. | Coding and image editing |
| Context window | The amount of input and generated text a model can consider within its supported limits. | Code and document processing |
| Inference | Running a trained model to produce an output. | Document-processing cost |
| Hallucination | An output that invents or misrepresents information while appearing plausible. | Invented APIs and policies |
| RAG | Retrieval-augmented generation: finding relevant external material and supplying it as evidence for generation. | Support answers |
| Chunking | Dividing documents into smaller units that can be searched and supplied to the model. | Knowledge-base ingestion |
| Embedding | A numerical vector representing properties of text or other content for operations such as similarity search. | Retrieval |
| Vector search | Finding items with similar vector representations; similarity alone does not establish factual accuracy. | Support evidence selection |
| Grounding | Connecting generated claims to supplied evidence. | Support-answer verification |
| Citation | A reference that helps a reader locate the source supporting a statement. | Support and research |
| Prompt injection | Untrusted content attempting to redirect an AI system's behavior or tool use. | Retrieved documents and repositories |
| Fine-tuning | Further training an existing model on selected examples to change its behavior. | Comparison with RAG |
| Evaluation dataset | Inputs with expected outcomes or review criteria used to measure a system's quality. | Deployment readiness |
| Synthetic data | Artificially generated examples used for training or testing, with limitations relative to real data. | Test generation |
| Multimodal | Handling more than one type of content, such as text and images. | Creative editing |
| Agent | A system that uses a model and tools to take multiple steps toward a goal. | Maintenance workflows |
| Latency | The time between a request and a usable result. | Document processing and operational evaluation |

## Important distinctions

- Training changes model parameters; inference uses them.
- Retrieval selects evidence; generation composes an answer.
- A passing test verifies a particular expectation, not all possible behavior.
- A citation is useful only if its source actually supports the associated claim.
