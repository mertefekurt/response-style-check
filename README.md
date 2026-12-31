# response-style-check

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check response-style-check`. This repository is archived.

Review assistant response style specs for verbosity, refusal, and escalation gaps.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `missing-refusal` | high | Refusal handling missing | Define refusal style |
| `unknown-verbosity` | medium | Verbosity target missing | Define answer length target |
| `missing-escalation` | low | Escalation behavior missing | Define when to hand off |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/response-style-check.git
cd response-style-check
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
verbosity unknown refusal missing escalation none
```

```bash
response-style-check examples/sample.txt
```

```text
# response-style-check report

risk level: **high**
score: `9`
records scanned: `1`

## Findings

- **high** `missing-refusal` in `line:1`: refusal handling missing
  - recommendation: define refusal style
- **medium** `unknown-verbosity` in `line:1`: verbosity target missing
  - recommendation: define answer length target
- **low** `missing-escalation` in `line:1`: escalation behavior missing
  - recommendation: define when to hand off
```

A record that passes every check looks like this:

```text
verbosity concise refusal policy-aware escalation human
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/response_style_check/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
