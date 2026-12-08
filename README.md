# kot141078.github.io

Static user-site repository for `ivankotov.eu`.

## What this is

This repository serves a minimal public entry page for:

- `advanced-global-intelligence`
- `sovereign-entity-recursion`
- `ester-reality-bound`
- `ester-clean-code`

It also includes canonical, identity, authority/evidence, distinctions, and entry layers through:

- `start-here`
- `install-c` / `How to install c`
- `diary`
- `diary archive`
- `diary tags`
- `questions`
- `topics`
- `ai-governance`
- `local-first-ai`
- `long-lived-ai-entities`
- `library`
- `downloads`
- `services`
- `use-cases`
- `contact`
- `about`
- `corpus-map`
- `distinctions`
- `misreadings`
- `c = a + b`
- `L4`
- `Actor Grounding Layer`
- `SER`
- `World Intelligence` — nine reading editions, including Português brasileiro (pt-BR); `world-intelligence.json` is the book/edition source
- `Qubit of Hope — Volume I`
- `Qubit of Hope — Volume II`
- `Qubit of Hope — Volume III`
- `glossary`
- `reading-path`
- `publications`
- `releases`
- `evidence`
- `llms.txt` — compact machine entry
- `llms-full.txt` — extended machine route guide
- `machine-index.json` — typed entry index for all machine layers
- `scientific-corpus-index.json` / `scientific-corpus.jsonld` — normalized authored-corpus projection
- `term-registry.json` / `term-registry.jsonld` — canonical terms and disambiguation boundaries
- `semantic-bridges.json` — evidence-backed cross-corpus routing graph
- `public-repositories.json` — observed public repository inventory
- `install-c.json`
- `diary-index.json`
- `diary-latest.json`
- `diary-tags.json`
- `diary-feed.xml`
- `actor-grounding-layer.json`
- `qubit-of-hope-volume-ii.json`
- `canonical-map.json`
- `works-index.json`
- `library-index.json`
- `downloads-index.json`
- `services.json`
- `use-cases.json`
- `contact.json`
- `about.json`
- `start-here.json`
- `questions.json`
- `topics-index.json`
- `distinctions.json`
- `misreadings.json`
- `humans.txt`

Current site layer: `v1.7` local c-node installation entry layer on top of `v1.6` diary curation/discovery layer `v4.3` on top of the `v1.5` diary engine + archive surfaces layer, `v1.4` diary foundation + visual tightening, `v1.3` AGL + Volume II integration, topics/query-intent layer `v1.0`, services/use-cases/contact layer `v0.9`, library/downloads layer `v0.8`, entry/questions layer `v0.7`, distinctions/misreadings layer `v0.6`, identity/corpus-map layer `v0.5`, authority/evidence layer `v0.4`, and canonical layer `v0.3`.

It is a plain static site: HTML + CSS + JSON/JSON-LD + XML + plain text, with small Python stdlib helpers for generated diary surfaces. There is no package manager, framework, backend, or CMS.

Diary engine surfaces are prepared through plain Markdown source files in `content/diary/`, image folders in `assets/diary/`, the curation config `content/diary/_curation.json`, and the stdlib-only helper `tools/build_diary.py`, which generates `diary/index.html`, `diary/start-here/index.html`, `diary/themes/index.html`, theme pages, `diary/archive/index.html`, `diary/tags/index.html`, per-post pages, `diary-index.json`, `diary-tags.json`, `diary-start-here.json`, `diary-themes.json`, `diary-cornerstones.json`, `diary-tag-map.json`, `diary-feed.xml`, and the home latest-post slot state.

## Primary domain

- Primary custom domain: `ivankotov.eu`
- GitHub Pages source: branch `main`, path `/`

## Canonical, identity, evidence, distinctions, and entry pages

- `index.html`
- `start-here/index.html`
- `install-c/index.html` — How to install c
- `diary/index.html`
- `diary/archive/index.html`
- `diary/tags/index.html`
- `questions/index.html`
- `topics/index.html`
- `ai-governance/index.html`
- `local-first-ai/index.html`
- `long-lived-ai-entities/index.html`
- `library/index.html`
- `downloads/index.html`
- `services/index.html`
- `use-cases/index.html`
- `contact/index.html`
- `about/index.html`
- `corpus-map/index.html`
- `distinctions/index.html`
- `misreadings/index.html`
- `advanced-global-intelligence/index.html`
- `c-a-plus-b/index.html`
- `l4/index.html`
- `actor-grounding-layer/index.html`
- `ser/index.html`
- `qubit-of-hope/index.html` — Qubit of Hope trilogy hub
- `qubit-of-hope-volume-i/index.html` — Volume I reading page
- `qubit-of-hope-volume-ii/index.html` — Volume II reading page
- `qubit-of-hope-volume-iii/index.html` — Volume III reading page
- `glossary/index.html`
- `reading-path/index.html`
- `publications/index.html`
- `releases/index.html`
- `evidence/index.html`

