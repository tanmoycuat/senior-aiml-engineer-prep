# Latest interview answers (2026) — Senior AI/ML Engineer

Use this with `latest-interview-questions-2026.md`.  
Each answer is highlighted in yellow for quick revision.

## 1) MCP (Model Context Protocol)

1. **Explain MCP host, client, and server responsibilities and how JSON-RPC message flow works end-to-end.**  
   <mark>Host owns user/session/policy, client is the connector/runtime adapter, server exposes tools/resources/prompts; requests and responses flow as JSON-RPC with request IDs, method routing, and explicit error objects.</mark>
2. **How would you design capability negotiation so unsupported features fail safely?**  
   <mark>Declare capabilities on each side, check compatibility at connect/discover time, hard-fail unsupported required features, and degrade optional features with explicit “not supported” errors.</mark>
3. **Compare MCP over stdio vs HTTP for enterprise deployment. When do you choose each?**  
   <mark>Use stdio for local/low-latency co-located tools; use HTTP for networked, scalable, observable, independently deployable services with auth, load balancing, and zero-trust boundaries.</mark>
4. **How do you enforce least-privilege tool access for MCP servers in production?**  
   <mark>Per-tool RBAC/ABAC, scoped service identities, deny-by-default policies, environment/network segmentation, and audit logs that prove who invoked what and why.</mark>
5. **What controls do you implement before allowing a model to call an external tool?**  
   <mark>Intent classification, policy checks, parameter validation, risk scoring, and human approval for high-impact actions before execution.</mark>
6. **How do you secure tool descriptions/annotations, given they can be untrusted input?**  
   <mark>Treat metadata as untrusted content, sanitize/escape rendering, forbid prompt injection from descriptions, and never grant permissions solely from tool-provided annotations.</mark>
7. **How would you implement cancellation, retries, and idempotency for long-running tool calls?**  
   <mark>Use cancellable task handles, retry only idempotent/transient failures with backoff, and pass idempotency keys so duplicate requests do not duplicate side effects.</mark>
8. **How would you trace a single user request across host → MCP client → MCP server → downstream APIs?**  
   <mark>Propagate a correlation ID/span context through every hop, collect structured logs + traces + metrics, and stitch by trace ID in one observability backend.</mark>
9. **What are failure modes when multiple MCP servers expose overlapping tool names, and how do you resolve them?**  
   <mark>Collisions cause wrong-tool dispatch; fix with server-qualified namespaces, deterministic routing rules, and explicit per-agent tool allow-lists.</mark>
10. **How do you version MCP server contracts without breaking existing clients?**  
   <mark>Use additive changes by default, semantic versioning, compatibility windows, capability flags for new behavior, and dual-stack endpoints during migration.</mark>

## 2) Enterprise RAG

1. **Describe your production RAG architecture.**  
   <mark>Ingest/clean/chunk documents, generate embeddings, index sparse+dense stores, retrieve + rerank, synthesize answer with source grounding, then enforce citation and policy checks.</mark>
2. **How do you decide chunk size/overlap for finance/compliance docs?**  
   <mark>Start from semantic section boundaries, tune chunk length for recall/latency, add overlap to preserve context continuity, and validate on a labeled compliance QA set.</mark>
3. **Explain hybrid retrieval and when it beats pure vector search.**  
   <mark>Hybrid combines lexical precision with semantic recall; it outperforms pure vector when queries include exact terms, entities, IDs, dates, or legal phrases.</mark>
4. **How do you evaluate retrieval quality separately from generation quality?**  
   <mark>Measure retrieval with recall@k/MRR/precision@k on judged relevance, and generation with groundedness/correctness/citation metrics on fixed retrieved context.</mark>
5. **What metrics do you track for RAG?**  
   <mark>Recall@k, nDCG/MRR, citation precision/coverage, groundedness rate, answer correctness, latency p95, and cost per accepted answer.</mark>
6. **How do you reduce hallucinations while preserving completeness?**  
   <mark>Strengthen retrieval+rereank, require citation-backed claims, reject low-evidence answers, and use abstain/escalation policies rather than forcing uncertain outputs.</mark>
7. **How do you implement document-level and row-level access control in RAG?**  
   <mark>Attach ACL metadata at index time, filter retrieval by caller identity/tenant, and enforce policy both in retrieval and final post-processing to prevent leakage.</mark>
