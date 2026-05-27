# Repository Structure

```
eu-ai-act-decoders/
│
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── structure.md
│
├── issues/
│   ├── 01-article-26/
│   │   ├── README.md              # Issue summary: obligation cluster, key takeaways
│   │   ├── sources.md             # EUR-Lex citations for every claim in the slides
│   │   ├── templates/
│   │   │   ├── slide_1.html
│   │   │   ├── slide_2.html
│   │   │   ├── slide_3.html
│   │   │   ├── slide_4.html
│   │   │   └── slide_5.html
│   │   └── output/
│   │       ├── article26_decoder_slide_1.png
│   │       ├── article26_decoder_slide_2.png
│   │       ├── article26_decoder_slide_3.png
│   │       ├── article26_decoder_slide_4.png
│   │       └── article26_decoder_slide_5.png
│   │
│   ├── 02-annex-iv/
│   │   ├── README.md
│   │   ├── sources.md
│   │   ├── templates/
│   │   │   ├── carousel_slide_1.html
│   │   │   ├── carousel_slide_2.html
│   │   │   ├── carousel_slide_3.html
│   │   │   ├── carousel_slide_4.html
│   │   │   └── carousel_slide_5.html
│   │   └── output/               # PNG renders (post Playwright build)
│   │
│   ├── 03-article-14/            # Planned
│   ├── 04-article-50/            # Planned
│   ├── 05-article-12/            # Planned
│   ├── 06-article-9/             # Planned
│   ├── 07-article-53/            # Planned
│   ├── 08-annex-iii/             # Planned
│   └── 09-article-13/            # Planned
│
├── templates/
│   └── issue_template/           # Base HTML template for new issues
│       ├── slide_base.html       # Shared CSS + layout foundation
│       └── README.md             # How to fork the base template for a new issue
│
├── build/
│   ├── build_issue.py            # Playwright render script: HTML → PNG (1080×1350)
│   ├── requirements.txt          # Python deps: playwright, pillow
│   └── README.md                 # Build instructions
│
└── .github/
    ├── ISSUE_TEMPLATE/
    │   ├── new_issue_proposal.md  # Template for proposing a new decoder issue
    │   └── citation_fix.md       # Template for reporting a citation error
    └── workflows/
        └── build.yml             # Optional: CI render check on PR (HTML lint + screenshot diff)
```

---

## Naming conventions

- Issue folders: `NN-<slug>` — two-digit zero-padded number + lowercase hyphenated Article/Annex name
- Slide files: `slide_N.html` / `slide_N.png` — N = 1-5
- Sources file: always `sources.md` at the issue root — every EUR-Lex anchor lives here
- Output PNGs: named `<issue-slug>_slide_N.png` for unique filenames when shared externally

## Output spec

- Dimensions: 1080 × 1350 px (4:5 portrait — LinkedIn + Instagram carousel native)
- Format: PNG, minimum 96dpi
- Render tool: Playwright (Chromium headless)
- Build script: `python build/build_issue.py --issue 02`

## Adding a new issue

1. Copy `templates/issue_template/` into `issues/NN-<slug>/`
2. Create `sources.md` with EUR-Lex anchors first — before any visual work
3. Build slides from `slide_base.html`
4. Run `build_issue.py --issue NN` to render PNGs
5. Open PR with templates + output + sources
