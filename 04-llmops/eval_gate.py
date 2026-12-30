"""Runs a simple LLMOps quality gate using citation presence and keyword-coverage thresholds."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EvalCase:
    question: str
    answer: str
    expected_keywords: tuple[str, ...]


def has_citation(answer: str) -> bool:
    return "[" in answer and "]" in answer


def keyword_coverage(answer: str, expected_keywords: tuple[str, ...]) -> float:
    lower_answer = answer.lower()
    matched = sum(1 for keyword in expected_keywords if keyword.lower() in lower_answer)
    if not expected_keywords:
        return 1.0
    return matched / len(expected_keywords)


def evaluate_case(case: EvalCase) -> dict[str, float | bool]:
    citation_ok = has_citation(case.answer)
    coverage = keyword_coverage(case.answer, case.expected_keywords)
    passed = citation_ok and coverage >= 0.7
    return {"citation_ok": citation_ok, "coverage": coverage, "passed": passed}


def main() -> None:
    case = EvalCase(
        question="What are controls for high value transactions?",
        answer="Controls for high value transactions require dual approval and immutable logs [finance_policy_v3.pdf#p12].",
        expected_keywords=("dual approval", "immutable logs", "controls"),
    )
    result = evaluate_case(case)
    print("Evaluation result:", result)


if __name__ == "__main__":
    main()
