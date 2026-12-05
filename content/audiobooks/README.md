# Audiobook RSS

GitHub Pages serves the committed XML from `main`. The [World Intelligence book page](https://ivankotov.eu/world-intelligence/) lists the nine feeds in the language cards and advertises them through RSS discovery links. The [machine-readable book data](https://ivankotov.eu/world-intelligence.json) exposes `audiobook.rss_url` where supplied.

| Language | World Intelligence feed |
| --- | --- |
| en-GB | [World Intelligence](https://ivankotov.eu/rss/world-intelligence/en-gb.xml) |
| ru | [Всемирный интеллект](https://ivankotov.eu/rss/world-intelligence/ru.xml) |
| fr-FR | [Intelligence mondiale](https://ivankotov.eu/rss/world-intelligence/fr-fr.xml) |
| de | [Weltintelligenz](https://ivankotov.eu/rss/world-intelligence/de.xml) |
| es | [Inteligencia Mundial](https://ivankotov.eu/rss/world-intelligence/es.xml) |
| nl-NL | [Wereldintelligentie](https://ivankotov.eu/rss/world-intelligence/nl-nl.xml) |
| it-IT | [Intelligenza mondiale](https://ivankotov.eu/rss/world-intelligence/it-it.xml) |
| zh-CN | [世界智能](https://ivankotov.eu/rss/world-intelligence/zh-cn.xml) |
| pt-BR | [Inteligência mundial](https://ivankotov.eu/rss/world-intelligence/pt-br.xml) |

## Add an edition

1. Add `content/audiobooks/<book-slug>/<language-tag-in-lowercase>.json` using [the English edition](world-intelligence/en-gb.json) as the example. Supply the published title, author, description, rights notice, language, book URL, square cover URL, release timestamp with its time zone and explicit-content flag. The file contains public metadata only.
2. Add every track in listening order. Start `number` at zero and use contiguous integers. Supply the title, public HTTPS MP3 URL, exact `bytes` and measured `duration_seconds`. Use the original archive.org download URLs for World Intelligence. Verify anonymous HEAD, byte-range and full SHA-256 for each original. The feed path is `rss/<book-slug>/<lowercase-language-tag>.xml`.
3. Build and verify with Python 3.10 or later from the repository root.

   ```sh
   python tools/build_audiobook_rss.py
   python tools/build_audiobook_rss.py --check
   python -B tools/test_audiobook_rss.py
   ```

4. Commit the public JSON and generated XML together. Add a localized edition link and an RSS discovery link to the book page. For pages managed by `tools/update_page_lastmod.py`, commit the page before running that command and commit the resulting sitemap update separately. Run `python tools/run_machine_readability_gate.py` and review the diff before merging.

Each World Intelligence feed is a serial with one season. The prologue is episode 1 and the epilogue is episode 24. The test suite checks all nine editions and global uniqueness of the 216 episode GUIDs. GUIDs are derived from the permanent book slug, feed language and track number. Keep those identifiers stable when correcting titles, audio URLs or metadata. The duration tag is rounded to the nearest second.

Use the documented release timestamp for a book released as a batch. The 24 tracks in each edition share the timestamp of their official audio release. YouTube sorts RSS episodes by release date and may not resolve ties in reading order. After import, inspect the playlist from prologue to epilogue. The podcast details in Studio offer a default video order setting. [English audio release](https://github.com/Kot141078/world-intelligence/releases/tag/audiobook-en-v1.0.0) · [YouTube episode order](https://support.google.com/youtube/answer/13525207) · [Studio podcast details](https://support.google.com/youtube/answer/13973017)

## YouTube ownership

When the publisher has approved a public mailbox for this purpose, add it as `owner_email` to the public JSON and regenerate the XML. YouTube Studio sends its ownership code to the feed email address. The nine World Intelligence feeds publish the approved owner contact and disclose ElevenLabs synthetic narration. [YouTube RSS connection](https://support.google.com/youtube/answer/13973017)
