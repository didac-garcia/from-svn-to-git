# 2. Instalación y configuración

## Instalar

Necesitas dos programas, **en este orden**:

1. **Git for Windows**: <https://git-scm.com/download/win>. Es Git en sí. Incluye la consola *Git Bash* y el gestor de credenciales.
2. **TortoiseGit**: <https://tortoisegit.org/download/>. Es el equivalente de TortoiseSVN: menús con el botón derecho en el Explorador de Windows. Usa por debajo el Git instalado en el paso 1.

Si usas `winget`:

```powershell
winget install --id Git.Git -e
winget install --id TortoiseGit.TortoiseGit -e
```

En el instalador de Git for Windows **deja las opciones por defecto**. En concreto, la de finales de línea ("Checkout Windows-style, commit Unix-style line endings") es la adecuada para trabajar en Windows.

> TortoiseSVN y TortoiseGit pueden convivir sin problema. Cada carpeta mostrará los iconos del sistema que la gestione.

## Configurar tu identidad

Git firma cada commit con un nombre y un correo. Configúralos **una vez** por equipo:

```bash
git config --global user.name "Nombre Apellido"
git config --global user.email "tu-correo@empresa.com"
```

Usa el **mismo correo que tengas en GitHub**, para que tus commits aparezcan asociados a tu cuenta.

## Ajustes recomendados

```bash
# La rama principal de los repos nuevos se llamará "main"
git config --global init.defaultBranch main

# Al hacer pull, si hay cambios tuyos y del servidor, mezclarlos con un merge
# (evita un aviso de Git que confunde mucho al principio)
git config --global pull.rebase false
```

Para ver tu configuración:

```bash
git config --global --list
```

En TortoiseGit todo esto está en *botón derecho → TortoiseGit → Settings → Git*.

## Autenticarte en GitHub

No necesitas configurar claves a mano. La primera vez que hagas `push` o `clone` de un repo privado, el **Git Credential Manager** (incluido en Git for Windows) abrirá el navegador para que inicies sesión en GitHub. A partir de ahí recuerda la sesión, y TortoiseGit usa la misma.

Si tu cuenta de GitHub tiene la verificación en dos pasos activada (debería), funciona igual: la validación se hace en el navegador.

## Comprobar que todo funciona

```bash
git --version
```

Y en el Explorador, al hacer botón derecho sobre una carpeta, debería aparecer **Git Clone…** y el submenú **TortoiseGit**.

---

[← Anterior](01-por-que-git-es-distinto.md) · [Siguiente: El ciclo básico →](03-ciclo-basico.md)
