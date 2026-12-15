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

## Cambiar de rama no cambia de carpeta

Al cambiar de rama, **Git reescribe los archivos de tu carpeta en el sitio**. No hay una carpeta por rama como en SVN: la misma carpeta pasa a mostrar el código de la otra rama.

Si tienes cambios sin commit que chocan con la otra rama, Git no te dejará cambiar: haz commit antes o descártalos.

## Lo esencial

| Acción | En TortoiseGit | Comando que verás |
|---|---|---|
| Crear una rama y pasarte a ella | **Create Branch…** (marca *Switch to new branch*) | `git switch -c nombre` |
| Cambiar a otra rama | **Switch/Checkout…** | `git switch nombre` |
| Subir una rama nueva a GitHub | **Push…** | `git push -u origin nombre` |
| Traerte lo último de `main` a tu rama | **Pull…** eligiendo la rama `main` remota | `git pull origin main` |

La primera vez que subes una rama, Git la vincula con la de GitHub. A partir de ahí, Push y Pull ya saben adónde ir.

Si tu rama dura varios días, conviene traerte de vez en cuando lo último de `main`, para que el merge final sea fácil.

## Mezclar una rama (merge)

Con GitHub **casi nunca harás el merge tú**: se hace desde un *Pull Request* en la web. Lo verás en el [capítulo 7](07-github-flow.md).

## Nombres de rama

Usa nombres cortos y descriptivos, en minúsculas y con guiones: `corrige-iva`, `informe-ventas-mensual`. Si usáis un gestor de tareas, es útil incluir el identificador: `PROY-123-corrige-iva`.

---

[← Anterior](04-deshacer-cambios.md) · [Siguiente: Conflictos →](06-conflictos.md)
