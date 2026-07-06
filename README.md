<img src="assets/readme-cover.svg" alt="Response Style Check cover" width="100%" />

# Response Style Check

Review assistant response style specs for verbosity, refusal, and escalation gaps.

![stack](https://img.shields.io/badge/stack-Python-be185d?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-4b5563?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-2563eb?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-16a34a?style=flat-square)

## Workflow

1. Collect the review notes or exported records.
2. Run `response-style-check` against the file.
3. Read the findings in Markdown, or switch to JSON for automation.
4. Fail CI only at the severity level you care about.

## Checks

| Rule | Severity | What it catches |
| --- | --- | --- |
| `missing-refusal` | high | refusal handling missing |
| `unknown-verbosity` | medium | verbosity target missing |
| `missing-escalation` | low | escalation behavior missing |

## Command line

```bash
python -m pip install -e ".[dev]"
response-style-check examples/sample.txt
response-style-check examples/sample.txt --json --fail-on medium
```

## Sample risky input

```text
verbosity unknown refusal missing escalation none
```

## Project shape

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
