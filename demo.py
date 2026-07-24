from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from agentic_system.workflow import WorkflowExecutor


def main() -> None:
    requirement = "Build a scalable URL shortener service with APIs, persistence, and analytics."
    result = WorkflowExecutor(requirement).execute()
    print("Requirement intent:", result.analysis.intent)
    print("Normalized problem:", result.analysis.normalized_problem)
    print("Ambiguities:")
    for ambiguity in result.analysis.ambiguities:
        print(f"- {ambiguity}")
    print("Tasks:")
    for task in result.tasks:
        print(f"- {task.id}: {task.status}")
    print("Artifacts:")
    for name, path in result.artifacts.items():
        print(f"- {name}: {path}")
    print("Validation:")
    for category, items in result.validation.items():
        print(f"- {category}: {', '.join(items)}")
    print("Risks:")
    for risk in result.risks:
        print(f"- {risk}")
    print("Summary:", result.summary)


if __name__ == "__main__":
    main()
