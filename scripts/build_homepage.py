"""Assemble the browser-ready homepage from its HTML components."""

import argparse
import json
from html import escape
from pathlib import Path
from string import Template
from textwrap import indent


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "homepage"


def load_template(path):
    return Template(path.read_text(encoding="utf-8").rstrip())


def render_component(name, **values):
    return load_template(SOURCE / "components" / f"{name}.html").substitute(values)


def build_homepage():
    lessons = json.loads((SOURCE / "lessons.json").read_text(encoding="utf-8"))
    card = load_template(SOURCE / "components" / "lesson-card.html")
    cards = [
        card.substitute(
            folder=escape(lesson["folder"]),
            number=f"{number:02}",
            title=escape(lesson["title"]),
            description=escape(lesson["description"]),
        )
        for number, lesson in enumerate(lessons, start=1)
    ]
    sections = [
        render_component("hero", roadmap=indent(render_component("roadmap"), "  ")),
        render_component("lessons", cards=indent("\n".join(cards), "      ")),
        render_component("contribution"),
    ]
    layout = load_template(SOURCE / "layout.html")
    return layout.substitute(
        header=indent(render_component("header"), "  "),
        sections=indent("\n\n".join(sections), "    "),
        footer=indent(render_component("footer"), "  "),
    ) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check whether index.html is current")
    args = parser.parse_args()

    output = ROOT / "index.html"
    content = build_homepage()
    if args.check:
        if not output.is_file() or output.read_text(encoding="utf-8") != content:
            parser.exit(1, "index.html is out of date. Run python3 scripts/build_homepage.py.\n")
    else:
        output.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
