# 1. Por qué Git es distinto

La mayoría de los tropiezos al pasar de SVN a Git no vienen de los comandos, sino de una idea de fondo que cambia. Si entiendes este capítulo, el resto encaja solo.

## Centralizado frente a distribuido

En **SVN** hay **un único repositorio**, en el servidor. Tu carpeta es solo una *copia de trabajo*: los archivos de una revisión y poco más. Casi todo (ver el historial, hacer commit, crear una rama) necesita hablar con el servidor.

En **Git**, cuando clonas, te traes **el repositorio entero**: todo el historial, todas las ramas. Tu carpeta contiene un repositorio completo y GitHub es **otro repositorio más**, al que por convenio llamamos `origin`.

```mermaid
flowchart LR
    subgraph SVN
        S[(Repositorio<br/>en el servidor)]
        A1[Copia de trabajo<br/>de Ana] <--> S
        B1[Copia de trabajo<br/>de Luis] <--> S
    end
    subgraph Git
        G[(Repositorio<br/>en GitHub<br/>origin)]
        A2[(Repositorio completo<br/>de Ana)] <-->|push / pull| G
        B2[(Repositorio completo<br/>de Luis)] <-->|push / pull| G
    end
```

Consecuencias prácticas:

- **Hacer commit no envía nada al servidor.** El commit se guarda en *tu* repositorio. Para que lo vean los demás hay que hacer **push**. Es el cambio que más cuesta interiorizar.
- **Ver el historial, comparar versiones o crear ramas es instantáneo** y funciona sin conexión.
- **Puedes hacer varios commits pequeños** y subirlos juntos cuando tengan sentido.

## Commit + push = el commit de SVN

| SVN | Git |
|---|---|
| `svn commit` (guarda y publica a la vez) | `git commit` (guarda en local) + `git push` (publica) |
| `svn update` (trae cambios del servidor) | `git pull` (trae y mezcla cambios de `origin`) |

## Revisiones frente a hashes

En SVN cada commit tiene un **número de revisión** correlativo: r1, r2, r3… Es posible porque solo hay un repositorio que lleve la cuenta.

En Git no hay un repositorio "central" que numere, así que cada commit se identifica por un **hash**: un código como `a3f9c21e…`. Normalmente basta con los primeros 7 caracteres (`a3f9c21`).

No hay "la revisión 1500". Para referirte a un commit usa su hash, una rama (`main`) o un nombre relativo como `HEAD` (el commit actual) o `HEAD~1` (el anterior).

## Las ramas no son carpetas

En SVN una rama es una **copia de carpeta** (`/trunk` → `/branches/mi-rama`), y cambiar de rama es hacer `switch` a otra URL.

En Git una rama es **solo una etiqueta que apunta a un commit**. Crearla cuesta nada, y al cambiar de rama Git reescribe los archivos de tu carpeta en el sitio. No hay subcarpetas `trunk/`, `branches/` ni `tags/`: la rama principal se llama `main`.

Para marcar una versión publicada, en lugar de copiar a `tags/` se crea un **tag**: una etiqueta con nombre (por ejemplo `v2.3.0`) que apunta a un commit concreto. A diferencia de una rama, un tag no avanza: siempre señala el mismo commit. Como los commits, los tags se crean en local y hay que **subirlos** a GitHub con push.

Por eso en Git se crean ramas para **todo**, incluso para cambios de una tarde. Lo verás en el [capítulo 5](05-ramas.md).

## Mismo nombre, distinto significado

| Palabra | En SVN | En Git |
|---|---|---|
| **checkout** | Descargar una copia de trabajo del servidor | Cambiar de rama o de commit (hoy se usa más `git switch`). Descargar es `git clone` |
| **commit** | Guardar y publicar en el servidor | Guardar **solo en local** |
| **update** | Traer cambios del servidor | No existe como comando. Se usa `git pull` |
| **revert** | Descartar mis cambios locales | Crear un commit nuevo que deshace otro commit anterior. Descartar cambios locales es `git restore`. Ojo: en TortoiseGit, el menú *Revert…* sí descarta cambios locales, como en SVN |

<!-- solo-github -->
---

[Siguiente: Instalación y configuración →](02-instalacion-y-configuracion.md)
<!-- /solo-github -->
