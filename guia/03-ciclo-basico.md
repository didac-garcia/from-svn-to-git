# 3. El ciclo básico

> **Cómo leer los comandos de esta Guía.** No hace falta que los teclees ni que los memorices: el día a día se lo puedes pedir a un **agente de IA**, como Claude Code o Cursor, y si prefieres hacerlo a mano o no usas agentes, tienes TortoiseGit. Los comandos aparecen para que **los reconozcas** cuando el agente los ejecute y sepas qué está haciendo.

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

Con el agente basta con decirle qué va en cada commit: *«haz un commit con la corrección del IVA y otro con el cambio del informe»*. Él se encarga del staging.

En TortoiseSVN conseguías algo parecido marcando y desmarcando casillas en el diálogo de commit. **TortoiseGit funciona igual**: las casillas del diálogo de commit son el staging.

## Un día normal

Cada paso se lo pides al agente con tus palabras (*«actualiza»*, *«¿qué he cambiado?»*, *«haz commit y súbelo»*). La tabla te dice qué comando usará, a qué equivale en SVN y, si prefieres hacerlo a mano, dónde está en TortoiseGit.

| Paso | Comando que verás | Equivale en SVN a | A mano en TortoiseGit |
|---|---|---|---|
| 1. Obtener el repositorio (solo la primera vez) | `git clone <url>` | `svn checkout` | **Git Clone…** |
| 2. Actualizar antes de empezar | `git pull` | `svn update` | **Pull…** |
| 3. Ver qué has cambiado | `git status`, `git diff` | `svn status`, `svn diff` | Iconos del Explorador, **Diff** |
| 4. Guardar los cambios | `git add …` + `git commit -m "…"` | `svn commit`, pero **solo en local** | **Git Commit → "rama"…** (marca archivos, escribe el mensaje) |
| 5. Publicar | `git push` | La segunda mitad de `svn commit` | **Push…** (o **Commit & Push** en el desplegable del botón *Commit*) |

Lo importante:

- **Hasta que no haces push, nadie más ve tus commits.**
- **`git add` se usa también para archivos modificados**, no solo para los nuevos. En SVN, `svn add` era solo para archivos nuevos.

### Pull son dos pasos: fetch y merge

`git pull` hace dos cosas seguidas: **trae** a tu repositorio los commits nuevos de GitHub (`git fetch`) y los **mezcla** con tu rama (`git merge`).

`git fetch` hace solo la primera: descarga lo nuevo, pero **no toca tus archivos ni tu rama**. Sirve para ver qué han subido los demás antes de mezclarlo, y por eso los agentes lo usan a menudo. TortoiseGit también tiene un botón **Fetch…** además de **Pull…**. En SVN no había equivalente: `svn update` siempre traía y aplicaba a la vez.

### Si el push es rechazado

Si alguien ha subido cambios después de tu último pull, GitHub rechaza el push con un mensaje tipo *"Updates were rejected because the remote contains work that you do not have locally"*. No pasa nada: hay que hacer pull (trae y mezcla sus cambios con los tuyos) y volver a hacer push. Normalmente el agente lo hace solo; a mano, **Pull** y **Push** en TortoiseGit.

Se parece al *"out of date"* de SVN, pero te lo encontrarás **mucho más a menudo**. SVN comprueba **archivo por archivo**: podías hacer commit aunque otros hubieran cambiado archivos distintos de los tuyos. Git comprueba **la rama entera**: basta con que alguien haya subido cualquier cosa a esa rama para que tu push se rechace, aunque no toque ninguno de tus archivos.

## Ver el historial

Pregúntale al agente: *«¿qué ha cambiado en Facturas.pas este mes y quién lo hizo?»*. Usará `git log` y te lo resumirá.

Si prefieres verlo tú, en TortoiseGit: botón derecho → TortoiseGit → **Show log**. Es casi idéntico al de TortoiseSVN.

<!-- solo-github -->
---

[← Anterior](02-instalacion-y-configuracion.md) · [Siguiente: Deshacer cambios →](04-deshacer-cambios.md)
<!-- /solo-github -->
