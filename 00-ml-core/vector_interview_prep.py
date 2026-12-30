"""Demonstrates vector math and cosine top-k retrieval for interview-style embedding questions."""

from __future__ import annotations

import math
from typing import Iterable


def dot(a: Iterable[float], b: Iterable[float]) -> float:
    left = list(a)
    right = list(b)
    if len(left) != len(right):
        raise ValueError("Vectors must have the same dimension")
    return sum(x * y for x, y in zip(left, right))


def norm(v: Iterable[float]) -> float:
    vals = list(v)
    return math.sqrt(sum(x * x for x in vals))


def cosine_similarity(a: Iterable[float], b: Iterable[float]) -> float:
    denominator = norm(a) * norm(b)
    if denominator == 0:
        return 0.0
    return dot(a, b) / denominator


def top_k_by_cosine(query: list[float], vectors: dict[str, list[float]], k: int = 2) -> list[tuple[str, float]]:
    scored = [(key, cosine_similarity(query, value)) for key, value in vectors.items()]
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:k]


def main() -> None:
    query = [0.9, 0.1, 0.1]
    index = {
        "doc_a_finance_controls": [0.8, 0.2, 0.1],
        "doc_b_kubernetes": [0.1, 0.9, 0.1],
        "doc_c_mcp_servers": [0.7, 0.1, 0.2],
    }

    print("Vector interview checks")
    print("dot(query, doc_a):", round(dot(query, index["doc_a_finance_controls"]), 4))
    print("cosine(query, doc_a):", round(cosine_similarity(query, index["doc_a_finance_controls"]), 4))

    print("\nTop-2 nearest vectors:")
    for name, score in top_k_by_cosine(query, index, k=2):
        print(f"- {name}: {score:.4f}")


if __name__ == "__main__":
    main()
