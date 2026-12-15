# 5. Ramas

## Por qué en Git se usan tanto

En SVN crear una rama es copiar una carpeta en el servidor, y mezclarla después suele dar miedo. Por eso muchos equipos trabajan todos directamente sobre `trunk`.

En Git una rama es **una etiqueta que apunta a un commit**. Se crea al instante, sin conexión, y los merges suelen salir bien porque Git sabe exactamente desde qué punto se separaron las ramas. Por eso lo normal es **una rama por tarea**, aunque sea pequeña.

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch corrige-iva
    commit id: "C"
    commit id: "D"
    checkout main
    commit id: "E"
    merge corrige-iva
    commit id: "F"
```

`main` sigue avanzando (E) mientras trabajas en tu rama (C, D). Al terminar, se mezcla con un merge.

## Lo esencial

```bash
git branch                       # ver las ramas locales (la actual con *)
git branch -a                    # ver también las ramas de GitHub
git switch -c corrige-iva        # crear una rama nueva y cambiarse a ella
git switch main                  # cambiar a otra rama existente
git branch -d corrige-iva        # borrar una rama local ya mezclada
```

> TortoiseGit: botón derecho → TortoiseGit → **Create Branch…** (marca *Switch to new branch*) y **Switch/Checkout…** para cambiar.

Al cambiar de rama, **Git cambia los archivos de tu carpeta en el sitio**. No hay una carpeta por rama como en SVN. Si tienes cambios sin commit que entran en conflicto con la otra rama, Git no te dejará cambiar: haz commit antes o descártalos.

## Subir una rama a GitHub

La primera vez que subes una rama nueva hay que decirle a Git con qué rama de `origin` se corresponde:

```bash
git push -u origin corrige-iva
```

A partir de ahí basta con `git push` y `git pull`.

> TortoiseGit: el diálogo **Push…** lo hace solo. Asegúrate de que la rama remota tiene el mismo nombre.

## Mezclar una rama (merge)

Para llevar los cambios de `corrige-iva` a `main`:

```bash
git switch main
git pull                  # asegúrate de tener main al día
git merge corrige-iva
git push
```

> TortoiseGit: estando en `main`, botón derecho → TortoiseGit → **Merge…** y elige la rama.

En la práctica, con GitHub **casi nunca harás este merge a mano**: se hace desde un *Pull Request* en la web. Lo verás en el [capítulo 7](07-github-flow.md).

## Traerte lo último de `main` a tu rama

Si tu rama dura varios días y `main` ha avanzado, conviene ir trayéndote esos cambios para que el merge final sea fácil:

```bash
git switch corrige-iva
git pull origin main      # trae main de GitHub y lo mezcla en tu rama
```

## Nombres de rama

Usa nombres cortos y descriptivos, en minúsculas y con guiones: `corrige-iva`, `informe-ventas-mensual`. Si usáis un gestor de tareas, es útil incluir el identificador: `PROY-123-corrige-iva`.

---

[← Anterior](04-deshacer-cambios.md) · [Siguiente: Conflictos →](06-conflictos.md)
