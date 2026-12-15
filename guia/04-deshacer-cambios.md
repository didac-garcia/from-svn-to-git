# 4. Deshacer cambios

Git tiene varias formas de "deshacer" y **no son intercambiables**. Lo que debes usar depende de **dónde está** el cambio que quieres deshacer.

```mermaid
flowchart TD
    Q{¿Dónde está<br/>el cambio?}
    Q -- "Solo en mi carpeta<br/>(sin git add)" --> A["git restore archivo"]
    Q -- "En un commit<br/>que NO he subido" --> C["git commit --amend"]
    Q -- "En un commit<br/>que YA he subido" --> D["git revert hash"]
```

## Descartar cambios en un archivo (sin `git add`)

```bash
git restore Unidad1.pas
```

Vuelve a dejar el archivo como estaba en el último commit. **Los cambios se pierden.** Es el `svn revert` de toda la vida.

> TortoiseGit: botón derecho → TortoiseGit → **Revert…**. Ojo, el nombre en TortoiseGit es *Revert*, como en SVN, pero equivale a `git restore`, no a `git revert`.

## Corregir el último commit (todavía sin push)

¿Te has dejado un archivo o el mensaje tiene una errata?

```bash
git add ArchivoOlvidado.pas
git commit --amend -m "Mensaje corregido"
```

> TortoiseGit: en el diálogo de commit, marca **Amend Last Commit**.

**Solo si no has hecho push.** Si ya lo subiste, otros pueden tener ese commit y reescribirlo les causará problemas.

## Deshacer un commit que ya está en GitHub

```bash
git revert a3f9c21
git push
```

Crea un **commit nuevo** que hace exactamente lo contrario del commit indicado. El historial no se reescribe: queda constancia de que se hizo y se deshizo. Es la forma segura con commits compartidos.

> TortoiseGit: **Show log** → botón derecho sobre el commit → **Revert change by this commit**.

> En internet y en las respuestas de la IA verás a menudo `git reset --hard`. **Borra sin preguntar** todo lo que no esté en un commit. Ver el [capítulo 10](10-ia-y-git.md).

---

[← Anterior](03-ciclo-basico.md) · [Siguiente: Ramas →](05-ramas.md)
