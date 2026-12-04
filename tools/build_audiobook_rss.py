"""Build the static RSS feeds from public audiobook metadata."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import uuid
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://ivankotov.eu"
GUID_NAMESPACE = uuid.uuid5(uuid.NAMESPACE_DNS, "ivankotov.eu")
ATOM = "http://www.w3.org/2005/Atom"
ITUNES = "http://www.itunes.com/dtds/podcast-1.0.dtd"
CONTENT = "http://purl.org/rss/1.0/modules/content/"

ET.register_namespace("atom", ATOM)
ET.register_namespace("itunes", ITUNES)

BOOK_FIELDS = {
    "title", "author", "language", "description", "copyright", "book_url",
    "cover_url", "published_at", "explicit", "tracks",
}
TRACK_FIELDS = {"number", "title", "url", "bytes", "duration_seconds"}


def required_text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be nonempty text")
    return value


def public_https(value: object, field: str) -> str:
    url = required_text(value, field)
    parsed = urlsplit(url)
    if (
        parsed.scheme != "https"
        or not parsed.hostname
        or parsed.username is not None
        or parsed.password is not None
        or "#" in url
        or "\\" in url
        or not url.isascii()
        or any(ord(char) <= 32 or ord(char) == 127 for char in url)
    ):
        raise ValueError(f"{field} must be an absolute, ASCII-encoded public HTTPS URL")
    return url


def add_text(parent: ET.Element, tag: str, value: str) -> None:
    ET.SubElement(parent, tag).text = value


def feed_path(book: str, locale: str) -> Path:
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", book):
        raise ValueError("the book directory must be a lowercase URL slug")
    if not re.fullmatch(r"[a-z]{2,3}(?:-[a-z0-9]{2,8})*", locale):
        raise ValueError("the metadata filename must use a lowercase language tag")
    return Path("rss", book, f"{locale}.xml")


def render_feed(book: str, locale: str, metadata: dict) -> bytes:
    path = feed_path(book, locale)
    if not isinstance(metadata, dict) or not BOOK_FIELDS <= metadata.keys() <= BOOK_FIELDS | {"owner_email"}:
        raise ValueError("expected only the documented public audiobook metadata fields")
    if required_text(metadata["language"], "language").lower() != locale:
        raise ValueError("the language tag must match the metadata filename")
    if type(metadata["explicit"]) is not bool:
        raise ValueError("explicit must be true or false")

    published = datetime.fromisoformat(required_text(metadata["published_at"], "published_at").replace("Z", "+00:00"))
    if published.utcoffset() is None:
        raise ValueError("published_at must include a time zone")
    pub_date = format_datetime(published.astimezone(timezone.utc))
    book_url = public_https(metadata["book_url"], "book_url")
    cover_url = public_https(metadata["cover_url"], "cover_url")

    rss = ET.Element("rss", {"version": "2.0", "xmlns:content": CONTENT})
    channel = ET.SubElement(rss, "channel")
    for field in ("title", "description", "language", "copyright"):
        add_text(channel, field, required_text(metadata[field], field))
    add_text(channel, "link", book_url)
    add_text(channel, "pubDate", pub_date)
    ET.SubElement(channel, f"{{{ATOM}}}link", {
        "href": f"{ORIGIN}/{path.as_posix()}", "rel": "self", "type": "application/rss+xml",
    })

    image = ET.SubElement(channel, "image")
    add_text(image, "url", cover_url)
    add_text(image, "title", metadata["title"])
    add_text(image, "link", book_url)
    ET.SubElement(channel, f"{{{ITUNES}}}image", {"href": cover_url})
    author = required_text(metadata["author"], "author")
    add_text(channel, f"{{{ITUNES}}}author", author)
    add_text(channel, f"{{{ITUNES}}}type", "serial")
    add_text(channel, f"{{{ITUNES}}}explicit", str(metadata["explicit"]).lower())
    arts = ET.SubElement(channel, f"{{{ITUNES}}}category", {"text": "Arts"})
    ET.SubElement(arts, f"{{{ITUNES}}}category", {"text": "Books"})

    if "owner_email" in metadata:
        email = required_text(metadata["owner_email"], "owner_email")
        if not re.fullmatch(r"[^@\s<>&]+@[^@\s<>&]+\.[^@\s<>&]+", email):
            raise ValueError("owner_email must be a single public email address")
        owner = ET.SubElement(channel, f"{{{ITUNES}}}owner")
        add_text(owner, f"{{{ITUNES}}}name", author)
        add_text(owner, f"{{{ITUNES}}}email", email)

    tracks = metadata["tracks"]
    if not isinstance(tracks, list) or not tracks:
        raise ValueError("tracks must be a nonempty list")
    enclosures = set()
    for number, track in enumerate(tracks):
        if not isinstance(track, dict) or track.keys() != TRACK_FIELDS:
            raise ValueError(f"track {number} has unexpected or missing fields")
        if type(track["number"]) is not int or track["number"] != number:
            raise ValueError(f"expected consecutive track number {number}")
        title = required_text(track["title"], f"track {number} title")
        url = public_https(track["url"], f"track {number} URL")
        if url in enclosures:
            raise ValueError(f"track {number} repeats an enclosure URL")
        enclosures.add(url)
        size = track["bytes"]
        if type(size) is not int or size <= 0:
            raise ValueError(f"track {number} must have a positive byte length")
        seconds = track["duration_seconds"]
        if type(seconds) not in (int, float) or not math.isfinite(seconds) or seconds < 0.5:
            raise ValueError(f"track {number} must have a positive duration of at least half a second")

        item = ET.SubElement(channel, "item")
        add_text(item, "title", title)
        guid = uuid.uuid5(GUID_NAMESPACE, f"{book}/{locale}/{number:02d}")
        ET.SubElement(item, "guid", {"isPermaLink": "false"}).text = guid.urn
        add_text(item, "pubDate", pub_date)
        ET.SubElement(item, "enclosure", {"url": url, "length": str(size), "type": "audio/mpeg"})
        add_text(item, f"{{{ITUNES}}}season", "1")
        add_text(item, f"{{{ITUNES}}}episode", str(number + 1))
        add_text(item, f"{{{ITUNES}}}episodeType", "full")
        add_text(item, f"{{{ITUNES}}}duration", str(int(seconds + 0.5)))

    ET.indent(rss, space="  ")
    data = b'<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(rss, encoding="utf-8") + b"\n"
    ET.fromstring(data)
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check all committed feeds without writing files.")
    args = parser.parse_args()
    sources = sorted((ROOT / "content" / "audiobooks").glob("*/*.json"))
    if not sources:
        raise ValueError("no audiobook metadata found in content/audiobooks")
    for source in sources:
        output = ROOT / feed_path(source.parent.name, source.stem)
        try:
            metadata = json.loads(source.read_text(encoding="utf-8"))
            data = render_feed(source.parent.name, source.stem, metadata)
        except (ValueError, ET.ParseError) as exc:
            raise ValueError(f"{source.relative_to(ROOT)}: {exc}") from exc
        current = output.read_bytes() if output.is_file() else None
        if data != current:
            if args.check:
                raise ValueError(f"{output.relative_to(ROOT)} is missing or stale, run {Path(__file__).name}")
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(data)
        print(f"{'Verified' if args.check else 'Generated'} {output.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as exc:
        print(f"Audiobook RSS: {exc}", file=sys.stderr)
        raise SystemExit(1)
