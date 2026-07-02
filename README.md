# response-style-check

> Review assistant response style specs for verbosity, refusal, and escalation gaps.

## Risk note Overview

Review assistant response style specs for verbosity, refusal, and escalation gaps. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 24

Accepts assistant style spec. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 24

```bash
python -m pip install -e ".[dev]"
response-style-check examples/sample.txt
response-style-check examples/sample.txt --json --fail-on medium
python -m response_style_check --help
```

## Rule Surface 24

| Rule | Severity | Meaning |
|---|---:|---|
| `missing-refusal` | high | refusal handling missing |
| `unknown-verbosity` | medium | verbosity target missing |
| `missing-escalation` | low | escalation behavior missing |

## Validation Notes 24

```bash
ruff check .
pytest
python -m response_style_check --help
```

Example risky input:

```text
verbosity unknown refusal missing escalation none
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.
