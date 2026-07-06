# Model Card Check

![Model Card Check cover](assets/readme-cover.svg)

Lint model cards for missing evaluation, limitations, and intended-use sections. In practice it is a narrow guardrail for model evaluation, traces, retrieval, and prompt review: one command, a concrete report, and very little ceremony.

## Model Card Check catches

- `missing-limitations` (high): limitations section is missing. Fix: Document failure modes and boundaries..
- `missing-evaluation` (medium): evaluation details are missing. Fix: Add dataset, metric, and benchmark context..
- `intended-use-unknown` (low): intended use is unclear. Fix: Define supported and unsupported use cases..

## A normal pass

```bash
git clone https://github.com/mertefekurt/model-card-check.git
cd model-card-check
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
model-card-check examples/sample.txt
model-card-check examples/sample.txt --json
```

The input can be text, JSON, JSONL, or CSV. Use `--json` when another script needs the result instead of a Markdown report.

## A deliberately bad line

```text

```

## Maintainer loop

```bash
ruff check .
pytest
python -m model_card_check --help
```