8. **What is your freshness strategy?**  
   <mark>Event-driven incremental indexing, cache invalidation by document version, scheduled re-embedding for changed corpora, and freshness SLO monitoring.</mark>
9. **How do you handle conflicting sources in grounded answers?**  
   <mark>Show conflict explicitly, rank by source authority/recency, present both citations, and return a qualified conclusion or escalation when conflict remains unresolved.</mark>
10. **How would you design reranking and prove business value?**  
   <mark>Train or configure reranker on domain relevance labels, compare A/B against baseline retrieval, and prove improvements in resolution rate, CSAT, and reduced manual review time.</mark>

## 3) Agentic AI systems

1. **When should workflow be single-shot vs multi-step agentic?**  
   <mark>Use single-shot for low-risk direct responses; use agentic when decomposition, tool orchestration, memory/state, or approvals are needed.</mark>
2. **Planner/executor/critic trade-offs?**  
   <mark>Planner improves decomposition, executor drives deterministic actions, critic raises quality/safety—at the cost of extra latency, complexity, and token spend.</mark>
3. **How do you stop tool loops or runaway costs?**  
   <mark>Set max steps/time/budget, detect repeated tool-call patterns, enforce stop conditions, and fail fast to fallback/human review.</mark>
4. **What guardrails before write actions?**  
   <mark>Schema validation, policy checks, dry-run previews, idempotency keys, approval gates, and immutable audit logs for every side effect.</mark>
5. **How do you model tool selection confidence and fallback?**  
   <mark>Use classifier/rules confidence thresholds; if below threshold, ask clarifying question or route to safe default/human path.</mark>
6. **How do you design HITL approvals for high-risk actions?**  
   <mark>Surface intent, inputs, expected side effects, and rollback plan to approver, then require explicit approve/reject with SLA and reason capture.</mark>
7. **How do you test non-deterministic agents deterministically?**  
   <mark>Freeze prompts/config, mock tools, run golden traces, validate invariants/outcome contracts rather than exact token text.</mark>
8. **How do you capture reproducible traces for debugging?**  
   <mark>Persist prompts, model/config versions, tool I/O, retrieval context, and decision transitions under a single trace/session ID.</mark>

## 4) LLMOps / evaluation / release gating

1. **What should replace legacy hosted eval workflows in 2026 CI/CD?**  
   <mark>Use repository-native evaluation frameworks with versioned test sets, automated assertions, and CI gates instead of deprecated hosted-only eval platforms.</mark>
2. **Describe eval suite design.**  
   <mark>Combine golden business-critical cases, adversarial/safety cases, regression sets for past incidents, and weighted pass criteria tied to risk.</mark>
3. **What must pass before production promotion?**  
   <mark>Quality, groundedness, safety/policy, latency/cost thresholds, and no regressions on critical scenarios.</mark>
4. **How to separate offline gains from online impact?**  
   <mark>Treat offline as eligibility, then validate with controlled online experiments measuring real KPIs (resolution, conversion, deflection, error rate).</mark>
5. **How do you define rollback triggers?**  
   <mark>Predefine trigger thresholds (quality, safety, latency, spend), auto-rollback on breach, and preserve incident snapshots for RCA.</mark>
6. **How do you evaluate safety, policy, and citations together?**  
   <mark>Use multi-axis scorecards where any critical safety/policy failure blocks release even if quality scores are high.</mark>
7. **How do you track model/version drift?**  
   <mark>Continuously monitor score distributions and business KPIs by model/prompt/version, with alerts on statistically significant degradation.</mark>
8. **How do you design canary releases for LLM apps?**  
   <mark>Route a small traffic slice to candidate version, compare guardrail metrics to control, and increase traffic only after stable improvement.</mark>

## 5) Python + ML fundamentals (senior-level)

1. **Where does data leakage happen in sklearn pipelines?**  
   <mark>Leakage often comes from preprocessing before split, target-aware feature engineering, or temporal leaks; prevent using train-only fit inside proper pipeline/CV splits.</mark>
2. **Class weighting vs threshold tuning vs resampling?**  
   <mark>Class weighting adjusts training objective, threshold tuning optimizes business trade-offs post-training, resampling rebalances data—choose via PR curve and cost matrix.</mark>
3. **Classical ML vs neural for tabular enterprise data?**  
   <mark>Classical models usually win on small/medium structured data with interpretability; neural models help with very large, multi-modal, or representation-heavy tasks.</mark>
