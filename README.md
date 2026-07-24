# Agentic SDLC Prototype

This prototype demonstrates an end-to-end workflow that turns a software requirement into a reviewable engineering outcome.

## What it demonstrates

- Requirement understanding and ambiguity detection
- Structured task decomposition with dependencies
- Multi-step workflow orchestration with cross-step coordination
- Generation of implementation, API, test, and documentation artifacts
- Validation and risk reporting

## Mandatory use case

The workflow is exercised with the requirement:

> Build a scalable URL shortener service with APIs, persistence, and analytics.

The prototype analyzes the requirement, decomposes the work into a dependency-aware task graph, and generates supporting engineering artifacts.

## Install and run

Create a virtual environment and install the package in editable mode with development dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

Run the workflow and tests:

```bash
python demo.py
python -m pytest -q
```
Install the package and use the CLI entry point:

```bash
pip install -e .
agentic-workflow
```
## Architecture overview

See [docs/architecture_overview.md](docs/architecture_overview.md) for the component model and execution flow.

## Example scenarios

See [docs/example_scenarios.md](docs/example_scenarios.md) for greenfield, brownfield, and ambiguous examples.

## Testing approach

See [docs/testing_approach.md](docs/testing_approach.md) for the validation and risk-control strategy.

## Generated artifacts

- [docs/requirements.md](docs/requirements.md)
- [docs/implementation_plan.md](docs/implementation_plan.md)
- [docs/api_contract.md](docs/api_contract.md)
- [docs/architecture_overview.md](docs/architecture_overview.md)
- [tests/test_workflow.py](tests/test_workflow.py)
- [README.md](README.md)
