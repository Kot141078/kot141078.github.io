# V79 sitemap semantic reconciliation

BASE `9ecb7166b2439b7b6d0b7809515e3ba414a4f2eb`; A `d47a0bbad87141bad48afb2e17464d31b871609f`; B/RELEASE `f7e4a826138b5124924c6e001a56e3895d27b02c`. Reject duplicate loc values before set comparison. Sort exact complete URLs lexicographically by Unicode, encode UTF-8 without BOM and append one LF after every URL including the last.

Before:381 unique /285 Diary; SHA-256 `a7ef0358c1e0e9efbb2c385f44c33eb5affa46abdf2652727276522642b02178`.
After:386 unique /290 Diary; SHA-256 `591d09da0bdab90b7a947b34fe754baf71bed5f413d3ff7dbe691687dfb26f81`. Both match the preparation predictions and actual RELEASE production.

Exactly five additions:

- https://ivankotov.eu/diary/a-profession-can-be-a-foundation-not-a-boundary/
- https://ivankotov.eu/diary/ai-found-the-price-who-counted-the-rest/
- https://ivankotov.eu/diary/claudius-got-an-ai-boss/
- https://ivankotov.eu/diary/the-future-already-has-its-designated-culprit/
- https://ivankotov.eu/diary/the-next-ai-monopoly-may-be-your-history/

Removed URL set: `[]`. No tag, image, JSON or feed member added. All previous publication/book/corpus URLs retained, including Continuity Instrument, C-Preservation, 1=1, Beacon, TAP and CETUS.

Five narrowly inserted ordinary url nodes use the approved post dates as lastmod. Before the standard build, all old XML node bytes and their order were preserved. The standard builder retained those nodes. After source commit A, the unchanged 13-page Git-history updater changed exactly one pre-existing value: homepage `2026-12-08T19:17:36+01:00` → `2026-12-21T21:42:42+01:00`. It came from A's index.html committer timestamp. No invented clock, historical post date or other lastmod was used.

Local/RELEASE sitemap XML is byte-identical, beyond URL-set equality. All three additional sitemap bodies and robots.txt match BASE. No noindex tag route was added. The historical0116 alias remains excluded.
