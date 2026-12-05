from __future__ import annotations

import hashlib
import json
import unittest
from xml.etree import ElementTree as ET

from build_audiobook_rss import ATOM, ITUNES, ROOT, render_feed


NS = {"atom": ATOM, "itunes": ITUNES}


class AudiobookRSSTest(unittest.TestCase):
    def setUp(self) -> None:
        self.metadata = {
            "title": "Свет & 世界",
            "author": "Example Author",
            "description": "Пролог <序言> & эпилог",
            "language": "zh-CN",
            "copyright": "© Example Author",
            "book_url": "https://example.org/book/",
            "cover_url": "https://example.org/cover.png",
            "published_at": "2026-11-22T10:44:42Z",
            "explicit": False,
            "tracks": [
                {"number": 0, "title": "序言 & вступление", "url": "https://example.org/00.mp3",
                 "bytes": 4096, "duration_seconds": 39.51},
                {"number": 1, "title": "Эпилог <结束语>", "url": "https://example.org/01.mp3",
                 "bytes": 8192, "duration_seconds": 42.39},
            ],
        }

    def render(self) -> bytes:
        return render_feed("test-book", "zh-cn", self.metadata)

    def test_utf8_escaping_and_deterministic_output(self) -> None:
        url = "https://example.org/%E5%BA%8F%E8%A8%80.mp3?edition=zh-CN&track=00"
        self.metadata["tracks"][0]["url"] = url
        data = self.render()
        self.assertEqual(data, self.render())
        self.assertTrue(data.startswith(b'<?xml version="1.0" encoding="UTF-8"?>'))
        self.assertIn("序言 &amp; вступление".encode(), data)
        self.assertIn("Эпилог &lt;结束语&gt;".encode(), data)
        self.assertIn(url.replace("&", "&amp;").encode(), data)
        root = ET.fromstring(data)
        self.assertEqual(root.get("version"), "2.0")
        self.assertEqual(root.findtext("channel/description"), self.metadata["description"])
        self.assertEqual(root.find("channel/item/enclosure").get("url"), url)
        self.assertEqual(
            [x.text for x in root.findall("channel/item/title")],
            [x["title"] for x in self.metadata["tracks"]],
        )

    def test_serial_order_enclosures_and_one_release_timestamp(self) -> None:
        channel = ET.fromstring(self.render()).find("channel")
        self.assertEqual(channel.findtext("itunes:type", namespaces=NS), "serial")
        self.assertEqual(channel.find("atom:link", NS).get("href"),
                         "https://ivankotov.eu/rss/test-book/zh-cn.xml")
        items = channel.findall("item")
        self.assertEqual([x.findtext("itunes:episode", namespaces=NS) for x in items], ["1", "2"])
        self.assertEqual([x.findtext("itunes:duration", namespaces=NS) for x in items], ["40", "42"])
        self.assertEqual({x.findtext("pubDate") for x in items}, {"Sun, 22 Nov 2026 10:44:42 +0000"})
        for item, track in zip(items, self.metadata["tracks"]):
            self.assertEqual(item.find("enclosure").attrib, {
                "url": track["url"], "length": str(track["bytes"]), "type": "audio/mpeg",
            })

    def test_guid_survives_title_and_enclosure_updates(self) -> None:
        before = [e.text for e in ET.fromstring(self.render()).findall("channel/item/guid")]
        self.metadata["title"] = "New title"
        self.metadata["tracks"][0].update(title="New episode title", url="https://example.org/updated.mp3")
        after = [e.text for e in ET.fromstring(self.render()).findall("channel/item/guid")]
        self.assertEqual(before, after)
        self.assertEqual(len(set(after)), 2)
        other = ET.fromstring(render_feed("other-book", "zh-cn", self.metadata))
        self.assertTrue(set(after).isdisjoint(e.text for e in other.findall("channel/item/guid")))

    def test_gap_and_repeated_number_are_rejected(self) -> None:
        for bad_number in (0, 2):
            with self.subTest(number=bad_number):
                self.metadata["tracks"][1]["number"] = bad_number
                with self.assertRaisesRegex(ValueError, "consecutive track number"):
                    self.render()

    def test_repeated_and_non_https_enclosures_are_rejected(self) -> None:
        self.metadata["tracks"][1]["url"] = self.metadata["tracks"][0]["url"]
        with self.assertRaisesRegex(ValueError, "repeats an enclosure"):
            self.render()
        self.metadata["tracks"][1]["url"] = "http://example.org/01.mp3"
        with self.assertRaisesRegex(ValueError, "HTTPS URL"):
            self.render()

    def test_adds_owner_only_when_public_address_is_configured(self) -> None:
        self.assertIsNone(ET.fromstring(self.render()).find("channel/itunes:owner", NS))
        self.metadata["owner_email"] = "podcasts@example.org"
        result = ET.fromstring(self.render())
        self.assertEqual(result.findtext("channel/itunes:owner/itunes:email", namespaces=NS),
                         "podcasts@example.org")

    def test_unexpected_metadata_fields_are_rejected(self) -> None:
        self.metadata["tracks"][0]["private_notes"] = "example"
        with self.assertRaisesRegex(ValueError, "unexpected or missing fields"):
            self.render()

    def test_english_pilot_is_one_complete_book(self) -> None:
        source = ROOT / "content/audiobooks/world-intelligence/en-gb.json"
        config = json.loads(source.read_text(encoding="utf-8"))
        data = render_feed("world-intelligence", "en-gb", config)
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         "0d3402a919ba872873801868eab2b0ca8bd18ef320500f8f3d4eaaf23be8d415")
        root = ET.fromstring(data)
        self.assertEqual(root.findtext("channel/language"), "en-GB")
        items = root.findall("channel/item")
        self.assertEqual(len(items), 24)
        self.assertEqual([x.findtext("itunes:episode", namespaces=NS) for x in items],
                         [str(n) for n in range(1, 25)])
        self.assertEqual(len({x.findtext("guid") for x in items}), 24)
        self.assertTrue(items[0].findtext("title").startswith("Prologue. "))
        self.assertTrue(items[-1].findtext("title").startswith("Epilogue. "))

    def test_world_intelligence_has_nine_complete_feeds_with_unique_guids(self) -> None:
        languages = {"en-GB", "ru", "fr-FR", "de", "es", "nl-NL", "it-IT", "zh-CN", "pt-BR"}
        locales = {language.lower() for language in languages}
        configs = ROOT / "content/audiobooks/world-intelligence"
        feeds = ROOT / "rss/world-intelligence"
        self.assertEqual({path.stem for path in configs.glob("*.json")}, locales)
        self.assertEqual({path.stem for path in feeds.glob("*.xml")}, locales)

        guids = []
        for language in sorted(languages):
            with self.subTest(language=language):
                path = feeds / f"{language.lower()}.xml"
                channel = ET.parse(path).getroot().find("channel")
                self.assertEqual(channel.findtext("language"), language)
                self.assertEqual(channel.findtext("itunes:type", namespaces=NS), "serial")
                items = channel.findall("item")
                self.assertEqual([item.findtext("itunes:episode", namespaces=NS) for item in items],
                                 [str(n) for n in range(1, 25)])
                for item in items:
                    guid = item.find("guid")
                    self.assertIsNotNone(guid)
                    self.assertEqual(guid.get("isPermaLink"), "false")
                    self.assertTrue(guid.text and guid.text.startswith("urn:uuid:"))
                    guids.append(guid.text)
        self.assertEqual(len(set(guids)), 216)


if __name__ == "__main__":
    unittest.main(verbosity=2)
