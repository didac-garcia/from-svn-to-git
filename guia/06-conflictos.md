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

## Cómo se ven

Dentro del archivo, Git marca la zona en conflicto:

```text
<<<<<<< HEAD
  Total := Base * 1.21;
=======
  Total := Base * (1 + TipoIVA);
>>>>>>> corrige-iva
```

- Entre `<<<<<<< HEAD` y `=======`: **tu versión** (la de la rama en la que estás).
- Entre `=======` y `>>>>>>>`: **la versión que llega**.

## Resolverlo con TortoiseGit

1. Los archivos en conflicto aparecen con un icono de advertencia.
2. Botón derecho sobre el archivo → TortoiseGit → **Edit conflicts**. Se abre TortoiseGitMerge, prácticamente igual que TortoiseMerge de SVN.
3. Elige qué bloque se queda (o combina ambos), guarda y marca **Mark as resolved**.
4. Cuando no queden conflictos, haz **commit** (TortoiseGit ya trae un mensaje preparado) y después **Push**.

Si te lías, mientras no hayas hecho ese commit puedes volver a como estabas: botón derecho → TortoiseGit → **Abort Merge**.

## Si el conflicto lo resuelve la IA

La IA puede resolver conflictos, pero **revisa el resultado** antes de dar el commit por bueno: es fácil que se quede con una versión y descarte cambios de un compañero sin avisar. Comprueba con **Diff** que no han quedado marcas `<<<<<<<` y que el código tiene sentido.

## Cómo tener menos conflictos

- **Haz Pull a menudo** y, si trabajas en una rama, tráete `main` con frecuencia.
- **Ramas cortas**: una rama que vive dos días da muchos menos conflictos que una que vive dos meses.
- **Commits pequeños y centrados**: no mezcles una corrección con un reformateo masivo del archivo.
- **No reformatees archivos enteros** si no es necesario (tampoco dejes que la IA lo haga): cada línea reformateada es un posible conflicto para otro.

---

[← Anterior](05-ramas.md) · [Siguiente: Trabajar en GitHub →](07-github-flow.md)
