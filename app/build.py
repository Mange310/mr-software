"""Baut app/index.html aus src/template.html, data/seed.json und dem Logo-Icon."""
import json, pathlib
root = pathlib.Path(__file__).parent
t = (root/"src/template.html").read_text(encoding="utf-8")
seed = json.loads((root/"data/seed.json").read_text(encoding="utf-8"))
icon = (root/"src/icon.b64").read_text().strip()
s = json.dumps(seed, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
(root/"index.html").write_text(t.replace("__ICON__", icon).replace("__SEED__", s), encoding="utf-8")
print("ok", len(t))
