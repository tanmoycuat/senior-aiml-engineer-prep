"""Shows a small agentic flow (plan -> retrieve -> score -> decision) with tool allow-list checks."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    question: str
    allowed_tools: tuple[str, ...]


def planner(question: str) -> Task:
    tool_policy = ("retrieve_docs", "calculate_risk_score")
    return Task(question=question, allowed_tools=tool_policy)


def retrieve_docs(question: str) -> str:
    if "control" in question.lower():
        return "Control framework requires dual approval and immutable logs."
    return "No control policy match found."


def calculate_risk_score(finding: str) -> int:
    return 80 if "requires" in finding.lower() else 20


def executor(task: Task) -> dict[str, str | int]:
    if "retrieve_docs" not in task.allowed_tools:
        raise ValueError("Policy violation: retrieve_docs tool not allowed")
    retrieval = retrieve_docs(task.question)

    if "calculate_risk_score" not in task.allowed_tools:
        raise ValueError("Policy violation: calculate_risk_score tool not allowed")
    score = calculate_risk_score(retrieval)

    decision = "escalate" if score >= 70 else "monitor"
    return {"finding": retrieval, "score": score, "decision": decision}


def main() -> None:
    question = "What control applies for high-value journal entry approvals?"
    task = planner(question)
    output = executor(task)
    print("Question:", question)
    print("Agent output:", output)


if __name__ == "__main__":
    main()
