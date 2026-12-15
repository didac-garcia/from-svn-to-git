"""Hooks de MkDocs para la Web (ver mkdocs.yml)."""

import re

# Lo que va entre estas marcas solo tiene sentido al leer en GitHub (p. ej. el enlace a la Web).
SOLO_GITHUB = re.compile(r"<!-- solo-github -->.*?<!-- /solo-github -->\n?", re.DOTALL)

# Material dibuja Mermaid con su propio CSS, que pinta los textos sin clase con el color del
# texto de la página. En los gitGraph eso incluye los nombres de rama, que dejan de leerse sobre
# su fondo (oscuro sobre azul en modo claro, claro sobre amarillo en modo oscuro). En esos
# diagramas sustituimos el CSS de Material por uno que solo conserva su tipografía, y las
# etiquetas recuperan los colores de Mermaid.
# Mermaid, en cambio, pinta para fondo claro la línea discontinua de cada rama y las etiquetas
# de los commits, que en modo oscuro apenas se ven. Esas las pintamos con colores de Material,
# que cambian con el modo: la línea como las de vida de los diagramas de secuencia, y las
# etiquetas como el código en línea.
GITGRAPH = re.compile(r"^```mermaid\n(?=gitGraph\b)", re.MULTILINE)
GITGRAPH_CSS = " ".join(
    [
        "text { font-family: var(--md-mermaid-font-family); }",
        ".branch { stroke: var(--md-default-fg-color--lighter); }",
        ".commit-label { fill: var(--md-code-fg-color); }",
        ".commit-label-bkg { fill: var(--md-code-bg-color); opacity: 1; }",
    ]
)
GITGRAPH_INIT = '%%{init: {"themeCSS": "' + GITGRAPH_CSS + '"}}%%\n'


def on_page_markdown(markdown, **kwargs):
    markdown = SOLO_GITHUB.sub("", markdown)
    return GITGRAPH.sub(lambda m: m.group(0) + GITGRAPH_INIT, markdown)
