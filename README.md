# EU AI Act Decoder Series

**Plain-language breakdowns of the EU AI Act — built openly, anchored to EUR-Lex, no fluff.**

Each issue is a 5-slide carousel: one Article or Annex, one obligation cluster, one concrete takeaway per slide.
Built by a practitioner building [Audit-in-a-Box™](https://eucomplyhub.com) — live work, not theoretical.

---

## What is this

The EU AI Act (Regulation (EU) 2024/1689) runs 458 pages. Most practitioners are not reading all 458 pages.
This repo breaks down the parts that matter operationally — deployer obligations, transparency requirements, technical documentation — into formats you can actually use.

Nine issues planned. All primary citations verified against EUR-Lex source before publish.

---

## Issues

| # | Subject | Articles / Annex | Status | Format |
|---|---------|-----------------|--------|--------|
| 01 | Article 26 — Deployer Obligations | Art. 26 universal (1)(2)(3)(5)(6)(12) + conditional (4)(7)(8)(9)(10)(11) | **PUBLISHED** | 5 × PNG carousel |
| 02 | Annex IV — Technical Documentation | Annex IV | **IN PRODUCTION** | 5 × HTML → PNG |
| 03 | Article 14 — Human Oversight | Art. 14(1)(2)(3)(4)(5) | Planned | — |
| 04 | Article 50 — Transparency Obligations | Art. 50(1)(2)(3)(4) | Planned | — |
| 05 | Article 12 — Record-Keeping | Art. 12(1)(2)(3)(4) | Planned | — |
| 06 | Article 9 — Risk Management System | Art. 9(1)-(9) | Planned | — |
| 07 | Article 53 — GPAI Model Obligations | Art. 53(1)(2)(3) | Planned | — |
| 08 | Annex III — High-Risk Use Cases | Annex III (1)-(8) | Planned | — |
| 09 | Article 13 — Transparency & Instructions | Art. 13(1)(2)(3) | Planned | — |

All article references verified against:
- [EUR-Lex — Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
- [artificialintelligenceact.eu](https://artificialintelligenceact.eu)

---

## How to use

**For practitioners:**
- Download the PNG carousels from `/issues/NN-article-XX/output/` — post directly to LinkedIn, use in training decks.
- Check `/issues/NN-article-XX/sources.md` for the EUR-Lex citations behind each slide.

**For builders:**
- HTML source templates are in `/issues/NN-article-XX/templates/` — modify, render with Playwright, ship.
- Build script: `python build/build_issue.py --issue 02`

**For auditors:**
- Each issue maps obligations to audit evidence. Use the obligation clusters as a checklist starting point.

---

## Repository structure

See [`structure.md`](structure.md) for the full proposed layout.

---

## Contribute

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Short version: bring a EUR-Lex citation, not an opinion.

---

## Peer-architect cluster

Work in progress shaped in dialogue with:

- **Adefila Adeyinka** (PolicyGuard AI) — *"two ends of the evidence chain"*
- **Hlias Staurou** (NOUS) — *"verified envelope / two halves of the same audit trail"*
- **Naimat ullah** (Velos) — *"compliance theater vs operational truth"*
- **Yaseen** (ARCS) — runtime rules engine

If you're building in this space and want to exchange notes, open an issue or reach out directly.

---

## Built openly for

**[Audit-in-a-Box™](https://eucomplyhub.com)** — structured EU AI Act compliance audits for deployers.
Launching 5 June 2026. Built at eucomplyhub.com.

---

## License

MIT — see [`LICENSE`](LICENSE).

Copyright 2026 Piotr Reder (TAIKER656)
