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

Si **no** chocan, Git sí te deja cambiar, y **los cambios se vienen contigo**: siguen en tu carpeta, sin commit, ahora sobre la otra rama. Viniendo de una carpeta por rama no es lo que esperas, y es fácil acabar haciendo commit en la rama equivocada. Lo más sencillo es no cambiar de rama con trabajo a medias: haz commit o descártalo antes.

## Lo esencial

Todo esto se lo puedes pedir tal cual a un agente de IA, como Claude Code o Cursor: *«crea una rama para corregir el IVA»*, *«tráete lo último de main»*. La tabla te dice qué comando usará y, si prefieres hacerlo a mano, dónde está en TortoiseGit.

| Acción | Comando que verás | A mano en TortoiseGit |
|---|---|---|
| Crear una rama y pasarte a ella | `git switch -c nombre` | **Create Branch…** (marca *Switch to new branch*) |
| Cambiar a otra rama | `git switch nombre` | **Switch/Checkout…** |
| Subir una rama nueva a GitHub | `git push -u origin nombre` | **Push…** |
| Traerte lo último de `main` a tu rama | `git pull origin main` | **Pull…** eligiendo la rama `main` remota |

La primera vez que subes una rama, Git la vincula con la de GitHub. A partir de ahí, Push y Pull ya saben adónde ir.

Si tu rama dura varios días, conviene traerte de vez en cuando lo último de `main`, para que el merge final sea fácil.

## Mezclar una rama (merge)

Con GitHub **casi nunca harás el merge tú**: se hace desde un *Pull Request* en la web. Lo verás en el [capítulo 7](07-github-flow.md).

<!-- solo-github -->
---

[← Anterior](04-deshacer-cambios.md) · [Siguiente: Conflictos →](06-conflictos.md)
<!-- /solo-github -->
