# Response Style Check

![Response Style Check cover](assets/readme-cover.svg)

## Review intent

Review assistant response style specs for verbosity, refusal, and escalation gaps. The command is intentionally direct so it can sit in a local review, a CI step, or a one-off audit.

| Detail | Value |
| --- | --- |
| Area | operations |
| Entry | `response-style-check` |
| Input | plain text |
| Output | terminal findings, optional JSON |

## Policy flow

![Signal map](assets/readme-diagram.svg)

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `missing-refusal` | high | refusal handling missing | define refusal style |
| `unknown-verbosity` | medium | verbosity target missing | define answer length target |
| `missing-escalation` | low | escalation behavior missing | define when to hand off |

## Local check

```bash
git clone https://github.com/mertefekurt/response-style-check.git
cd response-style-check
python -m pip install -e ".[dev]"
response-style-check examples/sample.txt
```
