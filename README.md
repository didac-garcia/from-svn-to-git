# From SVN to Git

Guía para desarrolladores que hoy trabajan con **SVN** (normalmente desde **TortoiseSVN**) y van a pasarse a **Git** y **GitHub**.

No es un curso de Git desde cero: parte de lo que ya sabes de SVN y se centra en lo que **cambia**, en lo que **se parece pero no es igual** y en cómo será el trabajo del día a día.

<!-- solo-github -->
> 🌐 Se lee más cómodo en la web: <https://didac-garcia.github.io/from-svn-to-git/>
<!-- /solo-github -->

## Cómo usar esta guía

- **Si tienes tiempo**, lee la Guía en orden. Cada capítulo es corto.
- **Si solo quieres saber "¿cómo hacía X en SVN?"**, ve directo a la [Chuleta](chuleta.md).

La Guía se centra en los **conceptos**: qué cambia respecto a SVN y por qué. Para el día a día, la vía principal es pedírselo a un **agente de IA**, como Claude Code o Cursor, que son los que se usan en la empresa. Si aún no usas agentes o prefieres hacerlo a mano, **TortoiseGit** es una vía igual de válida: no necesitas un agente para pasarte a Git. Los comandos `git` aparecen solo para que los **reconozcas** cuando el agente los proponga o los ejecute por ti; no hace falta memorizarlos.

## Guía

1. [Por qué Git es distinto](guia/01-por-que-git-es-distinto.md)
2. [Instalación y configuración](guia/02-instalacion-y-configuracion.md)
3. [El ciclo básico](guia/03-ciclo-basico.md)
4. [Deshacer cambios](guia/04-deshacer-cambios.md)
5. [Ramas](guia/05-ramas.md)
6. [Conflictos](guia/06-conflictos.md)
7. [Trabajar en GitHub: GitHub Flow](guia/07-github-flow.md)
8. [Ignorar archivos: `.gitignore`](guia/08-gitignore.md)
9. [Lo que en SVN existía y en Git no (o es distinto)](guia/09-diferencias-sin-equivalente.md)

## Chuleta

[Equivalencias SVN / TortoiseSVN → Git / TortoiseGit](chuleta.md)

## Qué no cubre

- La migración técnica de los repositorios de SVN a Git.
- Temas avanzados (`rebase`, `cherry-pick`, `stash`, submódulos…). Cuando los necesites, la documentación oficial o una IA te los explicarán mejor con tu caso concreto delante.