4. **PyTorch vs TensorFlow decision?**  
   <mark>Prefer PyTorch for research agility/custom loops; prefer TensorFlow/Keras where team relies on mature serving/tooling pipelines and standardized production paths.</mark>
5. **Overfitting diagnosis beyond loss curves?**  
   <mark>Check calibration drift, subgroup errors, confidence histograms, feature attribution instability, and robustness under distribution shifts.</mark>
6. **Reproducible experiments across environments?**  
   <mark>Pin dependencies, version data/features/config, seed randomness, containerize runtime, and log full lineage (code/data/model/artifacts).</mark>

## 6) Vector math + embeddings

1. **Dot product vs cosine similarity differences?**  
   <mark>Dot product is magnitude-sensitive; cosine compares angle only, so rankings diverge when vector norms vary significantly.</mark>
2. **Why normalize vectors in semantic search?**  
   <mark>Normalization removes norm bias, making similarity reflect semantic direction rather than embedding length artifacts.</mark>
3. **ANN trade-offs at scale?**  
   <mark>Lower latency and memory-efficient indexes usually sacrifice some recall; tuning index parameters balances speed, RAM, and relevance quality.</mark>
4. **Choosing embedding dimensions vs cost/quality?**  
   <mark>Higher dimensions can improve nuance but increase storage/latency/cost; pick the smallest dimension that meets target recall/accuracy on eval sets.</mark>
5. **What causes embedding drift and re-embedding triggers?**  
   <mark>Model upgrades, domain language shifts, schema/content changes, or quality drop alerts trigger partial/full re-embedding.</mark>

## 7) Cloud, platform, and production operations

1. **Reference architecture for secure GenAI workloads?**  
   <mark>API gateway + auth, isolated app tier, managed model endpoint, secured retrieval stores, private networking, centralized observability, and policy enforcement plane.</mark>
2. **Tenancy isolation and key management?**  
   <mark>Use tenant-scoped identities/tokens, encrypted data with KMS/Key Vault, per-tenant access policies, and strict secret rotation.</mark>
3. **Which SLOs for AI APIs?**  
   <mark>p95 latency, successful grounded response rate, safety-violation rate, availability, and cost per successful task completion.</mark>
4. **How to observe tokens, tool latency, and cost?**  
   <mark>Emit structured telemetry for prompt/token usage, per-tool timing, and unit economics per request; aggregate by tenant, model, and feature.</mark>
5. **Critical Kubernetes controls for AI services?**  
   <mark>HPA/VPA tuning, readiness/liveness probes, CPU/GPU/memory limits, PDBs, rolling/canary deployments, and node affinity for workload isolation.</mark>
6. **Investigate quality drop with healthy infra metrics?**  
   <mark>Check retrieval relevance, data freshness, prompt/template changes, model version drift, and silent policy/feature-flag changes first.</mark>
7. **Disaster recovery for vector stores and serving?**  
   <mark>Multi-region replication, point-in-time backups, IaC-based environment rebuild, failover runbooks, and periodic DR drills with RTO/RPO validation.</mark>
8. **Compliance artifacts for regulated workloads?**  
   <mark>Threat models, DPIA/PIA, audit trails, model/data lineage, access logs, evaluation evidence, incident reports, and control-mapping documentation.</mark>

## 8) Scenario questions (high-value)

1. **Citations correct but conclusions wrong—root cause plan?**  
   <mark>Isolate whether error is retrieval ranking, synthesis prompt, or reasoning; replay trace, inspect top-k evidence, test reranker/prompt fixes, then add regression case.</mark>
2. **Tool over-calling doubles spend overnight—immediate controls?**  
   <mark>Activate circuit breaker and budget caps, reduce/disable offending tool route, force approval for expensive calls, and ship hotfix with loop guardrails.</mark>
3. **Prompt injection in retrieved docs—hardening steps?**  
   <mark>Sanitize/segment retrieved text, apply instruction boundary rules, enforce allow-list tool policies, and run injection detectors before model context assembly.</mark>
4. **Need lower latency without quality loss—what first?**  
   <mark>Profile end-to-end path, optimize retrieval/reranking cache and parallelism first, then tune model size/decoding only if quality gates remain green.</mark>
5. **Support Azure and AWS for one assistant—architecture boundaries?**  
   <mark>Keep provider-agnostic core (prompts, orchestration, eval, policy), isolate cloud-specific adapters behind interfaces, and standardize telemetry/contracts across both clouds.</mark>
