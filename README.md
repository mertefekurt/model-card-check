# Model Card Check

![Model Card Check cover](assets/readme-cover.svg)

Model Card Check is meant for quick pull-request checks around model governance. It favors explicit rules over a bulky dashboard.

## Code trail

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
```

## Review notes

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `missing-limitations` | high | limitations section is missing | Document failure modes and boundaries. |
| `missing-evaluation` | medium | evaluation details are missing | Add dataset, metric, and benchmark context. |
| `intended-use-unknown` | low | intended use is unclear | Define supported and unsupported use cases. |

## Finding map

![Workflow diagram](assets/readme-diagram.svg)

## Command path

```bash
git clone https://github.com/mertefekurt/model-card-check.git
cd model-card-check
python -m pip install -e ".[dev]"
model-card-check examples/sample.txt
```
