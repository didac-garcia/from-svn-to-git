# 4. Deshacer cambios

Git tiene varias formas de "deshacer" y **no son intercambiables**. Lo que debes usar depende de **dónde está** el cambio que quieres deshacer.

```mermaid
flowchart TD
    Q{¿Dónde está<br/>el cambio?}
    Q -- "Solo en mi carpeta<br/>(sin git add)" --> A["git restore archivo"]
    Q -- "En staging<br/>(hice git add)" --> B["git restore --staged archivo"]
    Q -- "En un commit<br/>que NO he subido" --> C["git commit --amend<br/>o git reset --soft HEAD~1"]
    Q -- "En un commit<br/>que YA he subido" --> D["git revert hash"]
```

## Descartar cambios en un archivo (sin `git add`)

```bash
git restore Unidad1.pas
```

Vuelve a dejar el archivo como estaba en el último commit. **Los cambios se pierden.** Es el `svn revert` de toda la vida.

> TortoiseGit: botón derecho → TortoiseGit → **Revert…**. Ojo, el nombre en TortoiseGit es *Revert*, como en SVN, pero equivale a `git restore`, no a `git revert`.

## Sacar un archivo del staging (después de `git add`)

```bash
git restore --staged Unidad1.pas
```

El archivo sale de la "lista de la compra" del próximo commit, pero **tus cambios se mantienen** en la carpeta.

> TortoiseGit: en el diálogo de commit, basta con desmarcar la casilla.

## Corregir el último commit (todavía sin push)

¿Te has dejado un archivo o el mensaje tiene una errata?

```bash
git add ArchivoOlvidado.pas
git commit --amend -m "Mensaje corregido"
```

> TortoiseGit: en el diálogo de commit, marca **Amend Last Commit**.

¿Prefieres deshacer el commit pero conservar los cambios para rehacerlo?

```bash
git reset --soft HEAD~1
```

**Solo si no has hecho push.** Si ya lo subiste, otros pueden tener ese commit y reescribirlo les causará problemas.

## Deshacer un commit que ya está en GitHub

```bash
git revert a3f9c21
git push
```

Crea un **commit nuevo** que hace exactamente lo contrario del commit indicado. El historial no se reescribe: queda constancia de que se hizo y se deshizo. Es la forma segura con commits compartidos.

> TortoiseGit: **Show log** → botón derecho sobre el commit → **Revert change by this commit**.

## `git reset --hard`: el comando peligroso

Verás `git reset --hard` en muchas respuestas de internet y de la IA. **Borra sin preguntar** todos los cambios que no estén en un commit. No lo uses salvo que sepas exactamente qué vas a perder.

## Red de seguridad: `git reflog`

Si has hecho un commit, aunque luego lo "pierdas" (un reset, cambiar de rama…), Git lo guarda un tiempo:

```bash
git reflog
```

Muestra todo lo que ha apuntado `HEAD` últimamente, con sus hashes. Si encuentras el commit perdido, puedes volver a él o crear una rama a partir de él. Lo que **nunca** llegó a estar en un commit no aparece aquí.

---

[← Anterior](03-ciclo-basico.md) · [Siguiente: Ramas →](05-ramas.md)
