# Sources — Issue #02: Annex IV Decoder

**Last verified:** Sr 27.05.2026 01:05 CEST against EUR-Lex Regulation (EU) 2024/1689 Annex IV

---

## Primary sources

- **EUR-Lex consolidated text:** https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689
- **artificialintelligenceact.eu Annex IV:** https://artificialintelligenceact.eu/annex/4/

---

## Annex IV total structure

**Total main sections: 9**

Section 2 has 8 subsections: (a), (b), (c), (d), (e), (f), (g), (h).

---

## Slide 1 — Hook

Claim: "9 sections. What you demand from your provider — before signing."

- **Source:** Annex IV — Technical documentation referred to in Article 11(1)
- **9 sections verified** via EUR-Lex section enumeration

---

## Slide 2 — Mandatory sections (all 9 universal)

| Section | Claim | EUR-Lex anchor |
|---|---|---|
| §1 | System description + intended purpose | Annex IV(1) — "A general description of the AI system" |
| §2 | Development methodology (a-h subsections) | Annex IV(2) — "A detailed description of the elements of the AI system" |
| §3 | Monitoring + control | Annex IV(3) — "Detailed information about the monitoring, functioning and control of the AI system" |
| §4 | Performance metric appropriateness | Annex IV(4) — "A description... of the appropriateness of the performance metrics" |
| §5 | Risk management (per Article 9) | Annex IV(5) — "A detailed description of the risk management system in accordance with Article 9" |
| §7 | Standards applied | Annex IV(7) — "List of harmonised standards applied" + custom solution rationale if none |

---

## Slide 3 — Hot zones (where audits break)

| Section | Anchor | EUR-Lex verbatim |
|---|---|---|
| §2(f) | Pre-determined changes | "a detailed description of pre-determined changes to the AI system and its performance, together with all the relevant information related to the technical solutions adopted" |
| §2(g) | Validation + test logs | "the validation and testing procedures used, including information about the validation and testing data used and their main characteristics; metrics used to measure accuracy, robustness" + "test logs and all test reports dated and signed by the responsible persons" |
| §6 | Lifecycle changes | "A description of relevant changes made by the provider to the system through its lifecycle" |
| §8 | EU Declaration of Conformity | "A copy of the EU declaration of conformity referred to in Article 47" — 10-year retention per Article 47(3) |
| §9 | Post-market monitoring | "A detailed description of the system in place to evaluate the AI system performance in the post-market phase" + monitoring plan per Article 72(3) |

Plus mama: peer-architect anchor — Hlias Staurou's "verified envelope" thesis maps directly to §2(f) + §2(g) + §6 (verifiable provenance chain). Per Hlias review Cz 28.05: "verifiable provenance chain" not "documentation chain" — the latter reads against his "verifiable evidence over documentation" framing.

---

## Slide 4 — Deployer demand letter (mid-market B2B SaaS)

| Bucket | Sections | Rationale |
|---|---|---|
| Always demand | §1, §2(a-h), §3, §7, §8 | Baseline — provider MUST produce, NIE deployable without |
| Pre-deployment evidence | §2(f), §2(g), §6, §9 | Audit-time hot zones — changes + tests + lifecycle + monitoring |
| Provider internal-only | §4, §5 | Provider's compliance asset — may share excerpts on request |

Plus mama: Annex IV §2(h) covers cybersecurity within §2 development methodology (NIE standalone section).

---

## Slide 5 — CTA

No factual claims. Brand + call-to-action only.

---

## Verification log

- 27.05.2026 01:05 CEST: All 9 sections verified via EUR-Lex WebFetch
- 27.05.2026 01:05 CEST: §2 subsections (a-h) verified — 8 subsections confirmed
- 27.05.2026 01:05 CEST: §2(f) + §2(g) + §6 verbatim quotes captured
- 27.05.2026 01:18 CEST: Bilingual leak fix applied to Slide 4 ("NIE deployable bez" → "Not deployable without these documents")
- 28.05.2026 07:50 CEST: Merit re-audit pre-publish (Lex + sushegaad) — 2 Slide-2 errors caught + fixed:
  - §5 "5-step lifecycle risk process" → "4 steps per Art. 9(2)(a)-(d): identify, evaluate, monitor, mitigate" (EUR-Lex Art. 9(2) enumerates 4 lettered steps, NOT 5)
  - §7 "(ISO 42001, NIST AI RMF)" labeled as harmonised standards → corrected. Harmonised standards = references published in OJEU per Reg (EU) 1025/2012 (Art. 40). ISO/IEC 42001 + NIST AI RMF are NOT harmonised standards; they may count as "other relevant standards" only where no harmonised standard applies.
  - LinkedIn post body was CLEAN on both (no "5-step" / no ISO-NIST-as-harmonised claim).

---

## Pre-Sr 27.05 errors caught (do not propagate)

During config drafting (pre-EUR-Lex verify), 4 wrong section assignments:
- ❌ §4 = risk management → real §5
- ❌ §5 = lifecycle changes → real §6
- ❌ §8 = performance evaluation → real §9 (post-market monitoring)
- ❌ §9 = cybersecurity → real §2(h) (subsection within §2)

All fixed before render. Plus mama: HARD RULE EUR-Lex verify saved 4 errors from propagating.

---

## Known limitations

- Annex IV applies to **providers** of high-risk AI. **Deployers** request these documents from providers — they do not produce them.
- Article 26 (deployer obligations) references Annex IV indirectly via Article 16 (provider obligations).
- Section 6 (lifecycle changes) requires ongoing updates throughout system deployment — NIE one-time.
- Provider may redact §2(g) test logs for trade-secret reasons — deployers typically receive summary metrics, NIE raw logs.