## Machine-readable layer

- `llms.txt` — compact machine-facing routing guide
- `llms-full.txt` — extended route-by-route machine guide
- `machine-index.json` — primary structured machine entry
- `scientific-corpus-index.json` — normalized stable-shape projection of the heterogeneous legacy works index
- `scientific-corpus.jsonld` — Schema.org linked-data projection of the normalized authored corpus
- `term-registry.json` — canonical terms, aliases, non-equivalents, sources, and source hashes
- `term-registry.jsonld` — Schema.org DefinedTermSet projection
- `semantic-bridges.json` — explicit and implicit evidence-backed cross-corpus bridges
- `public-repositories.json` — machine-readable inventory of 18 observed public repositories
- `schemas/` — JSON Schema 2020-12 contracts for the generated machine layer
- `install-c.json` — machine-readable How to install c entry
- `diary-index.json` — machine-readable diary archive index
- `diary-latest.json` — machine-readable latest diary slot state
- `diary-tags.json` — machine-readable diary tag index
- `diary-feed.xml` — machine-readable RSS feed for the diary archive
- `actor-grounding-layer.json` — machine-readable grounding layer node
- `qubit-of-hope.json` — Volume I edition, cover, format and audio metadata
- `qubit-of-hope-volume-ii.json` — Volume II edition, cover, format and audio metadata
- `qubit-of-hope-volume-iii.json` — Volume III edition, cover, format and audio metadata
- `canonical-map.json` — canonical term and node map
- `works-index.json` — machine-readable public works index
- `library-index.json` — machine-readable primary source index
- `downloads-index.json` — machine-readable release and download surface index
- `services.json` — machine-readable practical review directions
- `use-cases.json` — machine-readable practical situations map
- `contact.json` — machine-readable public contact anchors
- `about.json` — machine-readable author identity and work entry points
- `start-here.json` — machine-readable first-pass entry sequence
- `questions.json` — machine-readable basic question layer
- `topics-index.json` — machine-readable topic and query-intent layer
- `distinctions.json` — machine-readable distinction list
- `misreadings.json` — machine-readable misreading corrections
- `humans.txt` — human-oriented author/site summary

## Updating content

1. Edit the static files in the repository root or canonical subdirectories.
2. For diary content changes, update `content/diary/` and `assets/diary/`, then run `python tools/build_diary.py` before committing.
3. For machine-layer changes, edit the sources in `content/machine/`, then run `python tools/build_machine_layer.py` and `python tools/check_machine_readability.py`.
4. Keep dates, versions, links, and role labels aligned with the public mirrors and the already published site layer; do not invent biographical, semantic, or release metadata.
5. Keep the site dry: glossary, reading path, identity, corpus map, distinctions, entry, works, releases, and evidence only where they add a real navigation or verification function.
6. Commit changes on `main`.
7. Push to `origin`.

## Secondary domain

`advancedglobalintelligence.eu` is not connected as a second GitHub Pages custom domain.

Use the redirect plan in `REDIRECT_PLAN_ADVANCEDGLOBALINTELLIGENCE_EU.md` and configure a manual `301` redirect in OVH to:

`https://ivankotov.eu/advanced-global-intelligence/`

<!-- MOT-C-V0-1:BEGIN -->
## MOT-c v0.1 — motivational formation and custody

- Human page: https://ivankotov.eu/publications/motivational-formation-c-v0-1/
- Version DOI: https://doi.org/10.5281/zenodo.22060517
- Concept DOI: https://doi.org/10.5281/zenodo.22060516
- Machine JSON: https://ivankotov.eu/publications/motivational-formation-c-v0-1/files/machine/index.json
- Schema.org JSON-LD: https://ivankotov.eu/publications/motivational-formation-c-v0-1/files/schema.org.jsonld
- GitHub corpus entry: https://github.com/Kot141078/advanced-global-intelligence/tree/mot-c-v0.1/publications/motivational-formation-c-v0-1
- GitHub release: https://github.com/Kot141078/advanced-global-intelligence/releases/tag/mot-c-v0.1
- Direct EN PDF: https://zenodo.org/records/22060517/files/MOT_c_Foundation_Theory_v0_1_EN.pdf?download=1
- Direct RU PDF: https://zenodo.org/records/22060517/files/MOT_c_Foundation_Theory_v0_1_RU.pdf?download=1
- Complete ZIP: https://zenodo.org/records/22060517/files/MOT_c_v0_1_ZENODO_22060517_FINAL.zip?download=1
- Core boundary: reward != preference != task != mandate != goal != motive != obligation != authority.
- Social boundary: the payer of computation does not automatically own the motive; a motive does not automatically create a right to another participant's resources.
- Claim ceiling: no proof of consciousness, phenomenal desire, free will, legal personhood, universal motives or automatic external authority.
<!-- MOT-C-V0-1:END -->

