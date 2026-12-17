# 9. Lo que en SVN existía y en Git no (o es distinto)

Algunas costumbres de SVN no tienen un equivalente directo en Git. Aquí van las más comunes, de forma breve: si en tu proyecto te topas con alguna, coméntalo con tu equipo antes de improvisar.

## Números de revisión

No existen. Cada commit se identifica por un hash (`a3f9c21`). Ver el [capítulo 1](01-por-que-git-es-distinto.md#revisiones-frente-a-hashes).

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

## Commit de una sola carpeta

En SVN puedes hacer commit solo de una subcarpeta. En Git el commit es del **repositorio entero**, pero tú eliges qué cambios entran con `git add` (o con las casillas de TortoiseGit). El resultado práctico es el mismo.

## Archivos modificados sin haberlos tocado

Puede que veas un archivo entero (a menudo un `.pas` o un `.dfm`) marcado como modificado sin que nadie haya cambiado su contenido. Lo más probable es que haya cambiado la **codificación** del archivo (por ejemplo, de ANSI a UTF-8) o los **saltos de línea** (CRLF frente a LF). No hagas commit de ese cambio: coméntalo con tu equipo.

<!-- solo-github -->
---

[← Anterior](08-gitignore.md) · [Volver al índice](../README.md)
<!-- /solo-github -->
