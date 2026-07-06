# Response Style Check

Review assistant response style specs for verbosity, refusal, and escalation gaps. The repository is intentionally plain: a small command, a visible rule surface, and enough examples to make the behavior inspectable.

## Project card

<img src="assets/readme-cover.svg" alt="Response Style Check cover" width="100%" />

| Detail | Value |
| --- | --- |
| Area | product operations |
| Command | `response-style-check` |
| Example | `examples/sample.txt` |

## What would make me stop a review

| Stopper | Level | Why it matters |
| --- | --- | --- |
| `missing-refusal` | high | refusal handling missing |
| `unknown-verbosity` | medium | verbosity target missing |
| `missing-escalation` | low | escalation behavior missing |

## Run from a fresh clone

```bash
git clone https://github.com/mertefekurt/response-style-check.git
cd response-style-check
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
response-style-check examples/sample.txt
response-style-check examples/sample.txt --json
```
