# 2. Instalación y configuración

## Instalar

Necesitas dos programas, **en este orden**:

1. **Git for Windows**: <https://git-scm.com/download/win>. Es Git en sí. Incluye la consola *Git Bash* y el gestor de credenciales.
2. **TortoiseGit**: <https://tortoisegit.org/download/>. Es el equivalente de TortoiseSVN: menús con el botón derecho en el Explorador de Windows. Usa por debajo el Git instalado en el paso 1.

Salvo que te indiquen otra cosa, en el instalador de Git for Windows puedes dejar las opciones por defecto.

> TortoiseSVN y TortoiseGit pueden convivir sin problema. Cada carpeta mostrará los iconos del sistema que la gestione.

## Configurar tu identidad

Git firma cada commit con un nombre y un correo. Configúralos **una vez** por equipo:

```bash
git config --global user.name "Nombre Apellido"
git config --global user.email "tu-correo@empresa.com"
```

Usa el **mismo correo que tengas en GitHub**, para que tus commits aparezcan asociados a tu cuenta.

## Ajuste recomendado

```bash
# Al hacer pull, si hay cambios tuyos y del servidor, mezclarlos con un merge
# (evita un aviso de Git que confunde mucho al principio)
git config --global pull.rebase false
```

En TortoiseGit todo esto está en *botón derecho → TortoiseGit → Settings → Git*.

## Autenticarte en GitHub

No necesitas configurar claves a mano. La primera vez que hagas `push` o `clone` de un repo privado, el **Git Credential Manager** (incluido en Git for Windows) abrirá el navegador para que inicies sesión en GitHub. A partir de ahí recuerda la sesión, y TortoiseGit usa la misma.

---

[← Anterior](01-por-que-git-es-distinto.md) · [Siguiente: El ciclo básico →](03-ciclo-basico.md)
