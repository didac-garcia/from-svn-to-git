# Chuleta: de SVN a Git

Equivalencias rápidas. Para entender el porqué de cada una, consulta la [Guía](README.md#guía).

Con un agente de IA, como Claude Code o Cursor, basta con pedirle lo de la columna *Quiero…*. Las demás columnas sirven para reconocer el comando que usará o para hacerlo a mano con TortoiseGit.

> Los nombres de los menús de TortoiseGit pueden variar si lo tienes en español.

## Vocabulario

| SVN | Git |
|---|---|
| Repositorio (en el servidor) | Repositorio remoto (`origin`, en GitHub) **+** tu repositorio local |
| Copia de trabajo | Carpeta de trabajo (*working directory*) |
| `trunk` | `main` |
| `branches/<rama>` | Rama `<rama>` (no es una carpeta) |
| `tags/<versión>` | Tag `<versión>` (no es una carpeta) |
| Revisión `r1500` | Commit `a3f9c21` (hash) |
| `HEAD` (última revisión del servidor) | `HEAD` (commit en el que estás **tú**) |
| — | Área de preparación (*staging*) |
| — | Pull Request |

## Comandos

> Lo que va entre `< >` lo sustituyes por tu valor, sin los `< >`: `git switch <rama>` → `git switch corrige-iva`.

| Quiero… | SVN / TortoiseSVN | Git | TortoiseGit |
|---|---|---|---|
| Descargar un proyecto | `svn checkout <url>` / *SVN Checkout…* | `git clone <url>` | *Git Clone…* |
| Traer cambios del servidor | `svn update` / *SVN Update* | `git pull` | *Pull…* |
| Ver qué hay nuevo en el servidor sin aplicarlo | — | `git fetch` | *Fetch…* |
| Ver qué he cambiado | `svn status` | `git status` | Iconos / *Check for modifications* |
| Ver las líneas cambiadas | `svn diff` | `git diff` | *Diff* |
| Añadir un archivo nuevo | `svn add` | `git add` | *Add…* |
| Preparar un archivo modificado | — | `git add` | Casilla en el diálogo de commit |
| Guardar los cambios | `svn commit` | `git commit` | *Git Commit → "rama"…* |
| Publicar en el servidor | (incluido en `svn commit`) | `git push` | *Push…* |
| Guardar y publicar a la vez | `svn commit` | `git commit` + `git push` | *Commit & Push* |
| Descartar cambios locales | `svn revert` / *Revert…* | `git restore <archivo>` | *Revert…* |
| Deshacer un commit ya publicado | `svn merge -c -<revisión>` | `git revert <hash>` | *Show log → Revert change by this commit* |
| Ver el historial | `svn log` / *Show log* | `git log --oneline` | *Show log* |
| Borrar un archivo | `svn delete` | `git rm` | *Delete* |
| Mover o renombrar | `svn move` | `git mv` | *Rename…* |
| Crear una rama | `svn copy trunk branches/<rama>` | `git switch -c <rama>` | *Create Branch…* |
| Cambiar de rama | `svn switch <url>` | `git switch <rama>` | *Switch/Checkout…* |
| Publicar una rama nueva | (ya está en el servidor) | `git push -u origin <rama>` | *Push…* |
| Marcar una versión publicada | `svn copy trunk tags/<versión>` | `git tag <versión>` + `git push origin <versión>` | *Create Tag…* + *Push…* (marca *Include Tags*) |
| Mezclar una rama | `svn merge` | `git merge <rama>` (o un Pull Request) | *Merge…* |
| Marcar un conflicto como resuelto | `svn resolve` / *Resolved…* | `git add <archivo>` | *Mark as resolved* |
| Ignorar archivos | `svn:ignore` / *Add to ignore list* | archivo `.gitignore` | *Add to ignore list* |

## Mismo nombre, distinto significado

| Palabra | En SVN significa | En Git significa |
|---|---|---|
| `checkout` | Descargar del servidor | Cambiar de rama o commit |
| `commit` | Guardar **y publicar** | Guardar **solo en local** |
| `revert` | Descartar cambios locales | Crear un commit que deshace otro (salvo el menú *Revert…* de TortoiseGit, que descarta cambios locales) |

## El día a día en cinco líneas

```bash
git switch main && git pull          # empezar al día
git switch -c mi-tarea               # rama para la tarea
git add . && git commit -m "…"       # guardar (las veces que haga falta)
git push -u origin mi-tarea          # publicar la rama
# → abrir Pull Request en GitHub
```
