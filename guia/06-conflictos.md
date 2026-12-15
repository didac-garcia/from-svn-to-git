# 6. Conflictos

Un conflicto aparece cuando dos personas cambian **las mismas líneas** de un archivo y Git no puede decidir cuál vale. Es lo mismo que en SVN. Lo que cambia es **cuándo** te aparece.

## Cuándo aparecen

- Al hacer `git pull`, si alguien subió cambios en las mismas líneas que tú.
- Al hacer `git merge` de una rama.
- Al traerte `main` a tu rama (`git pull origin main`).

Git te lo dice claramente:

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

## Resolverlo

### Con TortoiseGit (recomendado)

1. Los archivos en conflicto aparecen con un icono de advertencia.
2. Botón derecho sobre el archivo → TortoiseGit → **Edit conflicts**. Se abre TortoiseGitMerge, prácticamente igual que TortoiseMerge de SVN.
3. Elige qué bloque se queda (o combina ambos), guarda y marca **Mark as resolved**.
4. Cuando no queden conflictos, haz **commit** (TortoiseGit ya trae un mensaje de merge preparado) y después **push**.

### Con la línea de comandos

```bash
git status                     # lista los archivos en conflicto ("both modified")
# edita cada archivo: deja el código correcto y borra las marcas <<<<<<<, =======, >>>>>>>
git add Facturas.pas           # marca el archivo como resuelto
git commit                     # cierra el merge
git push
```

## Si te lías: abortar

Mientras no hayas hecho el commit final, puedes volver a como estabas antes del merge:

```bash
git merge --abort
```

> TortoiseGit: botón derecho → TortoiseGit → **Abort Merge**.

## Cómo tener menos conflictos

- **Haz `pull` a menudo** y, si trabajas en una rama, tráete `main` con frecuencia.
- **Ramas cortas**: una rama que vive dos días da muchos menos conflictos que una que vive dos meses.
- **Commits pequeños y centrados**: no mezcles una corrección con un reformateo masivo del archivo.
- **No reformatees archivos enteros** si no es necesario: cada línea reformateada es un posible conflicto para otro.

---

[← Anterior](05-ramas.md) · [Siguiente: Trabajar en GitHub →](07-github-flow.md)
