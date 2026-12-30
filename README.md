# Senior AI/ML Engineer Prep (3 Months)

This folder is a hands-on prep repository scaffold for roles requiring:

- Model Context Protocol (MCP)
- Agentic AI systems
- Enterprise RAG
- Python + MLOps/LLMOps
- Docker + Kubernetes readiness
- AWS/Azure certification alignment

## Structure

```text
senior-aiml-engineer-prep/
  00-ml-core/
  01-enterprise-rag/
  02-mcp/
  03-agentic/
  04-llmops/
  Dockerfile
  docker-compose.yml
  requirements.txt
```

## 12-week program

1. **Weeks 1-2 (Python + ML Core)**  
   Python, pandas/NumPy/sklearn refresh, PyTorch/TensorFlow basics, metrics.
2. **Weeks 3-5 (Enterprise RAG)**  
   Hybrid retrieval, reranking, grounded citations, vector indexes.
3. **Weeks 6-8 (Agentic + MCP)**  
   Build MCP servers/clients over stdio + HTTP, secure tools, tracing.
4. **Weeks 9-10 (LLMOps + Platform)**  
   Evaluation gates, regression checks, Docker/K8s packaging, CI/CD.
5. **Weeks 11-12 (Certification + Capstone)**  
   Prepare for the **current** role-relevant Azure AI certification and/or the **current** AWS ML certification track, then ship a production-style capstone.

> Keep certifications fresh: verify active exam names/objectives directly on Microsoft Learn and AWS Training before starting this phase.

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Run examples:

```bash
python 00-ml-core\sklearn_refresh.py
python 00-ml-core\pytorch_tensorflow_refresh.py
python 00-ml-core\vector_interview_prep.py
python 01-enterprise-rag\rag_with_citations.py
python 03-agentic\simple_agent_workflow.py
python 04-llmops\eval_gate.py
```

## Program descriptions

| Program | What it does |
|---|---|
| `00-ml-core\sklearn_refresh.py` | Trains and evaluates a scikit-learn logistic regression baseline with core classification metrics. |
| `00-ml-core\pytorch_tensorflow_refresh.py` | Runs small forward-pass demos in PyTorch and TensorFlow to compare fundamentals. |
| `00-ml-core\vector_interview_prep.py` | Demonstrates dot product, cosine similarity, and top-k vector retrieval. |
| `01-enterprise-rag\rag_with_citations.py` | Performs hybrid retrieval scoring and prints citation-grounded top results. |
| `02-mcp\stdio_mcp_server.py` | Implements a minimal MCP server over stdio with a finance lookup tool. |
| `02-mcp\http_mcp_server.py` | Implements a minimal MCP-style HTTP server with auth check and tool handling. |
| `03-agentic\simple_agent_workflow.py` | Shows a basic agent pipeline with tool-policy checks and risk decisioning. |
| `04-llmops\eval_gate.py` | Applies an evaluation gate using citation and keyword coverage checks. |

## Topic-focused interview prep

- **scikit-learn refresh** (`00-ml-core\sklearn_refresh.py`)  
  End-to-end classification flow: split, scale, train, evaluate, confusion matrix.
- **PyTorch/TensorFlow refresh** (`00-ml-core\pytorch_tensorflow_refresh.py`)  
  Minimal forward-pass and parameter inspection for both frameworks (when installed).
- **Vector interview prep** (`00-ml-core\vector_interview_prep.py`)  
  Dot product, cosine similarity, and top-k retrieval from a mini vector index.

## Why we use each library/framework

| Library / framework | Why we use it in this repo | Interview angle to explain |
|---|---|---|
| **scikit-learn** | Fast baseline for classical ML with strong preprocessing + metrics tooling. | “I start with a reliable baseline before moving to deep learning.” |
| **NumPy** | Core vector/matrix operations used in similarity and ML math. | “I can reason about embeddings and retrieval numerically.” |
| **PyTorch** | Flexible deep learning framework, great for custom research/training loops. | “Best when I need model-level control and experimentation speed.” |
| **TensorFlow/Keras** | Production-friendly deep learning stack with mature deployment paths. | “Useful for standardized pipelines and serving integration.” |
| **FastAPI** | Lightweight API layer to expose MCP-style HTTP endpoints quickly. | “Lets me ship typed, testable AI service interfaces.” |
| **Pydantic** | Runtime request/response validation for safer AI APIs and tool contracts. | “Guards input quality and reduces production failures.” |
| **Uvicorn** | ASGI server for running FastAPI in dev/prod-like setups. | “Simple path from local testing to container deployment.” |
| **Docker** | Reproducible environment for local and CI execution. | “Eliminates ‘works on my machine’ issues for ML systems.” |
| **Kubernetes (target platform)** | Scales and operates model/API workloads with health checks and rollouts. | “I can deploy AI workloads reliably under production constraints.” |

For enterprise builds, this foundation maps directly to vector DB integrations, reranking, observability, and evaluation gates.

HTTP MCP server:

```bash
uvicorn 02-mcp.http_mcp_server:app --host 0.0.0.0 --port 8000
```

Then test:

```bash
curl -X POST http://127.0.0.1:8000/mcp ^
  -H "Content-Type: application/json" ^
  -d "{\"method\":\"tools/list\",\"params\":{}}"
```

## Useful links

- [Scikit-learn (sklearn) vs PyTorch vs TensorFlow](https://pythonresources.com/guides/scikit-learn-vs-pytorch-vs-tensorflow/)
- [Latest interview questions (2026)](docs/latest-interview-questions-2026.md)
- [Latest interview answers (2026, yellow-highlighted)](docs/latest-interview-answers-2026.md)

## Interview-facing outcomes

- Build and consume MCP servers (stdio + HTTP).
- Implement RAG with citations and deterministic retrieval scoring.
- Build an agentic workflow with explicit tool permissions.
- Gate responses with quality checks before deployment.
- Containerize examples for local and Kubernetes deployment paths.
