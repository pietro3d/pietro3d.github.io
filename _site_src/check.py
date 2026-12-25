"""Run after build.py to check the static release before publishing."""
from html.parser import HTMLParser
import json
from urllib.parse import urlparse
from xml.etree import ElementTree

from build import ALIASES, COPY, PATHS, ROOT, SITE


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.content = path.read_text(encoding="utf-8")
        self.feed(self.content)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def find(self, tag, **attrs):
        return [a for name, a in self.tags
                if name == tag and all(a.get(k) == v for k, v in attrs.items())]


def check_page(language, location):
    doc = Document(SITE / location.strip("/") / "index.html")
    assert len(doc.find("h1")) == 1
    assert len(doc.find("title")) == 1
    assert doc.find("html")[0]["lang"] == language
    assert doc.find("link", rel="canonical")[0]["href"] == ROOT + location
    assert doc.find("meta", name="description")[0]["content"] == COPY[language]["description"]
    assert doc.find("meta", property="og:url")[0]["content"] == ROOT + location
    assert {tag["hreflang"]: tag["href"] for tag in doc.find("link", rel="alternate")} == {
        lang: ROOT + path for lang, path in ALIASES.items()
    }
    schema = json.loads(doc.content.split('<script type="application/ld+json">')[1].split("</script>")[0])
    assert schema["url"] == ROOT + location
    assert len(schema["screenshot"]) == 8
    for url in [schema["image"], *schema["screenshot"]]:
        assert (SITE / urlparse(url).path.lstrip("/")).is_file()
    stores = [tag["href"] for tag in doc.find("a") if tag["href"].startswith("https://")]
    assert len(stores) == 4 and stores[:2] == stores[2:] == schema["downloadUrl"]
    assert stores[0].startswith("https://apps.apple.com/") and stores[0].endswith("/id6758113075")
    assert stores[1].startswith("https://play.google.com/store/apps/details?id=com.digitalzeta.burraco3donline&")
    for _, attrs in doc.tags:
        for key in ["src", "href"]:
            link = attrs.get(key, "")
            if link.startswith("#"):
                assert sum(a.get("id") == link[1:] for _, a in doc.tags) == 1, link
            if link.startswith("/"):
                assert (SITE / link.lstrip("/")).exists(), link
    print(language, "OK")


if __name__ == "__main__":
    for lang, path in PATHS.items():
        check_page(lang, path)
    assert len({c["title"] for c in COPY.values()}) == len(COPY)
    assert len({c["description"] for c in COPY.values()}) == len(COPY)
    links = ElementTree.parse(SITE / "sitemap.xml").findall(".//{*}loc")
    assert {node.text for node in links} == {ROOT + url for url in [*PATHS.values(), "/privacy-policy.html"]}
    assert "Sitemap: " + ROOT + "/sitemap.xml" in (SITE / "robots.txt").read_text()
    print("Sitemap and robots OK")
