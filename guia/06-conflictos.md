# 6. Conflictos

Un conflicto aparece cuando dos personas cambian **las mismas líneas** de un archivo y Git no puede decidir cuál vale. Es lo mismo que en SVN. Lo que cambia es **cuándo** te aparece.

## Cuándo aparecen

- Al hacer **Pull**, si alguien subió cambios en las mismas líneas que tú.
- Al traerte `main` a tu rama.
- Al mezclar una rama.

Git lo avisa claramente, con un mensaje como:

```text
CONFLICT (content): Merge conflict in Facturas.pas
Automatic merge failed; fix conflicts and then commit the result.
```

## Resolverlo con un agente de IA

Lo más directo es pedírselo a un agente de IA, como Claude Code o Cursor, por ejemplo:

> *Tengo un conflicto al traerme `main`. Combina los cambios de los dos lados con sentido y, si no está claro qué debe quedar, pregúntame. Comprueba que compila, explícame qué has hecho en cada archivo y no hagas el commit hasta que lo revise.*

Un conflicto aparece precisamente porque los dos cambios tocan lo mismo, así que juntarlos sin más no siempre tiene sentido: puede dejar código que no compila o lógica duplicada. Por eso se le pide criterio y que pregunte en caso de duda.

Que te explique qué ha conservado de cada lado sirve para que **sepas cómo ha quedado el cambio de tu compañero**. Esa explicación también es útil para quien revise después el Pull Request (lo verás en el [capítulo 7](07-github-flow.md)).

Si el resultado te convence, pídele que haga el commit. Si no, mientras no lo haya hecho puedes pedirle que **aborte el merge** y volverás a como estabas. El comando que usará es `git merge --abort`.

## Si prefieres hacerlo a mano: TortoiseGit

1. Los archivos en conflicto aparecen con un icono de advertencia.
2. Botón derecho sobre el archivo → TortoiseGit → **Edit conflicts**. Se abre TortoiseGitMerge, prácticamente igual que TortoiseMerge de SVN.
3. Elige qué bloque se queda (o combina ambos), guarda y marca **Mark as resolved**.
4. Cuando no queden conflictos, haz **commit** (TortoiseGit ya trae un mensaje preparado) y después **Push**.

Si te lías, mientras no hayas hecho ese commit puedes volver a como estabas: botón derecho → TortoiseGit → **Abort Merge**.

<!-- solo-github -->
---

[← Anterior](05-ramas.md) · [Siguiente: Trabajar en GitHub →](07-github-flow.md)
<!-- /solo-github -->
