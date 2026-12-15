# 3. El ciclo básico

> **Cómo leer los comandos de esta Guía.** No hace falta que los teclees ni que los memorices: el día a día lo harás con TortoiseGit o te lo hará la IA. Aparecen para que **los reconozcas** cuando la IA los proponga o los ejecute, y sepas qué van a hacer.

## Las tres zonas (y el servidor)

En SVN tus cambios están en la copia de trabajo y, al hacer commit, pasan al servidor. En Git hay **una parada intermedia** y **un paso más**:

```mermaid
flowchart LR
    W[Carpeta de trabajo<br/><i>working directory</i>] -- git add --> S[Área de preparación<br/><i>staging / index</i>]
    S -- git commit --> L[(Tu repositorio local)]
    L -- git push --> R[(GitHub<br/>origin)]
    R -- git pull --> W
```

- **Carpeta de trabajo**: los archivos que editas, igual que en SVN.
- **Área de preparación (staging)**: la "lista de la compra" del próximo commit. Ahí decides **qué cambios** entran en él.
- **Repositorio local**: donde quedan guardados tus commits.
- **origin**: el repositorio en GitHub.

### ¿Para qué sirve el staging?

Para hacer commits con sentido. Si has tocado cinco archivos pero tres son de una corrección y dos de otra, puedes hacer un commit con los tres primeros y otro con los otros dos.

En TortoiseSVN conseguías algo parecido marcando y desmarcando casillas en el diálogo de commit. **TortoiseGit funciona igual**: las casillas del diálogo de commit son el staging.

## Un día normal

| Paso | En TortoiseGit | Comando que verás | Equivale en SVN a |
|---|---|---|---|
| 1. Obtener el repositorio (solo la primera vez) | **Git Clone…** | `git clone URL` | `svn checkout` |
| 2. Actualizar antes de empezar | **Pull…** | `git pull` | `svn update` |
| 3. Ver qué has cambiado | Iconos del Explorador, **Diff** | `git status`, `git diff` | `svn status`, `svn diff` |
| 4. Guardar los cambios | **Git Commit → "rama"…** (marca archivos, escribe el mensaje) | `git add …` + `git commit -m "…"` | `svn commit`, pero **solo en local** |
| 5. Publicar | **Push…** (o **Commit & Push** en el desplegable del botón *Commit*) | `git push` | La segunda mitad de `svn commit` |

Lo importante:

- **Hasta que no haces push, nadie más ve tus commits.**
- **`git add` se usa también para archivos modificados**, no solo para los nuevos. En SVN, `svn add` era solo para archivos nuevos.

### Si el push es rechazado

Si alguien ha subido cambios después de tu último pull, GitHub rechaza el push con un mensaje tipo *"Updates were rejected because the remote contains work that you do not have locally"*. No pasa nada: haz **Pull** (trae y mezcla sus cambios con los tuyos) y vuelve a hacer **Push**.

Es lo mismo que en SVN cuando te decía *"out of date"* y tenías que hacer update antes de commit.

## Ver el historial

En TortoiseGit: botón derecho → TortoiseGit → **Show log**. Es casi idéntico al de TortoiseSVN.

Para búsquedas concretas (por archivo, autor, fecha…), pídeselo a la IA describiendo lo que buscas.

## Escribir buenos mensajes de commit

Lo escribas tú o la IA, revisa que el mensaje:

- Tenga una primera línea corta que diga **qué** hace el cambio, en imperativo: *"Corrige…"*, *"Añade…"*, *"Elimina…"*.
- Explique el **por qué**, si no es evidente, tras una línea en blanco.
- Corresponda a **un** cambio con sentido. Mejor varios commits pequeños que uno enorme con "cambios varios".

---

[← Anterior](02-instalacion-y-configuracion.md) · [Siguiente: Deshacer cambios →](04-deshacer-cambios.md)
