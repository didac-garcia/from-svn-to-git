# 10. Usar la IA con Git sin romper nada

Una IA es una ayuda excelente para Git: te explica mensajes de error, te encuentra el comando exacto para lo que quieres y te guía en situaciones raras. Pero a veces propone soluciones **destructivas** sin avisar. Este capítulo va de aprovecharla con red de seguridad.

## Cómo pedir ayuda

Dale **contexto real**, no una descripción vaga:

- Qué querías hacer y qué has hecho.
- La salida de `git status` (y, si viene al caso, de `git log --oneline -5`).
- El mensaje de error **completo**, copiado tal cual.

Y pídele que **explique cada comando antes de que lo ejecutes**. Por ejemplo:

> "Estoy en la rama `corrige-iva`, hice `git pull origin main` y tengo este error: [pega el error]. Esta es la salida de `git status`: [pégala]. ¿Qué ha pasado y cómo lo resuelvo sin perder mis cambios? Explícame qué hace cada comando."

Lo de **"sin perder mis cambios"** importa: si no lo dices, la solución más corta a menudo es borrarlos.

## Comandos que hay que leer dos veces

Si la IA (o cualquier página de internet) te propone uno de estos, **para y entiende qué va a pasar** antes de ejecutarlo:

| Comando | Qué puede destruir |
|---|---|
| `git reset --hard` | Todos tus cambios sin commit, sin posibilidad de recuperarlos |
| `git clean -fd` (o `-fdx`) | Borra del disco los archivos que no están versionados |
| `git restore .` / `git checkout -- .` | Descarta todos los cambios de la carpeta |
| `git push --force` / `git push -f` | Sobrescribe la rama en GitHub y puede borrar commits **de otros** |
| `git branch -D` | Borra una rama aunque tenga commits que no están en ninguna otra |
| `git rebase` sobre una rama compartida | Reescribe historial que otros ya tienen |

**Nunca** hagas `push --force` sobre `main`.

## Antes de ejecutar algo que no entiendes del todo

1. **Mira dónde estás**: `git status`.
2. **Haz commit** (aunque sea provisional) de lo que no quieras perder. Lo que está en un commit se puede recuperar casi siempre; lo que no, no.
3. **Crea una rama de respaldo**, que no cuesta nada:

   ```bash
   git branch respaldo-antes-de-arreglar
   ```

4. Ejecuta los comandos **de uno en uno** y mira el resultado de cada uno.
5. Si algo sale mal, recuerda [`git reflog`](04-deshacer-cambios.md#red-de-seguridad-git-reflog).

## Qué no pegar en una IA

Revisa lo que copias antes de pegarlo: nada de contraseñas, tokens, cadenas de conexión ni datos de clientes. Si el error incluye una URL o un archivo de configuración, revisa que no lleve credenciales.

---

[← Anterior](09-diferencias-sin-equivalente.md) · [Volver al índice](../README.md)
