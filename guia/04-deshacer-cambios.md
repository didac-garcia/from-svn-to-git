# 4. Deshacer cambios

Git tiene varias formas de "deshacer" y **no son intercambiables**. Lo que toca depende de **dónde está** el cambio que quieres deshacer.

```mermaid
flowchart TD
    Q{¿Dónde está<br/>el cambio?}
    Q -- "Solo en mi carpeta<br/>(sin commit)" --> A["Descartarlo<br/>git restore"]
    Q -- "En un commit<br/>que NO he subido" --> C["Corregir el commit<br/>git commit --amend"]
    Q -- "En un commit<br/>que YA he subido" --> D["Commit que lo deshace<br/>git revert"]
```

## Descartar cambios sin commit

Vuelve a dejar el archivo como estaba en el último commit. **Los cambios se pierden.** Es el `svn revert` de toda la vida.

- **En TortoiseGit:** botón derecho → TortoiseGit → **Revert…**
- **Comando que verás:** `git restore <archivo>`

Ojo: en TortoiseGit se llama *Revert*, como en SVN, pero el comando `git revert` es otra cosa (ver más abajo).

## Corregir el último commit (todavía sin push)

Para cuando te has dejado un archivo o el mensaje tiene una errata.

- **En TortoiseGit:** en el diálogo de commit, marca **Amend Last Commit**.
- **Comando que verás:** `git commit --amend`

**Solo si no has hecho push.** Si ya lo subiste, otros pueden tener ese commit y reescribirlo les causará problemas.

## Deshacer un commit que ya está en GitHub

Se crea un **commit nuevo** que hace exactamente lo contrario del commit indicado. El historial no se reescribe: queda constancia de que se hizo y se deshizo. Es la forma segura con commits compartidos.

- **En TortoiseGit:** **Show log** → botón derecho sobre el commit → **Revert change by this commit**. Después, **Push**.
- **Comando que verás:** `git revert <hash>`

> Si la IA propone `git reset --hard` para "deshacer", para: **borra sin preguntar** todo lo que no esté en un commit.

<!-- solo-github -->
---

[← Anterior](03-ciclo-basico.md) · [Siguiente: Ramas →](05-ramas.md)
<!-- /solo-github -->
