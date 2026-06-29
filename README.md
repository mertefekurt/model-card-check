# model-card-check

`model-card-check` is a small local CLI that lint model cards for missing evaluation, limitations, and intended-use sections.

## Why it is useful

Model cards are useful only when they describe behavior and boundaries. This CLI checks markdown model cards for common missing pieces.

## Key features

- reads text, JSON, JSONL, or CSV inputs
- returns Markdown or JSON reports
- supports severity-based CI exit codes
- keeps all checks deterministic and offline
- includes focused rules for this project:
- `missing-limitations`: limitations section is missing
- `missing-evaluation`: evaluation details are missing
- `intended-use-unknown`: intended use is unclear

## Installation

```bash
python -m pip install -e ".[dev]"
```

## Usage

```bash
model-card-check examples/sample.txt
model-card-check examples/sample.txt --json
model-card-check path/to/input.txt --fail-on medium --out report.md
python -m model_card_check --help
```

Example input:

```text
# Model Card
Accuracy 92%. Limitations missing. Intended use unknown.
```

## CLI options

```text
model-card-check INPUT [--format auto|text|jsonl|csv|json] [--json]
             [--fail-on low|medium|high] [--out PATH]
```

`INPUT` is any model card markdown. The tool exits with code `2` when findings meet the selected
threshold, which makes it easy to use in GitHub Actions or release checks.

## Workflow

```mermaid
flowchart LR
    A[input file] --> B[format reader]
    B --> C[project-specific rules]
    C --> D[risk score]
    D --> E[Markdown or JSON report]
```

## Tests

```bash
ruff check .
pytest
python -m model_card_check --help
```

## License

MIT
