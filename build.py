import json, shutil
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
OUT = ROOT / "docs"

if OUT.exists():
    shutil.rmtree(OUT)

shutil.copytree(ROOT / "static", OUT )

env = Environment(
    loader=FileSystemLoader(ROOT / "templates"),
    autoescape=select_autoescape()
)

projects = json.loads( (ROOT / "data" / "projects.json").read_text(encoding="utf-8") )

pages = {
    "index.html": {},
    "projects.html": {"projects": projects},
    "achievements.html": {},
}

for filename, context in pages.items():
    template = env.get_template(filename)
    html = template.render(**context)
    (OUT / filename).write_text(html, encoding="utf-8")
    print("Generated", filename)

    