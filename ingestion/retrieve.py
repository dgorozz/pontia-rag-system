
import os
import feedparser as fp # type: ignore
from lxml import html # type: ignore
import hashlib
import time
import json

FEED_URL = "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/section/ultimas-noticias/portada"

def parse_html(content):
    tree = html.fromstring(content)
    clean = tree.text_content().strip().removesuffix(" Seguir leyendo")
    return clean

def main():
    print(f"Retrieving data from {FEED_URL}")

    d = fp.parse(FEED_URL)

    data = []
    for item in d["entries"]:
        summary = item["summary"]
        id = item["id"]
        title = item["title"]
        content = [i["value"] for i in item["content"] if i["type"] == "text/html"]
        content = parse_html(content[0])
        if not content:
            print("No content. Ignoring.")
            continue
        date = time.strftime("%Y-%m-%d", item["published_parsed"])
        data.append({
            "id": hashlib.sha256(id.encode("utf-8")).hexdigest(),
            "url": id,
            "title": title,
            "summary": summary,
            "content": content.strip().removesuffix("Seguir leyendo") or summary,
            "date": date,
            "tags": [t["term"] for t in item["tags"]] if "tags" in item else []
        })

    json_path = f"./data/articles.json"
    os.makedirs(os.path.dirname(json_path), exist_ok=True)
    with open(json_path, "w") as f:
        json.dump(data, f)

    print(f"Retrieved {len(data)} articles. Dumped to json file.")
    

if __name__ == "__main__":
    main()