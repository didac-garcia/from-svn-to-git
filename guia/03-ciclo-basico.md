# 3. El ciclo básico

## Las tres zonas (y el servidor)

En SVN tus cambios están en la copia de trabajo y, con `svn commit`, pasan al servidor. En Git hay **una parada intermedia** y **un paso más**:

```mermaid
flowchart LR
    W[Carpeta de trabajo<br/><i>working directory</i>] -- git add --> S[Área de preparación<br/><i>staging / index</i>]
    S -- git commit --> L[(Tu repositorio local)]
    L -- git push --> R[(GitHub<br/>origin)]
    R -- git pull --> W
```

- **Carpeta de trabajo**: los archivos que editas, igual que en SVN.
- **Área de preparación (staging)**: la "lista de la compra" del próximo commit. Con `git add` decides **qué cambios** entran en él.
- **Repositorio local**: donde quedan guardados tus commits.
- **origin**: el repositorio en GitHub.

### ¿Para qué sirve el staging?

Para hacer commits con sentido. Si has tocado cinco archivos pero tres son de una corrección y dos de otra, puedes añadir los tres primeros, hacer commit, y luego los otros dos en otro commit.

En SVN conseguías algo parecido marcando y desmarcando casillas en el diálogo de commit de TortoiseSVN. **TortoiseGit funciona igual**: las casillas del diálogo de commit hacen el `git add` por ti.

## Un día normal

### 1. Obtener el repositorio (solo la primera vez)

```bash
git clone https://github.com/organizacion/proyecto.git
cd proyecto
```

> TortoiseGit: botón derecho en la carpeta donde quieras el proyecto → **Git Clone…**

Es el `svn checkout` de toda la vida, pero te trae el repositorio completo.

### 2. Actualizar antes de empezar

```bash
git pull
```

> TortoiseGit: botón derecho → TortoiseGit → **Pull…**

Equivale a `svn update`.

### 3. Trabajar y mirar qué has cambiado

```bash
git status       # qué archivos han cambiado y en qué zona están
git diff         # qué líneas has cambiado (aún sin preparar)
```

> TortoiseGit: los iconos del Explorador, igual que en TortoiseSVN, y botón derecho → **Diff**.

### 4. Preparar y hacer commit

```bash
git add Unidad1.pas Unidad2.pas    # o "git add ." para todo
git commit -m "Corrige el cálculo del IVA en facturas rectificativas"
```

> TortoiseGit: botón derecho → **Git Commit → "main"…**. Marca los archivos, escribe el mensaje y pulsa *Commit*.

Importante: **`git add` se usa también para archivos modificados**, no solo para los nuevos. En SVN `svn add` era solo para archivos nuevos.

### 5. Publicar

```bash
git push
```

> TortoiseGit: botón derecho → TortoiseGit → **Push…**. También puedes elegir **Commit & Push** en el desplegable del botón *Commit* para hacerlo todo de una vez.

Hasta que no haces push, **nadie más ve tus commits**.

### Si el push es rechazado

Si alguien ha subido cambios después de tu último `pull`, Git rechaza el push con un mensaje tipo *"Updates were rejected because the remote contains work that you do not have locally"*. No pasa nada:

```bash
git pull    # trae y mezcla sus cambios con los tuyos
git push    # ahora sí
```

Es lo mismo que en SVN cuando te decía *"out of date"* y tenías que hacer update antes de commit.

## Ver el historial

```bash
git log --oneline          # un commit por línea: hash + mensaje
git log --oneline -10      # solo los 10 últimos
git log -- Unidad1.pas     # solo los que tocan ese archivo
git show a3f9c21           # qué cambió en un commit concreto
```

> TortoiseGit: botón derecho → TortoiseGit → **Show log**. Es casi idéntico al de TortoiseSVN.

Para todo lo demás (buscar quién cambió una línea, filtrar por autor o fecha…), pregúntale a la IA describiendo lo que buscas. Ver el [capítulo 10](10-ia-y-git.md).

## Escribir buenos mensajes de commit

- Primera línea corta (unos 50–70 caracteres) que diga **qué** hace el cambio, en imperativo: *"Corrige…"*, *"Añade…"*, *"Elimina…"*.
- Si hace falta, una línea en blanco y después el **por qué**.
- Mejor varios commits pequeños con sentido que uno enorme con "cambios varios".

---

[← Anterior](02-instalacion-y-configuracion.md) · [Siguiente: Deshacer cambios →](04-deshacer-cambios.md)
