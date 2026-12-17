# 8. Ignorar archivos: `.gitignore`

En SVN los archivos a ignorar se configuran con la propiedad `svn:ignore` en cada carpeta (en TortoiseSVN, *Add to ignore list*). En Git se usa un **archivo de texto llamado `.gitignore`**, normalmente en la raíz del repositorio.

## Cómo funciona

Cada línea es un patrón de archivos o carpetas a ignorar. Un punto de partida para un proyecto Delphi:

```gitignore
# Lo que genera la compilación
*.dcu
Win32/
Win64/

# Archivos propios del IDE y de cada equipo
__history/
__recovery/
*.local
*.identcache
*.dsk
*.stat
*.~*
```

Si tu proyecto es en Delphi, GitHub mantiene una plantilla más completa: [Delphi.gitignore](https://github.com/github/gitignore/blob/main/Delphi.gitignore). En el [mismo repositorio](https://github.com/github/gitignore) hay plantillas parecidas para otros lenguajes y entornos.

Conviene tener el `.gitignore` listo **antes del primer commit**: como verás más abajo, sacar después un archivo que ya se ha versionado no es tan sencillo.

El `.gitignore` **se versiona como cualquier otro archivo**: haces commit y todo el equipo ignora lo mismo. En SVN, `svn:ignore` también se versionaba, pero por carpeta y escondido en propiedades.

> TortoiseGit: botón derecho sobre un archivo sin versionar → TortoiseGit → **Add to ignore list**. Añade la línea al `.gitignore` por ti.

Ojo: el `.gitignore` solo afecta a archivos que Git **todavía no sigue**. Si un archivo ya estaba en un commit, añadirlo al `.gitignore` no lo saca del repositorio.

## Carpetas vacías

Git **no versiona carpetas**, solo archivos: una carpeta vacía no existe para Git.

En la práctica, si el proyecto espera encontrar una carpeta (de recursos, de datos de prueba, de salida…) y en tu equipo está vacía, **no llegará a quien clone el repositorio**, y algo puede fallar porque la carpeta no está.

La convención habitual es dejar dentro un archivo vacío llamado `.gitkeep`. Git no le da ningún significado especial: solo sirve para que la carpeta tenga algo que versionar.

<!-- solo-github -->
---

[← Anterior](07-github-flow.md) · [Siguiente: Lo que en SVN existía y en Git no →](09-diferencias-sin-equivalente.md)
<!-- /solo-github -->
