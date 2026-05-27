# Contributing to EU AI Act Decoder Series

This repo runs on one rule: **bring a EUR-Lex citation, not an opinion.**

---

## What contributions are welcome

**High value:**
- Corrections to obligation mappings — if a slide mis-anchors an Article cluster, open an issue with the exact EUR-Lex paragraph reference
- Translation to other EU languages (FR, DE, PL, ES) — same structure, verified citations in target language
- Additional evidence mapping — what auditors actually look for when testing compliance with a given Article
- Build tooling improvements — faster Playwright render, better PNG output, CI/CD for the build pipeline

**Accepted with caveats:**
- New issue proposals (Articles / Annexes not yet in the roadmap) — open an issue first, outline the obligation cluster, confirm EUR-Lex anchors before building
- Visual design improvements — keep the 1080×1350 format, keep the slide count at 5 per issue

**Not accepted:**
- Slides without Article-level EUR-Lex anchors
- Interpretive claims presented as legal fact
- Content that has not been verified against the current consolidated text of Regulation (EU) 2024/1689

---

## Citation standard

Every factual claim in a slide must trace back to a specific Article, paragraph, and subparagraph in the EU AI Act.

Primary sources:
- **EUR-Lex:** https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689
- **artificialintelligenceact.eu:** https://artificialintelligenceact.eu

Format in `sources.md` for each issue:
```
Art. 26(1) — deployer obligation to follow instructions for use + technical/organisational measures
Art. 26(2) — human oversight assignment (natural persons with competence, training, authority)
Art. 26(6) — automatically-generated log retention ≥6 months
```

Do not cite secondary commentary or legal blog posts as primary source. If you disagree with an interpretation, reference the recitals (Recital 58, etc.) directly.

---

## Process

1. **Open an issue** describing what you want to add or fix, with the EUR-Lex anchor
2. Fork the repo, work in a branch named `issue-NN-<topic>` or `fix-<slug>`
3. Submit a PR with:
   - Updated or new HTML template(s) in the correct `/issues/NN-*/templates/` folder
   - Updated `sources.md` with citations
   - If adding a new issue: a `sources.md` file before any visual work is reviewed
4. PR will be reviewed for citation accuracy before merge

---

## Attribution

Contributors are credited in the issue's `sources.md` and in the PR merge commit.
If your work shapes the framing of a slide, it will be noted in the issue README.

No CLA required. MIT license applies to all contributions.

---

## Questions

Open a GitHub issue with the `question` label or reach out via [eucomplyhub.com](https://eucomplyhub.com).
