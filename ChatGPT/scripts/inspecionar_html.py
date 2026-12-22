"""Inspeciona HTML estático local. Não rastreia URLs nem executa JavaScript."""
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path

class Inspector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = []
        self.in_title = False
        self.in_head = False
        self.titles = []
        self.meta = []
        self.canonicals = []
        self.headings = []
        self.images = []
        self.links = []
        self.ld = []
        self.in_ld = False
        self.lang = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        line = self.getpos()[0]
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "head":
            self.in_head = True
        if tag == "title" and self.in_head:
            self.in_title = True
            self.title = []
        if tag == "meta":
            name = (a.get("name") or "").lower()
            if name in ("description", "robots", "googlebot", "bingbot", "viewport"):
                self.meta.append({"name": name, "content": a.get("content"), "line": line})
        if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonicals.append({"href": a.get("href"), "line": line})
        if tag in ("h1", "h2", "h3"):
            self.headings.append({"tag": tag, "line": line})
        if tag == "img":
            self.images.append({"src": a.get("src"), "alt_present": "alt" in a, "line": line})
        if tag == "a":
            self.links.append({"href": a.get("href"), "line": line})
        if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.in_ld = True
            self.ld.append({"text": "", "line": line})

    def handle_endtag(self, tag):
        if tag == "title" and self.in_title:
            self.titles.append("".join(self.title).strip())
            self.in_title = False
        if tag == "head":
            self.in_head = False
        if tag == "script":
            self.in_ld = False

    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)
        if self.in_ld:
            self.ld[-1]["text"] += data

    def result(self):
        ld = []
        for item in self.ld:
            try:
                json.loads(item["text"])
                ld.append({"line": item["line"], "valid_json": True})
            except ValueError:
                ld.append({"line": item["line"], "valid_json": False})
        observations = []
        if not any(self.titles):
            observations.append("Título HTML ausente ou vazio")
        if not any(m["name"] == "description" and m["content"] for m in self.meta):
            observations.append("Descrição ausente ou vazia")
        if len(self.canonicals) > 1:
            observations.append("Mais de uma declaração canonical")
        if not any(h["tag"] == "h1" for h in self.headings):
            observations.append("Nenhum H1 no HTML recebido")
        if any(not i["alt_present"] for i in self.images):
            observations.append("Imagens sem atributo alt")
        if any(not x["valid_json"] for x in ld):
            observations.append("JSON-LD com sintaxe inválida")
        return {"lang": self.lang, "titles": self.titles, "meta": self.meta,
                "canonicals": self.canonicals, "headings": self.headings,
                "images": self.images, "links": self.links, "json_ld": ld,
                "observations": observations}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="Arquivo HTML local")
    args = parser.parse_args()
    if not args.file.is_file():
        parser.error("Informe um arquivo existente")
    inspector = Inspector()
    inspector.feed(args.file.read_text(encoding="utf-8-sig", errors="replace"))
    inspector.close()
    print(json.dumps(inspector.result(), ensure_ascii=True, indent=2))

if __name__ == "__main__":
    main()

