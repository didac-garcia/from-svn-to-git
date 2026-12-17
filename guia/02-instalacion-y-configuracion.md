# 2. Instalación y configuración

## Instalar

Necesitas dos programas, **en este orden**:

1. **Git for Windows**: <https://git-scm.com/download/win>. Es Git en sí. Lo usan por debajo TortoiseGit, tu IDE y los agentes de IA, como Claude Code o Cursor.
2. **TortoiseGit**: <https://tortoisegit.org/download/>. Es el equivalente de TortoiseSVN: menús con el botón derecho en el Explorador de Windows.

Salvo que te indiquen otra cosa, en el instalador de Git for Windows puedes dejar las opciones por defecto.

> TortoiseSVN y TortoiseGit pueden convivir sin problema. Cada carpeta mostrará los iconos del sistema que la gestione.

## Configurar tu identidad

Git firma cada commit con un nombre y un correo. Se configura **una vez** por equipo.

En TortoiseGit: botón derecho → TortoiseGit → **Settings → Git**, y rellena *Name* y *Email*.

Usa el **mismo correo que tengas en GitHub**, para que tus commits aparezcan asociados a tu cuenta.

> **Comandos equivalentes**, por si se lo pides al agente de IA: `git config --global user.name "…"` y `git config --global user.email "…"`.

## Ajustes recomendados

Pídeselo una vez al agente, o ejecútalo tú:

```bash
# La rama principal de los repos nuevos se llamará "main"
git config --global init.defaultBranch main

# Al hacer Pull con cambios tuyos y del servidor a la vez, mezclarlos con un merge
# (evita un error que confunde mucho al principio)
git config --global pull.rebase false
```

## Autenticarte en GitHub

No necesitas configurar claves a mano. La primera vez que te conectes a GitHub (al clonar o al hacer push), se abrirá el navegador para que inicies sesión. A partir de ahí la sesión queda recordada, tanto para TortoiseGit como para cualquier otra herramienta que use Git.

<!-- solo-github -->
---

[← Anterior](01-por-que-git-es-distinto.md) · [Siguiente: El ciclo básico →](03-ciclo-basico.md)
<!-- /solo-github -->
