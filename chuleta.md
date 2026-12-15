# Chuleta: de SVN a Git

Equivalencias rápidas. Para entender el porqué de cada una, consulta la [Guía](README.md#guía).

> Los nombres de los menús de TortoiseGit pueden variar si lo tienes en español.

## Vocabulario

| SVN | Git |
|---|---|
| Repositorio (en el servidor) | Repositorio remoto (`origin`, en GitHub) **+** tu repositorio local |
| Copia de trabajo | Carpeta de trabajo (*working directory*) |
| `trunk` | `main` |
| `branches/x` | Rama `x` (no es una carpeta) |
| Revisión `r1500` | Commit `a3f9c21` (hash) |
| `HEAD` (última revisión del servidor) | `HEAD` (commit en el que estás **tú**) |
| — | Área de preparación (*staging*) |
| — | Pull Request |

## Comandos

| Quiero… | SVN / TortoiseSVN | Git | TortoiseGit |
|---|---|---|---|
| Descargar un proyecto | `svn checkout URL` / *SVN Checkout…* | `git clone URL` | *Git Clone…* |
| Traer cambios del servidor | `svn update` / *SVN Update* | `git pull` | *Pull…* |
| Ver qué he cambiado | `svn status` | `git status` | Iconos / *Check for modifications* |
| Ver las líneas cambiadas | `svn diff` | `git diff` | *Diff* |
| Añadir un archivo nuevo | `svn add` | `git add` | *Add…* |
| Preparar un archivo modificado | — | `git add` | Casilla en el diálogo de commit |
| Guardar los cambios | `svn commit` | `git commit` | *Git Commit → "rama"…* |
| Publicar en el servidor | (incluido en `svn commit`) | `git push` | *Push…* |
| Guardar y publicar a la vez | `svn commit` | `git commit` + `git push` | *Commit & Push* |
| Descartar cambios locales | `svn revert` / *Revert…* | `git restore archivo` | *Revert…* |
| Deshacer un commit ya publicado | `svn merge -c -1500` | `git revert hash` | *Show log → Revert change by this commit* |
| Ver el historial | `svn log` / *Show log* | `git log --oneline` | *Show log* |
| Ver quién cambió cada línea | `svn blame` | `git blame archivo` | *Blame* |
| Borrar un archivo | `svn delete` | `git rm` | *Delete* |
| Mover o renombrar | `svn move` | `git mv` | *Rename…* |
| Crear una rama | `svn copy trunk branches/x` | `git switch -c x` | *Create Branch…* |
| Cambiar de rama | `svn switch URL` | `git switch x` | *Switch/Checkout…* |
| Publicar una rama nueva | (ya está en el servidor) | `git push -u origin x` | *Push…* |
| Mezclar una rama | `svn merge` | `git merge x` (o un Pull Request) | *Merge…* |
| Marcar un conflicto como resuelto | `svn resolve` / *Resolved…* | `git add archivo` | *Mark as resolved* |
| Ver el código de una revisión antigua | `svn update -r 1500` | `git switch --detach hash` | *Switch/Checkout…* → commit |
| Ignorar archivos | `svn:ignore` / *Add to ignore list* | archivo `.gitignore` | *Add to ignore list* |
| Limpiar una copia bloqueada | `svn cleanup` | — (no suele hacer falta) | — |
| Bloquear un archivo | `svn lock` | — (Git LFS tiene bloqueos) | — |

## Falsos amigos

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
