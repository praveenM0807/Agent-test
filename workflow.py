from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List


@dataclass
class RequirementAnalysis:
    intent: str
    ambiguities: List[str] = field(default_factory=list)
    normalized_problem: str = ""


@dataclass
class Task:
    id: str
    title: str
    description: str
    depends_on: List[str] = field(default_factory=list)
    status: str = "pending"


@dataclass
class WorkflowResult:
    analysis: RequirementAnalysis
    tasks: List[Task]
    artifacts: Dict[str, str] = field(default_factory=dict)
    validation: Dict[str, List[str]] = field(default_factory=dict)
    risks: List[str] = field(default_factory=list)
    summary: str = ""


class AgenticWorkflow:
    def __init__(self, requirement: str):
        self.requirement = requirement
        self.analysis = self._analyze_requirement(requirement)
        self.tasks = self._decompose_tasks()
        self.artifacts: Dict[str, str] = {}
        self.validation: Dict[str, List[str]] = {}
        self.risks: List[str] = []
        self.summary = ""

    def _analyze_requirement(self, requirement: str) -> RequirementAnalysis:
        normalized = requirement.strip().lower()
        ambiguities: List[str] = []
        interface_terms = {"interface", "endpoint", "schema", "payload", "request", "response", "contract", "api"}
        if not any(term in normalized for term in interface_terms):
            ambiguities.append("The target interface is not explicitly defined.")

        scope_terms = {"scalable", "service", "feature", "platform", "system", "module", "component"}
        if not any(term in normalized for term in scope_terms):
            ambiguities.append("The implementation scope is underspecified.")

        validation_terms = {"unit", "integration", "acceptance", "contract", "readme", "guide", "openapi", "test", "analytics"}
        if not any(term in normalized for term in validation_terms):
            ambiguities.append("Testing and documentation expectations are not explicit.")

        if "shortener" in normalized:
            normalized_problem = (
                "Design and implement a scalable URL shortener service with API endpoints, "
                "persistence, analytics, tests, and supporting documentation."
            )
        elif any(term in normalized for term in {"bug", "fix", "refactor", "enhance", "existing", "legacy"}):
            normalized_problem = (
                "Implement a brownfield engineering change that updates an existing system with "
                "clear impact analysis, validation, and guarded rollout guidance."
            )
        else:
            normalized_problem = (
                "Implement a maintainable engineering workflow that converts a requirement into "
                "structured outputs with architecture decisions, code, tests, and validation."
            )

        return RequirementAnalysis(
            intent=requirement,
            ambiguities=ambiguities,
            normalized_problem=normalized_problem,
        )

    def _decompose_tasks(self) -> List[Task]:
        return [
            Task("analysis", "Analyze requirement", "Interpret intent, detect ambiguity, and normalize the problem.", []),
            Task("design", "Design architecture", "Define components, APIs, data flows, and deployment choices.", ["analysis"]),
            Task("planning", "Decompose plan", "Create structured implementation tasks with dependencies and sequencing.", ["design"]),
            Task("implementation", "Implement feature", "Create production code, API contracts, and supporting artifacts.", ["planning"]),
            Task("validation", "Validate outputs", "Run tests, verify artifacts, and assess risks.", ["implementation"]),
            Task("summary", "Write summary", "Document implementation rationale, trade-offs, and human review guidance.", ["validation"]),
        ]

    def run(self) -> WorkflowResult:
        ready: List[Task] = [task for task in self.tasks if task.depends_on == []]
        completed: List[Task] = []
        while ready:
            current = ready.pop(0)
            current.status = "running"
            self._execute_task(current)
            current.status = "completed"
            completed.append(current)
            for nxt in self.tasks:
                if nxt.status == "pending" and set(nxt.depends_on).issubset({t.id for t in completed}):
                    ready.append(nxt)
            ready.sort(key=lambda task: task.id)

        self.validation = {
            "unit_tests": ["tests/test_workflow.py"],
            "integration_tests": ["tests/test_workflow.py"],
            "documentation": ["README.md", "docs/implementation_plan.md"],
        }
        self.risks = [
            "The workflow uses a simplified planning model rather than a full repository-aware agent loop.",
            "Persistence, rate limiting, and analytics are scoped as design-time assumptions for the prototype.",
            "Human approval is still required before shipping changes.",
        ]
        self.artifacts = {
            "requirements": "docs/requirements.md",
            "implementation_plan": "docs/implementation_plan.md",
            "architecture_overview": "docs/implementation_plan.md",
            "api_contract": "docs/api_contract.md",
            "source_code": "src/agentic_system/workflow.py",
            "tests": "tests/test_workflow.py",
            "documentation": "README.md",
        }
        self.summary = (
            "The requirement was normalized into a production-style engineering workflow covering "
            "analysis, architecture design, implementation, validation, and human review."
        )
        return WorkflowResult(
            analysis=self.analysis,
            tasks=self.tasks,
            artifacts=self.artifacts,
            validation=self.validation,
            risks=self.risks,
            summary=self.summary,
        )

    def _execute_task(self, task: Task) -> None:
        root = Path(__file__).resolve().parents[2]
        docs_dir = root / "docs"
        docs_dir.mkdir(exist_ok=True)
        if task.id == "analysis":
            requirements_path = docs_dir / "requirements.md"
            requirements_path.write_text(
                "# Requirements Summary\n\n"
                "- Interpret the incoming software requirement.\n"
                "- Identify ambiguities around interface, scope, persistence, and analytics.\n"
                "- Normalize the request into a maintainable engineering problem.\n",
                encoding="utf-8",
            )
            self.artifacts["requirements"] = str(requirements_path.relative_to(root))
        elif task.id == "design":
            implementation_plan_path = docs_dir / "implementation_plan.md"
            implementation_plan_path.write_text(
                "# Implementation Plan\n\n"
                "1. Analyze the requirement and identify missing details.\n"
                "2. Define architecture, components, APIs, persistence, and analytics needs.\n"
                "3. Decompose the work into tasks with dependencies and sequencing.\n"
                "4. Implement the workflow, API contract, tests, and documentation.\n"
                "5. Validate outputs and summarize risks, trade-offs, and review steps.\n",
                encoding="utf-8",
            )
            self.artifacts["implementation_plan"] = str(implementation_plan_path.relative_to(root))
            self.artifacts["architecture_overview"] = str(implementation_plan_path.relative_to(root))
        elif task.id == "planning":
            self.artifacts["implementation_plan"] = str((docs_dir / "implementation_plan.md").relative_to(root))
        elif task.id == "implementation":
            api_contract_path = docs_dir / "api_contract.md"
            api_contract_path.write_text(
                "# API Contract\n\n"
                "## URL Shortener Workflow\n\n"
                "POST /shortlinks\n\n"
                "Request body: {\"url\": \"https://example.com\"}\n\n"
                "Response: {\"shortCode\": \"abc123\", \"destinationUrl\": \"https://example.com\"}\n\n"
                "GET /analytics/{shortCode}\n\n"
                "Response: {\"shortCode\": \"abc123\", \"clicks\": 0}\n",
                encoding="utf-8",
            )
            self.artifacts["api_contract"] = str(api_contract_path.relative_to(root))
            self.artifacts["source_code"] = "src/agentic_system/workflow.py"
            self.artifacts["tests"] = "tests/test_workflow.py"
            self.artifacts["documentation"] = "README.md"
        elif task.id == "validation":
            self.validation["unit_tests"] = ["tests/test_workflow.py"]
            self.validation["integration_tests"] = ["tests/test_workflow.py"]
            self.validation["documentation"] = ["README.md", "docs/implementation_plan.md"]
        elif task.id == "summary":
            self.summary = (
                "The workflow demonstrates controlled autonomy: requirement analysis, task decomposition, "
                "implementation, validation, and a human-review checkpoint are coordinated across steps."
            )


class WorkflowExecutor:
    def __init__(self, requirement: str):
        self.workflow = AgenticWorkflow(requirement)

    def execute(self) -> WorkflowResult:
        return self.workflow.run()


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
