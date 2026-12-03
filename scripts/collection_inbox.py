#!/usr/bin/env python3
"""Build an independent shortlist from two public museum catalogues."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import sys
import tempfile
from typing import Optional
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen


AIC = "https://api.artic.edu/api/v1/artworks/search"
MET = "https://collectionapi.metmuseum.org/public/collection"
TOPICS = ("woodcut", "photogravure", "architectural drawing", "illustrated book",
          "textile design", "lithograph")
FIRST_INELIGIBLE_YEAR = 2020
PER_MUSEUM = 5
OUTPUT = Path(__file__).resolve().parents[1] / "drafts" / "collection_inbox.md"


@dataclass(frozen=True)
class Candidate:
    title: str
    creator: Optional[str]
    date: str
    medium: Optional[str]
    url: str


def fetch(url, **params):
    if params:
        url += "?" + urlencode(params)
    request = Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "kris.zip Collection Inbox (https://github.com/Kris-Wang05/kris-wang05.github.io)",
    })
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def eligible(end_year, title, rights, image):
    # A missing year or a year range extending into 2020 is ineligible.
    return (type(end_year) is int and end_year != 0 and end_year < FIRST_INELIGIBLE_YEAR
            and bool(title and title.strip()) and rights is True and bool(image))


def chicago(topic, window):
    fields = ("id,title,artist_display,date_end,date_display,medium_display,"
              "artwork_type_title,is_public_domain,image_id")
    params = {"q": topic, "query[term][is_public_domain]": "true", "fields": fields, "limit": 24}
    records = fetch(AIC, page=window + 1, **params)["data"]
    if not records and window:
        records = fetch(AIC, page=1, **params)["data"]
    return [
        Candidate(row["title"], row.get("artist_display"), row.get("date_display") or str(row["date_end"]),
                  row.get("medium_display") or row.get("artwork_type_title"),
                  f'https://www.artic.edu/artworks/{row["id"]}')
        for row in records
        if type(row.get("id")) is int and eligible(row.get("date_end"), row.get("title"),
                                                   row.get("is_public_domain"), row.get("image_id"))
    ], 0


def met(topic, window):
    params = {"q": topic, "hasImages": "true", "dateBegin": -10000,
              "dateEnd": FIRST_INELIGIBLE_YEAR - 1, "limit": 20}
    ids = fetch(f"{MET}/v1.1/search", offset=window * 20, **params).get("objectIDs") or []
    if not ids and window:
        ids = fetch(f"{MET}/v1.1/search", offset=0, **params).get("objectIDs") or []

    def get_record(object_id):
        try:
            return fetch(f"{MET}/v1/objects/{object_id}")
        except (OSError, ValueError) as error:
            print(f"Met object {object_id}: {error}", file=sys.stderr)
            return None

    with ThreadPoolExecutor(max_workers=4) as pool:
        records = list(pool.map(get_record, dict.fromkeys(ids)))

    results = []
    for row in filter(None, records):
        if not eligible(row.get("objectEndDate"), row.get("title"), row.get("isPublicDomain"),
                        row.get("primaryImageSmall") or row.get("primaryImage")):
            continue
        url = row.get("objectURL") or ""
        address = urlparse(url)
        if (address.scheme != "https" or address.netloc != "www.metmuseum.org"
                or address.path != f'/art/collection/search/{row["objectID"]}'
                or address.params or address.query or address.fragment):
            continue
        results.append(Candidate(row["title"], row.get("artistDisplayName") or row.get("culture"),
                                 row.get("objectDate") or str(row["objectEndDate"]),
                                 row.get("medium") or row.get("classification"), url))
    return results, records.count(None)


def markdown(value, fallback):
    clean = " ".join((value or "").split()) or fallback
    return re.sub(r"([\\`*_\[\]<>|&~])", r"\\\1", clean)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topic", choices=TOPICS, help="override this week's search topic")
    args = parser.parse_args()
    today = datetime.now(timezone(timedelta(hours=8))).date()
    week = (today.toordinal() - 1) // 7
    cycle, topic_index = divmod(week, len(TOPICS))
    topic = args.topic or TOPICS[topic_index]
    window = cycle % 5

    lines = [f"# Collection 候选箱 · {today.isoformat()}", "",
             f"本次主题为 **{topic}**。馆藏记录须注明作品完成于 2020 年前，"
             "并标记为公版且附数字图像。候选待人工复核。", ""]
    seen = set()
    for museum, source in (("Art Institute of Chicago", chicago),
                           ("The Metropolitan Museum of Art", met)):
        lines.extend((f"## {museum}", ""))
        try:
            candidates, unavailable = source(topic, window)
        except (OSError, ValueError, KeyError) as error:
            print(f"{museum}: {error}", file=sys.stderr)
            lines.extend(("本次馆藏接口不可用。", ""))
            continue
        added = 0
        for item in candidates:
            if item.url in seen:
                continue
            title = markdown(item.title, "未命名作品")
            creator = markdown(item.creator, "馆方未注明作者")
            date = markdown(item.date, "馆方未注明展示年代")
            medium = markdown(item.medium, "馆方未注明媒材")
            lines.append(f"- [{title}](<{item.url}>) · {creator} · {date} · {medium}")
            seen.add(item.url)
            added += 1
            if added == PER_MUSEUM:
                break
        if not added:
            lines.append("本次未找到符合条件的作品。")
        if unavailable:
            lines.extend(("", f"有 {unavailable} 条馆藏记录读取失败。"))
        lines.append("")

    if not seen:
        parser.exit(1, "No eligible candidates found; the existing inbox was kept.\n")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT.parent) as temporary_dir:
        staged_inbox = Path(temporary_dir) / OUTPUT.name
        staged_inbox.write_text("\n".join(lines), encoding="utf-8")
        staged_inbox.replace(OUTPUT)
    print(f"{OUTPUT.relative_to(OUTPUT.parents[1])}: {len(seen)} candidates")


if __name__ == "__main__":
    main()
