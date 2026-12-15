# 9. Lo que en SVN existía y en Git no (o es distinto)

Algunas costumbres de SVN no tienen un equivalente directo en Git. Aquí van las más comunes, de forma breve: si en tu proyecto te topas con alguna, pregunta antes de improvisar.

## Números de revisión

No existen. Cada commit se identifica por un hash (`a3f9c21`). Ver el [capítulo 1](01-por-que-git-es-distinto.md#revisiones-frente-a-hashes).

Para volver a ver el código tal como estaba en un commit concreto (el `svn update -r 1500` de SVN):

```bash
git switch --detach a3f9c21    # mirar el código de ese commit
git switch main                # volver
```

## Descargar solo una subcarpeta

En SVN puedes hacer checkout de `/trunk/Modulo1` sin bajarte el resto. En Git **se clona el repositorio entero**. Por eso los proyectos independientes suelen estar en repositorios distintos, en lugar de ser carpetas de un repositorio gigante.

## Permisos por carpeta

SVN permite dar acceso a unas carpetas y no a otras. En GitHub los permisos son **por repositorio**. Si algo necesita permisos distintos, va en otro repositorio.

## `svn:externals`

Su equivalente en Git son los **submódulos** (`git submodule`), aunque funcionan de forma bastante distinta. Si tu proyecto usaba externals, se decidirá caso a caso en la migración cómo sustituirlos.

## Bloqueos (`svn lock`, *needs-lock*)

Git no tiene bloqueos: cualquiera puede modificar cualquier archivo en su repositorio local. Para archivos binarios que no se pueden mezclar existe **Git LFS**, con su propio sistema de bloqueo, pero en general basta con coordinarse.

## Binarios grandes

Cada versión de un binario se guarda en el historial y **todo el mundo se la descarga al clonar**. Los binarios grandes que cambian a menudo hacen crecer el repositorio muy rápido. Para eso existe **Git LFS**. La regla general es no versionar lo que se genera compilando.

## Palabras clave (`svn:keywords`, `$Id$`, `$Revision$`)

No existen en Git. Si algún código dependía de ellas, habrá que sustituirlas por otra cosa, por ejemplo un número de versión que se genere al compilar.

## `svn cleanup`

No hay equivalente porque normalmente no hace falta. Si una operación se queda a medias, `git status` te dice en qué estado estás y qué puedes hacer (continuar o abortar).

## Commit de una sola carpeta

En SVN puedes hacer commit solo de una subcarpeta. En Git el commit es del **repositorio entero**, pero tú eliges qué cambios entran con `git add` (o con las casillas de TortoiseGit). El resultado práctico es el mismo.

---

[← Anterior](08-gitignore.md) · [Siguiente: Usar la IA con Git →](10-ia-y-git.md)
