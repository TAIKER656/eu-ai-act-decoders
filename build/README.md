# Build pipeline — EU AI Act Decoder Series

## Setup

```bash
pip install -r requirements.txt
# Playwright via brew or npm — see Playwright docs
```

## Build one issue

```bash
python3 build_issue.py ../config/issue_NN_topic.yaml ../issues/NN-topic/templates/
```

Generates 5 HTML files. Render to PNG via Playwright (separate step).

## Pre-publish checklist

Before pushing rendered carousels to LinkedIn or committing to repo:

1. EUR-Lex verify every Article/Annex citation (via `eur-lex-verify` skill or manual WebFetch)
2. Run `pre-publish-self-audit` skill — output verification table
3. Peer name spelling — check against `feedback_peer_name_verification.md`
4. Bilingual leak scan — `lang-scan` skill (no PL words in EN draft, no EN in PL draft)
5. Brand check — Audit-in-a-Box™ trademark, eucomplyhub.com domain, NO em-dash overuse

Plus mama: zero tolerance for peer-facing publish without verification table shown.

## Output spec

- 1080 × 1350 PNG (4:5 portrait — LinkedIn + Instagram carousel native)
- 5 slides per issue
- Eucomplyhub brand colors (--emerald #10b981 + --amber #f59e0b)
- Inter font family
