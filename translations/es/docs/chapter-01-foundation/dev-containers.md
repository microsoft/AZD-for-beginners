# Contenedores de desarrollo y GitHub Codespaces para azd

**Navegación del capítulo:**
- **📚 Inicio del curso**: [AZD para principiantes](../../README.md)
- **📖 Capítulo actual**: Capítulo 1: Fundamentos e inicio rápido
- **⬅️ Anterior**: [Trae tu propia aplicación](bring-your-own-app.md)
- **🚀 Capítulo siguiente**: [Capítulo 2: Desarrollo con IA desde el inicio](../chapter-02-ai-development/README.md)

> Objetivo de revisión de comandos y configuración: `azd 1.37.2` (noviembre de 2026). Las compilaciones de contenedores y las implementaciones en Azure no se ejecutaron como parte de esta revisión.

## Introducción

Instalar azd, el entorno de ejecución del lenguaje adecuado, Docker y la CLI de Azure en cada equipo es una tarea tediosa, y es la razón número uno por la que un tutorial que «funciona en mi equipo» falla para otras personas. Un **contenedor de desarrollo** lo resuelve describiendo toda la cadena de herramientas en un archivo. Cualquiera que abra el proyecto en VS Code o GitHub Codespaces obtiene exactamente el mismo entorno, con azd ya instalado. En esta lección aprenderás a agregar uno.

## Objetivos de aprendizaje

Al final de esta lección, podrás:
- Entender qué es un contenedor de desarrollo y por qué resulta útil con azd
- Agregar un `.devcontainer/devcontainer.json` a un proyecto
- Incluir azd, la CLI de Azure y Docker mediante las características de Dev Container *características*
- Abrir el proyecto en GitHub Codespaces o VS Code

## Resultados de aprendizaje

Al completar esta lección, podrás:
- Crear un `devcontainer.json` para un proyecto de azd
- Agregar azd y las herramientas de Azure sin instalaciones manuales
- Ejecutar `azd up` desde un contenedor o Codespace

---

## ¿Qué es un contenedor de desarrollo?

Un contenedor de desarrollo es un entorno de desarrollo basado en Docker, definido por un `.devcontainer/devcontainer.json` archivo en tu repositorio. Cuando abres el proyecto:

- **VS Code** (con la extensión Dev Containers) compila el contenedor y se conecta a él.
- **GitHub Codespaces** compila el mismo contenedor en la nube y ofrece un editor basado en el navegador.

En ambos casos, cada colaborador obtiene herramientas idénticas: no hay que solucionar problemas preguntándose «¿instalaste azd?».

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Paso 1: Crear el archivo devcontainer

Crea `.devcontainer/devcontainer.json` en la raíz de tu proyecto:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

Función de cada parte:

| Clave | Propósito |
|-----|---------|
| `image` | El sistema operativo base del contenedor |
| `features` | Instaladores precompilados; en este caso: la CLI de Azure, **azd**, Docker y Node.js |
| `customizations.vscode.extensions` | Instala automáticamente las extensiones de VS Code para azd y Bicep |
| `forwardPorts` | Expone el puerto de tu aplicación al navegador |
| `postCreateCommand` | Se ejecuta una vez después de compilar el contenedor (en este caso, una comprobación básica) |

> La versión de la característica (`azd:0`) y la versión de la CLI instalada son diferentes. Establece la opción `version` de la característica en `"1.40.2"` para fijar la versión de la CLI; no uses una versión de la CLI como etiqueta de la característica. Esta versión fijada se actualizó el 10 de diciembre de 2026; la revisión de noviembre mencionada arriba sigue siendo histórica.

El repositorio del curso usa la imagen de desarrollo de Python 3.15/Debian Bookworm publicada
y Node.js 26 LTS. Las imágenes de la aplicación se probaron por separado;
esto no certifica una compilación completa de Codespaces o de las características de Dev Containers.

---

## Paso 2: Adaptar la característica al lenguaje de tu aplicación

Cambia la `node` característica por la que use tu aplicación:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Mantén `docker-in-docker` al compilar imágenes localmente. Una compilación configurada de forma remota en ACR (`docker.remoteBuild: true`) es una alternativa; el tipo de host por sí solo no siempre requiere Docker local.

---

## Paso 3: Abrirlo

**En VS Code:**
1. Instala la extensión **Dev Containers** .
2. Abre la carpeta del proyecto.
3. Haz clic en **Reabrir en un contenedor** cuando se te solicite (o ejecuta *Dev Containers: Reabrir en un contenedor*).

**En GitHub Codespaces:**
1. Envía el repositorio a GitHub.
2. Haz clic en **Code → Codespaces → Create codespace on main**.
3. Espera a que se compile el contenedor; azd estará listo en la terminal.

Si el comando posterior a la creación del repositorio no puede descargar paquetes de Python debido a
un error de negociación TLS, primero comprueba la red y las directrices de tu organización.
Si confías en el espejo público de PyPI de Tsinghua y tienes permiso para usarlo, puedes
volver a intentar el comando una vez en la terminal del contenedor, sin cambiar la configuración
del contenedor:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Esto envía las solicitudes de paquetes a ese espejo de terceros y mantiene activada la
verificación TLS. Es una solución alternativa opcional, no un requisito.

---

## Paso 4: Implementar desde el contenedor

azd ya está instalado en el contenedor, así que el flujo de trabajo normal funciona sin más:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **¿Por qué `--use-device-code`?** En un contenedor remoto o Codespace no hay un navegador local al que redirigir, así que iniciar sesión con un código de dispositivo es la opción más fiable. Tendrás que pegar un código en una pestaña del navegador para completar el inicio de sesión.

---

## Problemas frecuentes

| Problema | Solución |
|---------|-----|
| `azd up` no se puede compilar una imagen | Agrega la característica `docker-in-docker` a la configuración |
| El inicio de sesión en el navegador se bloquea en Codespaces | Usa `azd auth login --use-device-code` |
| Las herramientas varían entre compañeros de equipo | Fija la versión de la CLI mediante la opción `version` de la característica azd y fija las versiones de los entornos de ejecución de los lenguajes |
| No se puede acceder a la aplicación en el navegador | Agrega el puerto a `forwardPorts` |

---

## Resumen

- Un contenedor de desarrollo hace que la cadena de herramientas de azd sea reproducible para todos.
- Agrega azd, la CLI de Azure y Docker mediante las características de Dev Container *características*.
- Adapta la característica del lenguaje a tu aplicación y mantén `docker-in-docker` para los hosts de contenedores.
- Usa el inicio de sesión con código de dispositivo al trabajar dentro de Codespaces.

---

## 🔗 Navegación

| Dirección | Recurso |
|-----------|----------|
| **Anterior** | [Trae tu propia aplicación](bring-your-own-app.md) |
| **Inicio del capítulo** | [Capítulo 1: Fundamentos e inicio rápido](README.md) |
| **Capítulo siguiente** | [Capítulo 2: Desarrollo con IA desde el inicio](../chapter-02-ai-development/README.md) |

## 📖 Recursos relacionados

- [Instalación y configuración](installation.md)
- [Guía rápida de comandos](../../resources/cheat-sheet.md)
- [Especificación oficial de Dev Containers](https://containers.dev/)
- [Característica de contenedor de desarrollo de azd](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->