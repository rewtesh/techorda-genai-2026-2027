# Generative AI applications in software development and business

Prepared for Tech Orda, 30 November 2026. AI-assisted research draft; product capabilities were checked against the linked vendor documentation. Business benefits and proposed evaluation methods below are analysis, not measured results or vendor guarantees.

## 1. Coding assistance

A large language model (LLM) can turn a developer's prompt and repository context into a proposed implementation, explanation or refactoring. The business value is reducing time spent on repetitive scaffolding and helping developers navigate unfamiliar code. Useful measurements include time to an accepted change, review effort and defect rate; generated line count alone is a poor measure of success.

Technical challenges include selecting relevant context within the context window, understanding dependencies and producing code that matches the actual runtime. Weak points include hallucination of APIs, insecure defaults and plausible but incorrect changes. Human review, static analysis and execution of independent tests remain necessary. An agent additionally needs restricted tool access and clear approval boundaries before changing production systems.

Implementations:
- [GitHub Copilot](https://docs.github.com/en/copilot/get-started/about-github-copilot): provides code suggestions, codebase assistance and agentic development workflows within supported development environments.

## 2. Test generation and quality assurance

Generative AI can suggest unit tests, input variations and candidate edge cases from a specification. Business value comes from reducing repetitive test-writing work and exposing overlooked scenarios earlier. A useful evaluation compares mutation detection and coverage of stated requirements, rather than accepting a large number of generated tests as evidence of quality.

The technical challenge is building a trustworthy oracle: a model can reproduce the same misunderstanding in both the implementation and its tests. Weak points include brittle mocks, impossible fixtures and assertions that only confirm the current code. Developers should derive expected results independently, run tests in isolation and review failures before editing either tests or implementation. Synthetic data can broaden coverage, but should not replace representative real-world inputs.

Implementations:
- [GitHub Copilot Chat test generation](https://docs.github.com/en/copilot/tutorials/copilot-cookbook/testing-code/generate-unit-tests): generates suggested unit tests from code and natural-language instructions.

## 3. Customer-support answers grounded in a knowledge base

A support assistant combines retrieval-augmented generation (RAG) with an LLM to draft answers using approved support documents. The business value is faster handling of common questions and more consistent access to product information. An evaluation should measure correct resolution, inappropriate answers and successful escalation, not just the percentage of conversations handled without a person.

Technical challenges include document ingestion, chunking, embeddings, retrieval quality, source freshness and access control. A vector search result is a similarity match, not proof that a claim is true. Weak points include missing evidence, stale policies and prompt injection hidden in retrieved content. Grounding and citations help reviewers check claims, but do not guarantee correctness. Unanswerable questions should lead to abstention or escalation rather than invented policy.

Implementations:
- [Intercom Fin AI Agent](https://www.intercom.com/help/en/articles/7837535-fin-ai-agent-faqs): searches configured support content and uses it to produce answers to customer questions.
- [Fin AI Engine](https://www.intercom.com/help/en/articles/9929230-the-fin-ai-engine): documents Intercom's retrieval and generation approach for grounded support responses.

## 4. Document summarization

Generative summarization can produce a first-pass overview of a long report, highlight decisions or extract a proposed action list. Business value is reducing the time needed to locate relevant information. The output is most useful when the reader can navigate back to the original evidence. Quality should be evaluated for factual consistency, coverage and omitted qualifications, not just readability.

Technical challenges include long context, tables, contradictory passages and maintaining attribution across sections. Weak points include losing negation, turning a suggestion into a decision and inventing a date or owner. A concise summary can conceal these errors. Source verification and human approval are especially important before using extracted actions to make external commitments. Latency and inference cost must also be considered when processing many large documents.

Implementations:
- [Microsoft Copilot in Word](https://support.microsoft.com/en-us/word/copilot/create-a-summary-of-your-document-with-copilot-in-word): provides document summaries in supported Word configurations.

## 5. Creative image editing

Image generation and editing can help teams explore campaign concepts, remove unwanted objects or produce alternative compositions. Business value comes from shorter iteration cycles between an idea and a visual draft. A multimodal workflow may combine text instructions with a reference image. Evaluation should include instruction adherence, visual consistency and human selection of usable outputs.

Technical challenges include preserving identity, geometry, text and consistent branding across multiple outputs. Weak points include visual artifacts, inaccurate details and uncertainty around rights to input materials. Generated images should be reviewed before publication. A production workflow needs provenance, approved source assets and explicit distinction between a concept image and a faithful representation of a real product.

Implementations:
- [Adobe Firefly Generative Fill](https://helpx.adobe.com/firefly/web/work-with-images/edit-images/generative-fill.html): adds or replaces selected objects in images using generative editing.

## 6. Agent-assisted software maintenance

An AI agent can decompose a maintenance request, inspect a repository, edit files and run tools before presenting a proposed change. Unlike single-response generation, this workflow includes a sequence of observations and actions. Potential business value is reducing coordination work for bounded maintenance tasks. Evaluation should track accepted changes, regressions, tool failures and the amount of human intervention.

The main technical challenge is keeping the plan aligned with evidence as tool results arrive. Weak points include excessive permissions, changes outside scope and treating untrusted repository text as instructions. Least-privilege access, observable tool calls, isolated execution and reviewable commits limit these risks. Passing an automated check is evidence about that check, not a guarantee that the whole task is complete.

Implementations:
- [GitHub Copilot agentic capabilities](https://docs.github.com/en/copilot/get-started/about-github-copilot): supports multi-step repository tasks and preparation of changes for human review.

## Cross-case conclusions

Choose the smallest workflow that solves the business problem. Establish a non-AI baseline, an evaluation dataset and a human review process before deployment. Monitor quality, latency and cost together. Fine-tuning can adapt model behavior but does not automatically keep business facts current; RAG supplies selected external evidence but cannot repair every reasoning failure. Neither technique removes the need for testing and access controls.

## Method and limitations

This report is a qualitative desk study using official documentation, not a benchmark or proof of access to the listed products. No vendor accounts, paid plans or course-specific DIAL/CodeMie permissions are claimed to have been verified by this report. Examples are representative rather than exhaustive; availability depends on product plan and organization policy.
