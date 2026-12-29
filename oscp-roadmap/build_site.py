from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
markdown = (HERE / "ROADMAP.md").read_text(encoding="utf-8")
template = (HERE / "site-template.html").read_text(encoding="utf-8")
page = template.replace("__ROADMAP_JSON__", json.dumps(markdown, ensure_ascii=False))
(HERE / "index.html").write_text(page, encoding="utf-8")
print(f"Built {HERE / 'index.html'}")