<!-- CI-V1-0-0:BEGIN -->
## Continuity Instrument publication bridge — 25 October 2026

The [CI v1.0.0 publication page](https://ivankotov.eu/publications/continuity-instrument-v1-0-0/) explains the purpose, input/output contract, 40/10/10-minute synthetic example, corpus relationships, evidence limits and component rights. It links all seven academic PDFs (six English, one Russian), original source and the complete verified archive.

- Published version: [10.5281/zenodo.23651305](https://doi.org/10.5281/zenodo.23651305); all versions: [10.5281/zenodo.23651304](https://doi.org/10.5281/zenodo.23651304).
- Source version `1.0.0`, build `_02`; editorial edition `academic-pdf-2`.
- Source and exact artifact mirror: [publications/continuity-instrument-v1-0-0](https://github.com/Kot141078/advanced-global-intelligence/tree/main/publications/continuity-instrument-v1-0-0).
- Citation and canonical published metadata: [CITATION.cff](https://raw.githubusercontent.com/Kot141078/advanced-global-intelligence/main/publications/continuity-instrument-v1-0-0/CITATION.cff), [PUBLICATION_RECORD.json](https://raw.githubusercontent.com/Kot141078/advanced-global-intelligence/main/publications/continuity-instrument-v1-0-0/PUBLICATION_RECORD.json), [codemeta.json](https://raw.githubusercontent.com/Kot141078/advanced-global-intelligence/main/publications/continuity-instrument-v1-0-0/codemeta.json).
- Local discovery metadata: [publications/continuity-instrument-v1-0-0/publication.json](publications/continuity-instrument-v1-0-0/publication.json) and [schema.org.jsonld](publications/continuity-instrument-v1-0-0/schema.org.jsonld).
- Rights: [component scope](https://github.com/Kot141078/advanced-global-intelligence/blob/main/publications/continuity-instrument-v1-0-0/LICENSES.md); text CC BY 4.0 with stated exceptions, implementation and specified components reserved, PDF 04 mixed rights.

Publication, source and PDF metadata are linked through the existing Publications, Library, Downloads, Releases, Corpus map and machine-index routes. The frozen package is not rewritten. Real-subject and evaluator qualification remain `NOT_ESTABLISHED`; R157 is synthetic predecessor evidence, and R160/R161 remain negative.

Machine sources were updated in `works-index.json`, `canonical-map.json` and `content/machine/semantic-bridges.json`; generated projections are maintained by `tools/build_machine_layer.py`. Run `python tools/run_machine_readability_gate.py` before publishing changes.

<!-- CI-V1-0-0:END -->

## CETUS. The Unfinished — Volume I

Science-fiction book by Ivan Kotov, published 2026-12-03; Russian original and eight translations, 33 chapters each. Package 1.0; distribution v1.0.0. © Ivan Kotov. All rights reserved.

- Human page and all five formats in nine languages: https://ivankotov.eu/cetus/
- Machine metadata: https://ivankotov.eu/cetus.json
- Audiobooks on Internet Archive in [Russian](https://archive.org/details/cetus-volume-1-audiobook-ru), [English](https://archive.org/details/cetus-volume-1-audiobook-en) and [French](https://archive.org/details/cetus-volume-1-audiobook-fr).
- Version DOI: https://doi.org/10.5281/zenodo.24775971
- Concept DOI: https://doi.org/10.5281/zenodo.24775970
- GitHub machine entry: https://raw.githubusercontent.com/Kot141078/cetus-volume-i/v1.0.0/MACHINE_ENTRY.md
- Canonical Russian Markdown: https://raw.githubusercontent.com/Kot141078/cetus-volume-i/v1.0.0/editions/ru/md/CETUS_VOLUME_I_RU_FINAL.md
- English Markdown: https://raw.githubusercontent.com/Kot141078/cetus-volume-i/v1.0.0/editions/en/md/CETUS_THE_UNFINISHED_EN_CLEAN_v1_0.md

Edit the CETUS sources and `works-index.json`, then run `python tools/build_machine_layer.py`. Commit changed HTML before running `python tools/run_machine_readability_gate.py` so sitemap dates use full Git history. Review and commit expected generated changes, then repeat the full gate and require a clean tree before pushing.
