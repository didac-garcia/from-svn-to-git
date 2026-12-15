# 10. Usar la IA con Git sin romper nada

La IA es una ayuda excelente con Git, pero a veces propone, o directamente ejecuta, soluciones **destructivas** sin avisar. Este capítulo va de aprovecharla con red de seguridad, la uses de cualquiera de estas dos formas:

- **Un chat al que preguntas**, y luego haces tú lo que te dice (normalmente desde TortoiseGit).
- **Un agente que ejecuta Git por ti** (hace commits, cambia de rama, sube cambios…) y te pide permiso para cada comando.

En los dos casos tu papel es el mismo: **entender qué va a pasar antes de que pase**. Para eso sirven los conceptos de esta Guía.

## Si usas un agente que ejecuta Git

- **Lee cada comando antes de aprobarlo.** No hace falta saber escribirlo; sí saber qué hace. Si no lo reconoces, pídele que te lo explique antes de aceptarlo.
- **No le des permiso permanente** para comandos que publican o borran (`git push`, y cualquiera de la tabla de abajo). Que te pregunte cada vez.
- **Revisa el diff antes de cada commit** (con **Diff** en TortoiseGit, o en la propia herramienta). Eres el responsable de lo que se sube, aunque lo haya escrito la IA.
- **Que trabaje siempre en una rama**, nunca directamente en `main` (ver el [capítulo 7](07-github-flow.md)).

## Si usas un chat

Pídele que te dé los pasos **en TortoiseGit** si es lo que usas, y que te explique cada uno. Por ejemplo:

> "Estoy en la rama `corrige-iva`, hice Pull de `main` y tengo este error: [pega el error]. ¿Qué ha pasado y cómo lo resuelvo desde TortoiseGit sin perder mis cambios?"

Lo de **"sin perder mis cambios"** importa: si no lo dices, la solución más corta a menudo es borrarlos.

## Comandos que hay que leer dos veces

Si la IA propone o va a ejecutar uno de estos, **para y entiende qué va a pasar**:

| Comando | Qué puede destruir |
|---|---|
| `git reset --hard` | Todos tus cambios sin commit, sin posibilidad de recuperarlos |
| `git clean -fd` (o `-fdx`) | Borra del disco los archivos que no están versionados |
| `git restore .` / `git checkout -- .` | Descarta todos los cambios de la carpeta |
| `git push --force` / `git push -f` | Sobrescribe la rama en GitHub y puede borrar commits **de otros** |
| `git branch -D` | Borra una rama aunque tenga commits que no están en ninguna otra |
| `git rebase` sobre una rama compartida | Reescribe historial que otros ya tienen |

**Nunca** aceptes un `push --force` sobre `main`.

---

[← Anterior](09-diferencias-sin-equivalente.md) · [Volver al índice](../README.md)
