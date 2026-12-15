# 8. Ignorar archivos: `.gitignore`

En SVN los archivos a ignorar se configuran con la propiedad `svn:ignore` en cada carpeta (en TortoiseSVN, *Add to ignore list*). En Git se usa un **archivo de texto llamado `.gitignore`**, normalmente en la raíz del repositorio.

## Cómo funciona

Cada línea es un patrón:

```gitignore
# Las líneas que empiezan por # son comentarios

# Cualquier .exe o .dcu, en cualquier carpeta
*.exe
*.dcu

# La carpeta Output, solo en la raíz
/Output/

# Cualquier carpeta llamada __history
__history/

# Excepción: este .exe sí se versiona
!Recursos/logo.exe
```

Los comentarios deben ir en su propia línea: un `#` al final de un patrón no se interpreta como comentario.

- `*` vale por cualquier texto.
- Una `/` al final indica que es una carpeta.
- Una `/` al principio lo limita a la raíz del repo.
- `!` crea una excepción.

El `.gitignore` **se versiona como cualquier otro archivo**: haces commit y todo el equipo ignora lo mismo. En SVN, `svn:ignore` también se versionaba, pero por carpeta y escondido en propiedades.

> TortoiseGit: botón derecho sobre un archivo sin versionar → TortoiseGit → **Add to ignore list**. Añade la línea al `.gitignore` por ti.

## Plantillas

No hace falta empezar de cero. GitHub mantiene plantillas para la mayoría de lenguajes y entornos en <https://github.com/github/gitignore>, y te ofrece elegir una al crear un repositorio nuevo.

## "Lo he añadido al `.gitignore` y sigue apareciendo"

El `.gitignore` solo afecta a archivos **que Git todavía no sigue**. Si el archivo ya estaba en un commit, hay que dejar de seguirlo (sin borrarlo del disco):

```bash
git rm --cached archivo.local
git commit -m "Deja de versionar archivo.local"
```

## Carpetas vacías

Git **no versiona carpetas vacías**, solo archivos. Si necesitas que exista una carpeta vacía, el truco habitual es poner dentro un archivo vacío llamado `.gitkeep`.

---

[← Anterior](07-github-flow.md) · [Siguiente: Lo que en SVN existía y en Git no →](09-diferencias-sin-equivalente.md)
