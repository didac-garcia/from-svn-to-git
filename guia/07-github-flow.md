# 7. Trabajar en GitHub: GitHub Flow

En SVN lo habitual es hacer commit directamente en `trunk`. En GitHub trabajaremos con **GitHub Flow**, un flujo sencillo con una regla de oro:

> **`main` siempre funciona. Nadie hace commit directamente en `main`: todo entra a través de un Pull Request.**

## El flujo

```mermaid
gitGraph
    commit id: "main estable"
    branch corrige-iva
    commit id: "Corrige cálculo"
    commit id: "Ajusta tras revisión"
    checkout main
    merge corrige-iva id: "PR #42 mezclado"
    commit id: "..."
```

1. **Actualiza `main` y crea una rama** para tu tarea.

   ```bash
   git switch main
   git pull
   git switch -c corrige-iva
   ```

2. **Trabaja y haz commits** en tu rama, tantos como quieras.

3. **Sube la rama** a GitHub.

   ```bash
   git push -u origin corrige-iva
   ```

4. **Abre un Pull Request (PR)** en GitHub. Tras el push, la web del repositorio muestra un botón **Compare & pull request**. Escribe un título claro y una descripción: qué cambia, por qué y cómo probarlo.

5. **Revisión.** Un compañero revisa el código en la web, comenta líneas concretas y aprueba o pide cambios. Si hay que corregir algo, haces nuevos commits en la misma rama y `git push`: el PR se actualiza solo.

6. **Merge.** Cuando el PR está aprobado, se pulsa **Merge pull request** en GitHub. Los cambios entran en `main`.

7. **Limpieza.** Borra la rama en GitHub (botón *Delete branch* del PR) y en tu equipo:

   ```bash
   git switch main
   git pull
   git branch -d corrige-iva
   ```

## ¿Qué es exactamente un Pull Request?

Es una **petición para mezclar tu rama en `main`**, acompañada de un espacio de conversación: el diff de todos los cambios, comentarios línea a línea, aprobaciones y, si el proyecto lo tiene configurado, comprobaciones automáticas (compilación, tests).

No existe nada parecido en SVN. Es la principal mejora en el día a día: **todo cambio lo ve al menos otra persona antes de llegar a `main`**.

## Revisar el PR de un compañero

En la pestaña **Files changed** del PR:

- Haz clic en el `+` junto a una línea para comentarla.
- Al terminar, pulsa **Review changes** y elige **Comment**, **Approve** o **Request changes**.

Si quieres probarlo en tu equipo:

```bash
git fetch
git switch corrige-iva     # Git crea la rama local a partir de la de GitHub
```

## Protección de `main`

Para que la regla de oro se cumpla, en GitHub se puede **proteger** la rama `main` (*Settings → Branches*): impedir pushes directos y exigir al menos una aprobación antes del merge. Si intentas hacer `git push` a `main` y te lo rechaza, es por esto: crea una rama y abre un PR.

---

[← Anterior](06-conflictos.md) · [Siguiente: Ignorar archivos →](08-gitignore.md)
