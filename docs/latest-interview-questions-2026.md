# Latest interview questions (2026) — Senior AI/ML Engineer

These questions are tailored to this repo scope: MCP, agentic systems, enterprise RAG, Python/ML, LLMOps, and cloud operations.

## 1) MCP (Model Context Protocol)

1. Explain MCP host, client, and server responsibilities and how JSON-RPC message flow works end-to-end.
2. How would you design capability negotiation so unsupported features fail safely?
3. Compare MCP over **stdio** vs **HTTP** for enterprise deployment. When do you choose each?
4. How do you enforce least-privilege tool access for MCP servers in production?
5. What controls do you implement before allowing a model to call an external tool?
6. How do you secure tool descriptions/annotations, given they can be untrusted input?
7. How would you implement cancellation, retries, and idempotency for long-running tool calls?
8. How would you trace a single user request across host → MCP client → MCP server → downstream APIs?
9. What are failure modes when multiple MCP servers expose overlapping tool names, and how do you resolve them?
10. How do you version MCP server contracts without breaking existing clients?

## 2) Enterprise RAG

1. Describe your production RAG architecture: ingestion, chunking, embedding, retrieval, reranking, response generation, and citations.
2. How do you decide chunk size/overlap for finance or compliance-heavy documents?
3. Explain hybrid retrieval (sparse + dense) and when it beats pure vector search.
4. How do you evaluate retrieval quality separately from generation quality?
5. What metrics do you track for RAG (for example recall@k, MRR, citation precision)?
6. How do you detect and reduce hallucinations while preserving answer completeness?
7. How do you implement document-level and row-level access control in RAG?
8. What is your strategy for freshness (incremental indexing, stale-cache handling, re-embedding)?
9. How do you handle conflicting sources in grounded answers?
10. How would you design a reranking stage and prove it improves business outcomes?

## 3) Agentic AI systems

1. When should an AI workflow be single-shot vs multi-step agentic?
2. Describe planner/executor/critic patterns and their trade-offs.
3. How do you stop tool loops or runaway costs in agent workflows?
4. What guardrails do you add before write actions (tickets, transactions, external side effects)?
5. How do you model tool selection confidence and fallback behavior?
6. How do you design human-in-the-loop approvals for high-risk actions?
7. How do you test agent plans deterministically when model outputs are non-deterministic?
8. How do you capture reproducible traces for agent debugging?

## 4) LLMOps / evaluation / release gating

1. What should replace legacy hosted eval workflows in 2026 CI/CD pipelines?
2. Describe an eval suite design: golden sets, adversarial sets, and regression gates.
3. What criteria must pass before promoting a prompt/model change to production?
4. How do you separate offline benchmark gains from online business impact?
5. How do you define rollback triggers for LLM systems?
6. How do you evaluate safety, policy compliance, and citation quality together?
7. How do you track model/version drift over time?
8. How do you design canary releases for LLM applications?

## 5) Python + ML fundamentals (senior-level)

1. In scikit-learn pipelines, where does data leakage usually happen and how do you prevent it?
2. How do you choose between class weighting, threshold tuning, and resampling for imbalance?
3. Compare feature-engineering-heavy classical ML vs neural approaches for tabular enterprise data.
4. In PyTorch vs TensorFlow, how do you decide based on team composition and deployment targets?
5. Explain overfitting diagnosis in deep learning beyond train/val loss curves.
6. How do you design reproducible ML experiments across local/dev/prod?

## 6) Vector math + embeddings

1. Dot product vs cosine similarity: when does each ranking differ and why?
2. Why does vector normalization matter in semantic search?
3. Explain ANN trade-offs (latency, memory, recall) at scale.
4. How do you choose embedding model dimensions vs cost and quality?
5. What causes embedding drift and when should you re-embed a corpus?

## 7) Cloud, platform, and production operations

1. Describe your reference architecture for secure GenAI workloads on Azure or AWS.
2. How do you implement tenancy isolation and key management for enterprise AI apps?
3. What SLOs do you define for AI APIs (latency, success rate, groundedness)?
4. How do you observe token usage, tool-call latency, and cost per successful outcome?
5. What Kubernetes controls are critical for AI services (autoscaling, probes, resource limits, PDBs)?
6. How do you investigate incidents where model quality drops but system health appears normal?
7. How do you design disaster recovery for vector stores and model-serving layers?
8. What compliance artifacts do you produce for regulated workloads?

## 8) Scenario questions (high-value in senior interviews)

1. Your RAG assistant gives correct citations but wrong conclusions. Walk through your root-cause plan.
2. A model starts over-calling an MCP tool and doubles cloud spend overnight. What immediate controls do you apply?
3. Security flags prompt injection attempts in retrieved documents. How do you harden the pipeline?
4. Business asks for lower latency without reducing answer quality. What do you change first?
5. You must support both Azure and AWS for the same assistant. What architecture boundaries do you enforce?

## Sources used for “latest” alignment

- MCP specification (current versioned spec index): <https://modelcontextprotocol.io/specification/2026-07-28>
- Azure Well-Architected AI documentation (updated 2026-05-07): <https://learn.microsoft.com/en-us/azure/well-architected/ai/>
- AWS Well-Architected Machine Learning Lens (publication date 2025-11-19): <https://docs.aws.amazon.com/wellarchitected/latest/machine-learning-lens/machine-learning-lens.html>
- OpenAI docs note on eval platform migration/deprecation timeline: <https://developers.openai.com/api/docs/guides/evals>
