# Pre-Launch Checklist — `eu-ai-act-decoders` repo

Run this before `gh repo create TAIKER656/eu-ai-act-decoders --public`.

---

## 1. Peer-architect names — verify spelling

These names appear in README.md acknowledgments. Confirm before pushing.

| Name in README | Verify against |
|----------------|---------------|
| Adefila Adeyinka (PolicyGuard AI) | LinkedIn profile URL or prior DM thread |
| Hlias Staurou (NOUS) | LinkedIn profile — confirm "Hlias" not "Elias" |
| Naimat ullah (Velos) | LinkedIn profile — confirm "ullah" lowercase |
| Yaseen (ARCS) | LinkedIn profile — confirm single name + company |

Action: open each LinkedIn profile tab before pushing. One wrong spelling on a public repo = credibility hit.

---

## 2. EUR-Lex anchors — verify all Article references in README

Run each Article reference through EUR-Lex source before first publish.

| Claim in README | EUR-Lex check URL |
|----------------|-------------------|
| Art. 26 universal (1)(2)(3)(5)(6)(12) + conditional (4)(7)(8)(9)(10)(11) | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689 → Article 26 |
| Art. 14(1)(2)(3)(4)(5) | Same — Article 14 |
| Art. 50(1)(2)(3)(4) | Same — Article 50 |
| Art. 12(1)(2)(3)(4) | Same — Article 12 |
| Art. 9(1)-(9) | Same — Article 9 |
| Art. 53(1)(2)(3) | Same — Article 53 |
| Art. 13(1)(2)(3) | Same — Article 13 |

Note: Article 26 cluster verified Sr 27.05.2026 — universal (1)(2)(3)(5)(6)(12), conditional (4)(7)(8)(9)(10)(11). Previous "(1)(2)(4)(5)(6)(11)" was wrong cluster used pre-27.05 — DO NOT propagate. Issues 03-09 paragraph counts are placeholder — verify each before publishing.

---

## 3. Repo settings — before making public

- [ ] Repo name: `eu-ai-act-decoders` (all lowercase, hyphenated)
- [ ] Visibility: **public** (OSS peer signal — must be public)
- [ ] Description: `Plain-language EU AI Act breakdowns — EUR-Lex anchored, built openly.`
- [ ] Topics/tags to add:
  - `eu-ai-act`
  - `compliance`
  - `artificial-intelligence`
  - `regulation`
  - `open-source`
  - `audit`
  - `deployer-obligations`
  - `carousel`

---

## 4. Files to confirm present before `gh repo create`

- [ ] `README.md` — hero, issues table, peer cluster, eucomplyhub.com link
- [ ] `CONTRIBUTING.md` — EUR-Lex anchor rule
- [ ] `LICENSE` — MIT, Copyright 2026 Piotr Reder
- [ ] `structure.md` — directory layout
- [ ] `issues/01-article-26/` — 5 PNGs in `output/`, `sources.md`
- [ ] `issues/02-annex-iv/` — 5 HTML templates in `templates/` + sources.md (output pending Playwright render)
- [ ] `build/build_issue.py` + `build/requirements.txt`

---

## 5. Issue #01 assets

- [ ] 5 PNGs from `/Users/piotrreder/Desktop/article26_decoder_carousel/` copied to `issues/01-article-26/output/`
- [ ] `sources.md` created for Issue #01 with verified Art. 26 paragraph anchors
- [ ] `README.md` for Issue #01 (3-5 lines: what this issue covers, key obligations)

---

## 6. Issue #02 assets

- [ ] 5 HTML templates from `/Users/piotrreder/Desktop/Claude/decoder_series/templates/` copied to `issues/02-annex-iv/templates/`
- [ ] Playwright render run — 5 PNGs in `issues/02-annex-iv/output/`
- [ ] `sources.md` created for Issue #02 with Annex IV section references

---

## 7. Brand consistency check

- [ ] `Audit-in-a-Box™` — trademark symbol present (not "Audit in a Box" or "Audit-in-a-Box")
- [ ] Domain: `eucomplyhub.com` — not `.eu`, not `eucomplyhub.io`
- [ ] No "leverage", "delve", "unleash" in any file

---

## 8. First commit message

```
feat: initial repo structure + Issue 01 (Article 26) + Issue 02 templates (Annex IV)

EUR-Lex anchored. Built openly alongside Audit-in-a-Box™ launch 5 June 2026.
```

---

## 9. Post-create actions

- [ ] Pin repo on TAIKER656 GitHub profile
- [ ] Add repo link to eucomplyhub.com (footer or dedicated /resources page)
- [ ] LinkedIn post: announce repo creation (link to README) — use as Audit-in-a-Box™ launch signal
- [ ] DM peer-architect cluster with repo link (Naimat, Adefila, Hlias, Yaseen)

---

## Estimated time to ready

- Pre-push checks (peer names + EUR-Lex): 15 min
- Asset copy + Issue #01 README + sources.md: 20 min
- `gh repo create` + push: 5 min
- LinkedIn post: 10 min

Total: ~50 min of user-work.
