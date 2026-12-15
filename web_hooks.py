"""Hooks de MkDocs para la Web (ver mkdocs.yml)."""

import re

# Lo que va entre estas marcas solo tiene sentido al leer en GitHub (p. ej. el enlace a la Web).
SOLO_GITHUB = re.compile(r"<!-- solo-github -->.*?<!-- /solo-github -->\n?", re.DOTALL)


def on_page_markdown(markdown, **kwargs):
    return SOLO_GITHUB.sub("", markdown)
