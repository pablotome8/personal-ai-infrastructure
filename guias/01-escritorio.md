# 01 · Relevar a un agente

[Inicio](../README.md) · [Siguiente · Servidor](02-servidor.md)

Usa Git y un cliente de IA de tu elección, por ejemplo Codex, OpenCode o Antigravity. Dos conversaciones del mismo cliente bastan. Copia la carpeta [ejemplo](../ejemplo) a un directorio de trabajo nuevo fuera de este repositorio. Abre esa copia y ejecuta `git init -b main` si aún no es un proyecto.

Lee [AGENTS.md](../ejemplo/AGENTS.md), la [skill de relevo](../ejemplo/skills/relevo/SKILL.md) y la [plantilla](../ejemplo/RELEVO.md). Si tu cliente no descubre instrucciones locales, adjúntalas manualmente. El ejemplo funciona sin instalar skills globales.

## Crea la copia una sola vez

Desde la carpeta del repositorio, si aún no has copiado el ejemplo, elige el bloque de tu plataforma. Si el destino existe, elige otra carpeta.

**Linux con Bash**

```bash
test ! -e ../relevo-demo && cp -R ejemplo ../relevo-demo && cd ../relevo-demo && git init -b main
```

**Windows con PowerShell 7**

```powershell
if (Test-Path ../relevo-demo) { throw 'El destino ya existe' }
Copy-Item ejemplo ../relevo-demo -Recurse -ErrorAction Stop
Set-Location ../relevo-demo
git init -b main
```

Abre relevo-demo como carpeta del editor. Confirma la ruta con `git rev-parse --show-toplevel`. Si nunca has configurado Git y solo vas a practicar, puedes usar una identidad ficticia exclusivamente en ese directorio.

```sh
git config --local user.name "Proyecto de ensayo"
git config --local user.email "demo@ejemplo.invalid"
```

## Conversación A

> Crea index.html con tres libros inventados y autores distintos. Debe abrirse sin conexión, con HTML semántico. Deja pendiente el filtro por autor. Revisa lo que puedas probar y actualiza RELEVO.md siguiendo la receta de relevo.

Abre la página localmente. Revisa `git status --short` y el contenido de cada archivo nuevo. Guarda el avance localmente una vez revisado.

```sh
git add AGENTS.md RELEVO.md skills/relevo/SKILL.md index.html
git diff --cached
```

Si coincide con lo que quieres conservar, ejecuta `git commit -m "feat: mostrar tres libros de ejemplo"` con tu identidad de Git configurada.

## Conversación B

> Lee AGENTS.md y RELEVO.md. Contrasta el último commit y el estado local. Resume qué falta e implementa el filtro por autor sin dependencias. Incluye una etiqueta accesible y un estado sin resultados.

Prueba un autor conocido, uno inexistente y el campo vacío. Debes ver uno, cero y tres libros. Recorre el formulario con el teclado. Si la segunda sesión no encuentra el trabajo, compara `git branch --show-current`, `git rev-parse HEAD` y `git status --short` en las dos ubicaciones. Ningún mensaje del chat reemplaza un archivo que solo existe en otro ordenador.
