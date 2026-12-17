# 4. Deshacer cambios

Git tiene varias formas de "deshacer" y **no son intercambiables**. Lo que toca depende de **dónde está** el cambio que quieres deshacer.

A un agente de IA, como Claude Code o Cursor, basta con decirle qué quieres deshacer y él elige la forma adecuada. Este capítulo es para que entiendas qué hace en cada caso.

```mermaid
flowchart TD
    Q{¿Dónde está<br/>el cambio?}
    Q -- "Solo en mi carpeta<br/>(sin commit)" --> A["Descartarlo<br/>git restore"]
    Q -- "En un commit<br/>que NO he subido" --> C["Corregir el commit<br/>git commit --amend"]
    Q -- "En un commit<br/>que YA he subido" --> D["Commit que lo deshace<br/>git revert"]
```

## Descartar cambios sin commit

Vuelve a dejar el archivo como estaba en el último commit. **Los cambios se pierden.** Es el `svn revert` de toda la vida.

- **Al agente:** *«descarta mis cambios en Facturas.pas»*.
- **Comando que verás:** `git restore <archivo>`
- **A mano en TortoiseGit:** botón derecho → TortoiseGit → **Revert…**

Ojo: en TortoiseGit se llama *Revert*, como en SVN, pero el comando `git revert` es otra cosa (ver más abajo).

## Corregir el último commit (todavía sin push)

Para cuando te has dejado un archivo o el mensaje tiene una errata.

- **Al agente:** *«añade este archivo al último commit»* o *«corrige el mensaje del último commit»*.
- **Comando que verás:** `git commit --amend`
- **A mano en TortoiseGit:** en el diálogo de commit, marca **Amend Last Commit**.

**Solo si no has hecho push.** Si ya lo subiste, otros pueden tener ese commit y reescribirlo les causará problemas.

## Deshacer un commit que ya está en GitHub

Se crea un **commit nuevo** que hace exactamente lo contrario del commit indicado. El historial no se reescribe: queda constancia de que se hizo y se deshizo. Es la forma segura con commits compartidos.

- **Al agente:** *«deshaz el commit de ayer que cambió el cálculo del IVA y súbelo»*.
- **Comando que verás:** `git revert <hash>`
- **A mano en TortoiseGit:** **Show log** → botón derecho sobre el commit → **Revert change by this commit**. Después, **Push**.

> También verás `git reset --hard`. Es la orden más delicada de esta Guía. Sin más argumentos, **borra sin preguntar** todo lo que no esté en un commit, y eso no se puede recuperar. Con un destino (`git reset --hard HEAD~1`, o un hash), además **descarta commits enteros** de tu rama. Si el agente la propone, pídele antes que te diga exactamente qué se perderá.

<!-- solo-github -->
---

[← Anterior](03-ciclo-basico.md) · [Siguiente: Ramas →](05-ramas.md)
<!-- /solo-github -->
