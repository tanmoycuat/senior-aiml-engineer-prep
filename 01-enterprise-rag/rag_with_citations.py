"""Builds a simple hybrid-retrieval RAG example and prints top results with source citations."""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Iterable


TOKEN_RE = re.compile(r"[a-zA-Z0-9]+")


@dataclass(frozen=True)
class Document:
    doc_id: str
    source: str
    text: str


def tokenize(text: str) -> list[str]:
    return [token.lower() for token in TOKEN_RE.findall(text)]


def term_frequency(tokens: Iterable[str]) -> Counter[str]:
    return Counter(tokens)


def cosine_similarity(left: Counter[str], right: Counter[str]) -> float:
    common_terms = set(left).intersection(right)
    numerator = sum(left[t] * right[t] for t in common_terms)
    left_norm = math.sqrt(sum(v * v for v in left.values()))
    right_norm = math.sqrt(sum(v * v for v in right.values()))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


def keyword_overlap_score(query_tokens: set[str], doc_tokens: set[str]) -> float:
    if not query_tokens:
        return 0.0
    overlap = len(query_tokens.intersection(doc_tokens))
    return overlap / len(query_tokens)


def hybrid_score(query: str, document: Document) -> float:
    query_tokens = tokenize(query)
    doc_tokens = tokenize(document.text)
    tf_query = term_frequency(query_tokens)
    tf_doc = term_frequency(doc_tokens)
    dense_like_score = cosine_similarity(tf_query, tf_doc)
    sparse_like_score = keyword_overlap_score(set(query_tokens), set(doc_tokens))
    return 0.6 * dense_like_score + 0.4 * sparse_like_score


def retrieve_with_citations(query: str, docs: list[Document], top_k: int = 2) -> list[tuple[Document, float]]:
    ranked = sorted(((doc, hybrid_score(query, doc)) for doc in docs), key=lambda x: x[1], reverse=True)
    return ranked[:top_k]


def main() -> None:
    docs = [
        Document(
            doc_id="doc-1",
            source="finance_policy_v3.pdf#p12",
            text="Revenue recognition is approved only when obligations are satisfied and evidence is complete.",
        ),
        Document(
            doc_id="doc-2",
            source="ops_manual_q4.md#controls",
            text="Every journal entry above threshold requires dual approval and immutable audit logging.",
        ),
        Document(
            doc_id="doc-3",
            source="engineering_notes.md#rag",
            text="Hybrid retrieval combines vector similarity and keyword match to improve recall in enterprise search.",
        ),
    ]

    question = "How do we improve enterprise retrieval quality with citations?"
    hits = retrieve_with_citations(question, docs, top_k=2)

    print(f"Question: {question}\n")
    print("Top results with citations:")
    for rank, (doc, score) in enumerate(hits, start=1):
        print(f"{rank}. score={score:.3f} source={doc.source}")
        print(f"   text: {doc.text}")


if __name__ == "__main__":
    main()
