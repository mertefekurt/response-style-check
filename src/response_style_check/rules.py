from __future__ import annotations

from response_style_check.models import Rule

PROJECT_NAME = 'response-style-check'
SUMMARY = (
              'Review assistant response style specs for verbosity, refusal, and escala'
              'tion gaps.'
          )
SAMPLE_RISK = 'verbosity unknown refusal missing escalation none'
SAMPLE_CLEAN = 'verbosity concise refusal policy-aware escalation human'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='missing-refusal',
        severity='high',
        pattern='refusal\\s+(missing|none|unknown)',
        message='refusal handling missing',
        recommendation='define refusal style',
    ),
    Rule(
        code='unknown-verbosity',
        severity='medium',
        pattern='verbosity\\s+(unknown|missing|none)',
        message='verbosity target missing',
        recommendation='define answer length target',
    ),
    Rule(
        code='missing-escalation',
        severity='low',
        pattern='escalation\\s+(none|missing|unknown)',
        message='escalation behavior missing',
        recommendation='define when to hand off',
    ),
)
