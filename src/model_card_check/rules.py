from __future__ import annotations

from model_card_check.models import Rule

PROJECT_NAME = 'model-card-check'
DESCRIPTION = 'Lint model cards for missing evaluation, limitations, and intended-use sections.'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "service", "dataset", "route", "metric", "field", "path")
HIGH_SAMPLE = '# Model Card\nAccuracy 92%. Limitations missing. Intended use unknown.'
MEDIUM_SAMPLE = '\\b(no eval|evaluation missing|metrics missing)\\b'
CLEAN_SAMPLE = (
                   '# Model Card\n## Intended use\n## Evaluation\n## Limitations\n## Safety cons'
                   'iderations'
               )

RULES = (
    Rule(
        code='missing-limitations',
        severity='high',
        pattern='\\b(limitations missing|no limitations|known limitations unknown)\\b',
        message='limitations section is missing',
        recommendation='Document failure modes and boundaries.',
    ),
    Rule(
        code='missing-evaluation',
        severity='medium',
        pattern='\\b(no eval|evaluation missing|metrics missing)\\b',
        message='evaluation details are missing',
        recommendation='Add dataset, metric, and benchmark context.',
    ),
    Rule(
        code='intended-use-unknown',
        severity='low',
        pattern='\\b(intended use unknown|usage unknown)\\b',
        message='intended use is unclear',
        recommendation='Define supported and unsupported use cases.',
    ),
)
