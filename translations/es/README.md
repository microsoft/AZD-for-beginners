# AZD para principiantes: una ruta de aprendizaje estructurada

![AZD para principiantes](../../translated_images/es/azdbeginners.5527441dd9f74068.webp) 

[![Seguidores de GitHub](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Bifurcaciones de GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Estrellas de GitHub](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord de Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord de Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Traducciones automatizadas (Siempre actualizado)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengalí](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Chino (Simplificado)](../zh-CN/README.md) | [Chino (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chino (Tradicional, Macao)](../zh-MO/README.md) | [Chino (Tradicional, Taiwán)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Danés](../da/README.md) | [Neerlandés](../nl/README.md) | [Estonio](../et/README.md) | [Finés](../fi/README.md) | [Francés](../fr/README.md) | [Alemán](../de/README.md) | [Griego](../el/README.md) | [Hebreo](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonesio](../id/README.md) | [Italiano](../it/README.md) | [Japonés](../ja/README.md) | [Canarés](../kn/README.md) | [Jemer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malayo](../ms/README.md) | [Malayalam](../ml/README.md) | [Maratí](../mr/README.md) | [Nepalí](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Noruego](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Portugués (Brasil)](../pt-BR/README.md) | [Portugués (Portugal)](../pt-PT/README.md) | [Punyabí (Gurmují)](../pa/README.md) | [Rumano](../ro/README.md) | [Ruso](../ru/README.md) | [Serbio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Español](./README.md) | [Suajili](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandés](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Preferir la clonación local?**
>
> Este repositorio incluye traducciones a más de 50 idiomas, lo que aumenta considerablemente el tamaño de la descarga. Para clonar sin las traducciones, usa la extracción dispersa:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Así tendrás todo lo necesario para completar el curso con una descarga mucho más rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Novedades de azd hoy

> **Línea base de validación de ejemplos (2026-12-10):** La versión estable más reciente del núcleo es
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Esta versión cambia la sustitución de variables de entorno para preservar las comillas, las barras invertidas,
> y los saltos de línea en los parámetros de Bicep/y Terraform. Los pipelines existentes deberían volver a ejecutarse
> `azd pipeline config` y revisar los cambios generados. La nueva compatibilidad con
> `azd infra generate` proveedores de extensiones sigue en **versión preliminar**.
> Consulta el [registro de validación de ejemplos](examples/VALIDATION.md) para saber qué se ha
> comprobado realmente; una revisión de versión no demuestra que se haya realizado correctamente una implementación en la nube.

### Qué significan para tu aprendizaje las comprobaciones de los ejemplos de diciembre

Empieza por los [cuatro ejemplos de aplicaciones locales](examples/README.md), que cuentan con
pruebas de verificación respaldadas por Azure y fechadas. También superaron las pruebas el inventario minorista y las llamadas de incrustación,
pero la implementación minorista completa en varias regiones sigue bloqueada;
sus contenedores son marcadores de posición, no una aplicación multiagente funcional.

La imagen completa de Bookworm para [contenedores de desarrollo](docs/chapter-01-foundation/dev-containers.md)
se compila. La ejecución predeterminada posterior a la creación encontró errores TLS de PyPI público en la red de validación;
un espejo explícito con certificados verificados completó la configuración. En diez
repositorios externos fijados, se completaron 11 de las 20 comprobaciones de pruebas de compilación de componentes/y nueve
siguen bloqueadas. Estos resultados no certifican implementaciones externas de Azure.
Usa la [guía de estudio](resources/study-guide.md) para seguir una ruta de práctica y el
[registro de validación](examples/VALIDATION.md) para consultar las pruebas y limitaciones exactas.

> 📌 **Actualización de disponibilidad general de Foundry (2026-11-09):** El **`microsoft.foundry` paquete 1.0 ya está disponible con carácter general**, según el anuncio del [5 de noviembre de 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Usa **`azd >= 1.37.0`** e instálalo con `azd ext install microsoft.foundry`. Sigue la [guía paso a paso del agente hospedado](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) para la configuración, las pruebas locales y la implementación. Esta actualización se basa en directrices publicadas, no en una implementación activa de Azure; la disponibilidad general del paquete no implica que todas las características opcionales, extensiones o SDK estén disponibles con carácter general.

Azure Developer CLI admite muchos tipos de aplicaciones, incluidas aplicaciones web, API y agentes de IA, mediante hosts, plantillas y extensiones compatibles.

Esto es lo que significa para ti:

- **Un paquete de disponibilidad general para el desarrollo con Foundry.** `microsoft.foundry` instala siete extensiones básicas, incluidas las de agentes, proyectos y Agent Inspector. El código del agente y la configuración de implementación permanecen juntos en `azure.yaml`.
- **Prueba localmente y luego implementa tu código.** Usa `azd ai agent init --deploy-mode code`, `azd provision`, y `azd ai agent run` para inspeccionar las solicitudes y respuestas locales. Después usa `azd deploy` para compilar de forma remota en Foundry, sin compilar contenedores localmente.
- **Evalúa la calidad por separado.** Instala **`azure.ai.evaluations`** para `azd ai eval generate`, `init`, y `run start`; no está incluido en el paquete. Mantén los conjuntos de datos revisados y las rúbricas junto con tu código. Para los proyectos antiguos, sigue la [guía de migración de evaluación y optimización](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Reutiliza la configuración en CI/y CD.** Tras una ejecución correcta de `azd up`, configura un pipeline con `azd pipeline config`. Instala el paquete en el ejecutor y conserva la configuración de autenticación y del entorno generada.
- **Tareas cotidianas más sencillas.** Las versiones recientes hicieron que `azd init` fuera idempotente (y seguro de volver a ejecutar), permitieron que `azd auth login` borrara automáticamente los tokens obsoletos y añadieron un mensaje de configuración inicial `azd tool` más claro.
- **El flujo de trabajo básico no ha cambiado.** Tanto si implementas una aplicación de tareas, un microservicio o una solución de IA multiagente, los comandos son los mismos.

> **Nota para usuarios de Aspire:** Microsoft ahora se refiere al producto simplemente como **Aspire** (antes «.NET Aspire»). La compatibilidad de azd con Aspire no ha cambiado; solo se actualizó el nombre.

Si ya has usado azd, la compatibilidad con IA es una extensión natural, no una herramienta aparte ni un itinerario avanzado. Si empiezas desde cero, aprenderás un flujo de trabajo que sirve para todo.

---

## 🚀 ¿Qué es Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** es una herramienta de línea de comandos fácil de usar para desarrolladores que simplifica la implementación de aplicaciones en Azure. En lugar de crear y conectar manualmente decenas de recursos de Azure, puedes implementar aplicaciones completas con un solo comando.

### La magia de `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

La plantilla proporciona la aplicación y la configuración de la infraestructura. Para que la implementación se realice correctamente, siguen siendo necesarios servicios compatibles,/modelos, cuota y permisos suficientes, entradas correctas y la verificación de la aplicación implementada. `azd up` no hace que una plantilla sea segura, cumpla la normativa ni esté lista para producción de forma automática.

---

## ❓ Azure Developer CLI frente a Azure CLI: ¿cuál es la diferencia?

Esta es la pregunta más habitual entre quienes empiezan. Aquí tienes la respuesta sencilla:

| Característica | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Propósito** | Administrar recursos individuales de Azure | Implementar aplicaciones completas |
| **Enfoque** | Centrado en la infraestructura | Centrado en las aplicaciones |
| **Ejemplo** | `az webapp create --name myapp...` | `azd up` |
| **Curva de aprendizaje** | Hay que conocer los servicios de Azure | Solo hay que conocer tu aplicación |
| **Ideal para** | DevOps e infraestructura | Desarrolladores y creación de prototipos |

### Una analogía sencilla

- **Azure CLI** es como tener todas las herramientas para construir una casa: martillos, sierras y clavos. Puedes construir cualquier cosa, pero tienes que saber de construcción.
- **Azure Developer CLI** es como contratar a un profesional: le explicas lo que quieres y se encarga de construirlo.

### Cuándo usar cada uno

| Situación | Usa esto |
|----------|----------|
| «Quiero implementar rápidamente mi aplicación web» | `azd up` |
| «Solo necesito crear una cuenta de almacenamiento» | `az storage account create` |
| «Estoy creando una aplicación de IA completa» | `azd init --template azure-search-openai-demo` |
| «Necesito depurar un recurso específico de Azure» | `az resource show` |
| «Quiero implementar en mi entorno de producción configurado» | Revisa la configuración, el acceso, los costos y las condiciones operativas antes de `azd up --environment production` |

### Funcionan en conjunto!

AZD y Azure CLI tienen autenticación y configuración independientes. Usa `azd auth login` para AZD y `az login` cuando un hook o comando de diagnóstico necesite explícitamente Azure CLI. Puedes usar ambos:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Encuentra plantillas en Awesome AZD

No empieces desde cero! **Awesome AZD** es la colección comunitaria de plantillas listas para implementar:

| Recurso | Descripción |
|----------|-------------|
| 🔗 [**Galería de Awesome AZD**](https://azure.github.io/awesome-azd/) | Explora más de 200 plantillas e impleméntalas con un solo clic |
| 🔗 [**Envía una plantilla**](https://github.com/Azure/awesome-azd/issues) | Aporta tu propia plantilla a la comunidad |
| 🔗 [**Repositorio de GitHub**](https://github.com/Azure/awesome-azd) | Dale una estrella y explora el código fuente |

### Plantillas populares de IA de Awesome AZD

Elige una plantilla y colócala en un directorio vacío; los comandos siguientes son alternativas. El elemento `.` final inicializa ese directorio.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Primeros pasos en 3 etapas

Antes de empezar, asegúrate de que tu equipo esté listo para la plantilla que quieres implementar:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Si falla alguna comprobación necesaria, corrígelo primero y luego continúa con el inicio rápido.

### Paso 1: Instala AZD (2 minutos)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Paso 2: Autentícate para AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Si no tienes claro cuál necesitas, sigue el flujo completo de configuración en [Instalación y configuración](docs/chapter-01-foundation/installation.md#authentication-setup).

### Paso 3: Implementa tu primera aplicación

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Se espera: HTTP 200 con `"status": "healthy"`. Un mensaje de implementación completada
por sí solo no demuestra que la aplicación funcione. La plantilla anterior `todo-nodejs-mongo`
está archivada; para esta guía de inicio rápido, usa el ejemplo local mantenido.

### Limpiar recursos (No lo olvides!)

```bash
# Review the resources before confirming their removal
azd down
```

Ejecuta la limpieza desde el directorio del ejemplo seleccionado y revisa el entorno
y el grupo de recursos exactos antes de confirmar. Verifica la eliminación en Azure; enviar una solicitud de
eliminación no significa que se haya completado. Los recursos de Foundry reutilizados y las implementaciones ARM de Retail
requieren su propia [revisión de limpieza](examples/README.md#cleanup).
Mantén las credenciales, los identificadores privados de cuenta/de recursos y los volcados del entorno
fuera de las confirmaciones, los informes de problemas y las solicitudes de incorporación de cambios.

---

## 📚 Cómo usar este curso

Este curso está diseñado para el **aprendizaje progresivo** : empieza donde te sientas cómodo y avanza a tu ritmo:

| Tu experiencia | Empieza aquí |
|-----------------|------------|
| **Nuevo en Azure** | [Capítulo 1: Fundamentos](#-chapter-1-foundation--quick-start) |
| **Conoces Azure, pero eres nuevo en AZD** | [Capítulo 1: Fundamentos](#-chapter-1-foundation--quick-start) |
| **Quieres implementar aplicaciones de IA** | [Capítulo 2: Desarrollo centrado en IA](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Quieres practicar haciendo** | [🎓 Taller interactivo](workshop/README.md) : laboratorio guiado de 3 a 4 horas |
| **Necesitas patrones de producción** | [Capítulo 8: Producción y empresa](#-chapter-8-production--enterprise-patterns) |

### Configuración rápida

1. **Bifurca este repositorio**: [![Las bifurcaciones de GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Clónalo**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Obtén ayuda**: [Comunidad de Azure en Discord](https://discord.com/invite/ByRwuEEgH4)

> **¿Prefieres clonar localmente??**

> Este repositorio incluye más de 50 traducciones, lo que aumenta considerablemente el tamaño de la descarga. Para clonar sin las traducciones, usa la extracción dispersa:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Así tendrás todo lo necesario para completar el curso con una descarga mucho más rápida.


## Descripción general del curso

Domina Azure Developer CLI (azd) mediante capítulos estructurados para un aprendizaje progresivo. **Con especial atención a la implementación de aplicaciones de IA con integración de Microsoft Foundry.**

### Por qué este curso es esencial para los desarrolladores modernos

Los desarrolladores que implementan cargas de trabajo de IA suelen necesitar orientación sobre:
- Arquitecturas complejas de IA con múltiples servicios
- Prácticas recomendadas para implementar IA en producción  
- Integración y configuración de servicios de Azure AI
- Optimización de costos para cargas de trabajo de IA
- Solución de problemas específicos de implementaciones de IA

### Objetivos de aprendizaje

Al completar este curso estructurado, podrás:
- **Dominar los fundamentos de AZD**: Conceptos básicos, instalación y configuración
- **Implementar aplicaciones de IA**: Usar AZD con los servicios de Microsoft Foundry
- **Implementar infraestructura como código**: Administrar recursos de Azure con plantillas de Bicep
- **Solucionar problemas de implementaciones**: Resolver problemas comunes y depurar errores
- **Optimizar para producción**: Seguridad, escalabilidad, supervisión y administración de costos
- **Crear soluciones multiagente**: Implementar arquitecturas complejas de IA

## Antes de empezar: cuentas, acceso y requisitos previos

Antes de comenzar el capítulo 1, asegúrate de tener lo siguiente. Los pasos de instalación que aparecen más adelante en esta guía presuponen que ya has preparado estos aspectos básicos.

- **Una suscripción de Azure**: Puedes usar una suscripción existente del trabajo o de tu cuenta personal, o crear una [prueba gratuita](https://aka.ms/azurefreetrial) para empezar.
- **Permiso para crear recursos de Azure**: Para la mayoría de los ejercicios, debes tener al menos acceso de **Colaborador** a la suscripción o al grupo de recursos de destino. En algunos capítulos también se presupone que puedes crear grupos de recursos, identidades administradas y asignaciones de RBAC.
- [**Una cuenta de GitHub**](https://github.com): resulta útil para bifurcar el repositorio, hacer un seguimiento de tus propios cambios y usar GitHub Codespaces en el taller.
- **Requisitos previos del entorno de ejecución de las plantillas**: Algunas plantillas necesitan herramientas locales como Node.js, Python, Java o Docker. Ejecuta el validador de configuración antes de empezar para detectar a tiempo las herramientas que falten.
- **Conocimientos básicos de terminal**: No necesitas ser un experto, pero debes sentirte cómodo ejecutando comandos como `git clone`, `azd auth login`, y `azd up`.

> **Trabajo con una suscripción empresarial?**
> Si un administrador administra tu entorno de Azure, confirma con antelación que puedes implementar recursos en la suscripción o el grupo de recursos que tienes previsto usar. Si no es así, solicita una suscripción aislada o acceso de Colaborador antes de empezar.

> **¿Nuevo en Azure??**
> Empieza con tu propia prueba de Azure o una suscripción de pago por uso en https://aka.ms/azurefreetrial para completar los ejercicios de principio a fin sin esperar aprobaciones a nivel de inquilino.

## 🗺️ Mapa del curso: navegación rápida por capítulo

Cada capítulo tiene un README dedicado con objetivos de aprendizaje, guías de inicio rápido y ejercicios:

| Capítulo | Tema | Lecciones | Duración | Complejidad |
|---------|-------|---------|----------|------------|
| **[Cap. 1: Fundamentos](docs/chapter-01-foundation/README.md)** | Introducción | [Conceptos básicos de AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Instalación](docs/chapter-01-foundation/installation.md) &#124; [Primer proyecto](docs/chapter-01-foundation/first-project.md) | 30-45 min | ⭐ |
| **[Cap. 2: Desarrollo de IA](docs/chapter-02-ai-development/README.md)** | Aplicaciones centradas en IA | [Integración con Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agentes de IA](docs/chapter-02-ai-development/agents.md) &#124; [Implementación de modelos](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Taller](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 h | ⭐⭐ |
| **[Cap. 3: Configuración](docs/chapter-03-configuration/README.md)** | Autenticación y seguridad | [Configuración](docs/chapter-03-configuration/configuration.md) &#124; [Autenticación y seguridad](docs/chapter-03-configuration/authsecurity.md) | 45-60 min | ⭐⭐ |
| **[Cap. 4: Infraestructura](docs/chapter-04-infrastructure/README.md)** | IaC e implementación | [Guía de implementación](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Aprovisionamiento](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 h | ⭐⭐⭐ |
| **[Cap. 5: Multiagente](docs/chapter-05-multi-agent/README.md)** | Soluciones con agentes de IA | [Escenario de Retail](examples/retail-scenario.md) &#124; [Patrones de coordinación](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 h | ⭐⭐⭐⭐ |
| **[Cap. 6: Antes de la implementación](docs/chapter-06-pre-deployment/README.md)** | Planificación y validación | [Comprobaciones previas](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Planificación de capacidad](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Selección de SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 h | ⭐⭐ |
| **[Cap. 7: Solución de problemas](docs/chapter-07-troubleshooting/README.md)** | Depuración y corrección | [Problemas comunes](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Depuración](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problemas de IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 h | ⭐⭐ |
| **[Cap. 8: Producción](docs/chapter-08-production/README.md)** | Patrones empresariales | [Prácticas de producción](docs/chapter-08-production/production-ai-practices.md) | 2-3 h | ⭐⭐⭐⭐ |
| **[🎓 Taller](workshop/README.md)** | Laboratorio práctico | [Introducción](workshop/docs/instructions/0-Introduction.md) &#124; [Selección](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Validación](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Descomposición](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Configuración](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Personalización](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Desmantelamiento](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Conclusiones](workshop/docs/instructions/7-Wrap-up.md) | 3-4 h | ⭐⭐ |

**Duración total del curso:** ~10-14 horas | **Progresión de habilidades:** Principiante → listo para producción

---

## 📚 Capítulos de aprendizaje

*Elige tu ruta de aprendizaje según tu nivel de experiencia y tus objetivos*

### 🚀 Capítulo 1: Fundamentos e inicio rápido
**Requisitos previos**: Suscripción de Azure y conocimientos básicos de línea de comandos  
**Duración**: 30-45 minutos  
**Complejidad**: ⭐

#### Lo que aprenderás
- Comprender los fundamentos de Azure Developer CLI
- Instalar AZD en tu plataforma
- Completar tu primera implementación

#### Recursos de aprendizaje
- **🎯 Empieza aquí**: [¿Qué es Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teoría**: [Conceptos básicos de AZD](docs/chapter-01-foundation/azd-basics.md) : conceptos y terminología esenciales
- **⚙️ Configuración**: [Instalación y configuración](docs/chapter-01-foundation/installation.md) : guías específicas para cada plataforma
- **🛠️ Práctica**: [Tu primer proyecto](docs/chapter-01-foundation/first-project.md) : tutorial paso a paso
- **📋 Referencia rápida**: [Guía rápida de comandos](resources/cheat-sheet.md)

#### Ejercicios prácticos
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Resultado del capítulo**: Implementar correctamente una aplicación web sencilla en Azure usando AZD

**✅ Validación del éxito:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Tiempo requerido:** 30-45 minutos  
**📈 Nivel de habilidad al finalizar:** Puede implementar aplicaciones básicas de forma independiente

---

### 🤖 Capítulo 2: Desarrollo centrado en IA (Recomendado para desarrolladores de IA)
**Requisitos previos**: Haber completado el capítulo 1  
**Duración**: 1-2 horas  
**Complejidad**: ⭐⭐

#### Lo que aprenderás
- Integración de Microsoft Foundry con AZD
- Implementación de aplicaciones basadas en IA
- Comprensión de las configuraciones de servicios de IA

#### Recursos de aprendizaje
- **🎯 Empieza aquí**: [Integración de Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agentes de IA**: [Guía de agentes de IA](docs/chapter-02-ai-development/agents.md) : implementar agentes inteligentes con AZD
- **📖 Patrones**: [Implementación de modelos de IA](docs/chapter-02-ai-development/ai-model-deployment.md) : implementar y administrar modelos de IA
- **🛠️ Taller**: [Laboratorio del taller de IA](docs/chapter-02-ai-development/ai-workshop-lab.md) : prepara tus soluciones de IA para AZD
- **🎥 Guía interactiva**: [Materiales del taller](workshop/README.md) : aprendizaje en el navegador con MkDocs * Entorno de DevContainer
- **📋 Plantillas**: [Plantillas de Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Ejemplos**: [Ejemplos de implementación con AZD](examples/README.md)

#### Ejercicios prácticos
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Resultado del capítulo**: Implementar y configurar una aplicación de chat basada en IA con capacidades de RAG

**✅ Validación del éxito:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Tiempo requerido:** 1-2 horas  
**📈 Nivel de habilidad al finalizar:** Puede implementar aplicaciones de IA para aprendizaje e identificar requisitos adicionales para prepararlas para producción
**💰 Conciencia de los costos:** Comprender los costos de desarrollo por $80-150/mes, y los costos de producción por $300-3500/mes

#### 💰 Consideraciones de costos para implementaciones de IA

**Entorno de desarrollo (Estimado por $80-150/mes):**
- Modelos de Microsoft Foundry (Pago por uso): $0-50/mes (según el uso de tokens)
- AI Search (Nivel Básico): $75/mes
- Container Apps (Consumo): $0-20/mes
- Almacenamiento (Estándar): $1-5/mes

**Entorno de producción (Estimado por $300-3,500+/mes):**
- Modelos de Microsoft Foundry (PTU para un rendimiento constante): $3,000+/mes O pago por uso con un volumen elevado
- AI Search (Nivel Estándar): $250/mes
- Container Apps (Dedicado): $50-100/mes
- Application Insights: $5-50/mes
- Almacenamiento (Premium): $10-50/mes

**💡 Consejos para optimizar los costos:**
- Consulta los precios de inferencia de modelos y los créditos específicos de tu cuenta; Azure OpenAI no incluye una asignación mensual universal gratuita de 50 000 tokens
- Ejecuta `azd down` para eliminar los recursos cuando ya no los necesites, después de revisar el entorno seleccionado
- Empieza con la facturación basada en el consumo y actualiza a PTU solo para producción
- Usa `azd provision --preview` para inspeccionar la infraestructura prevista y, a continuación, calcula el precio de los recursos resultantes con la Calculadora de precios de Azure
- Habilita el escalado automático: paga solo por el uso real

**Supervisión de costos:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Capítulo 3: Configuración y autenticación
**Requisitos previos**: Haber completado el capítulo 1  
**Duración**: 45-60 minutos  
**Complejidad**: ⭐⭐

#### Lo que aprenderás
- Configuración y administración del entorno
- Prácticas recomendadas de autenticación y seguridad
- Nomenclatura y organización de recursos

#### Recursos de aprendizaje
- **📖 Configuración**: [Guía de configuración](docs/chapter-03-configuration/configuration.md) - Configuración del entorno
- **🔐 Seguridad**: [Patrones de autenticación e identidad administrada](docs/chapter-03-configuration/authsecurity.md) - Patrones de autenticación
- **📝 Ejemplos**: [Ejemplo de aplicación de base de datos](examples/database-app/README.md) - Ejemplos de bases de datos de AZD

#### Ejercicios prácticos
- Configura varios entornos (desarrollo, pruebas y producción)
- Configura la autenticación con identidad administrada
- Implementa configuraciones específicas para cada entorno

**💡 Resultado del capítulo**: Administra varios entornos con una autenticación y seguridad adecuadas

---

### 🏗️ Capítulo 4: Infraestructura como código e implementación
**Requisitos previos**: Capítulos 1-3 completados  
**Duración**: 1-1,5 horas  
**Complejidad**: ⭐⭐⭐

#### Lo que aprenderás
- Patrones avanzados de implementación
- Infraestructura como código con Bicep
- Estrategias de aprovisionamiento de recursos

#### Recursos de aprendizaje
- **📖 Implementación**: [Guía de implementación](docs/chapter-04-infrastructure/deployment-guide.md) - Flujos de trabajo completos
- **🏗️ Aprovisionamiento**: [Aprovisionamiento de recursos](docs/chapter-04-infrastructure/provisioning.md) - Administración de recursos de Azure
- **📝 Ejemplos**: [Ejemplo de Container App](../../examples/container-app) - Implementaciones en contenedores

#### Ejercicios prácticos
- Crea plantillas de Bicep personalizadas
- Implementa aplicaciones con varios servicios
- Implementa estrategias de implementación blue-green

**💡 Resultado del capítulo**: Implementa aplicaciones complejas con varios servicios mediante plantillas de infraestructura personalizadas

---

### 🎯 Capítulo 5: Soluciones de IA multiagente (Avanzado)
**Requisitos previos**: Capítulos 1-2 completados  
**Duración**: 2-3 horas  
**Complejidad**: ⭐⭐⭐⭐

#### Lo que aprenderás
- Patrones de arquitectura multiagente
- Orquestación y coordinación de agentes
- Implementaciones de IA listas para producción

#### Recursos de aprendizaje
- **🤖 Diseño destacado**: [Solución multiagente para el sector minorista](examples/retail-scenario.md) - Plano de arquitectura, no una aplicación completa
- **🛠️ Plantillas de ARM**: [Paquete de plantillas de ARM](../../examples/retail-multiagent-arm-template) - Esqueleto de infraestructura; revisa los requisitos previos y los componentes de aplicación que faltan
- **📖 Arquitectura**: [Patrones de coordinación multiagente](docs/chapter-06-pre-deployment/coordination-patterns.md) - Patrones

#### Ejercicios prácticos
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Resultado del capítulo**: Comprende el diseño multiagente e identifica el trabajo de implementación, validación y operaciones necesario más allá de un esqueleto de infraestructura

---

### 🔍 Capítulo 6: Validación y planificación previas a la implementación
**Requisitos previos**: Capítulo 4 completado  
**Duración**: 1 hora  
**Complejidad**: ⭐⭐

#### Lo que aprenderás
- Planificación de capacidad y validación de recursos
- Estrategias de selección de SKU
- Comprobaciones previas y automatización

#### Recursos de aprendizaje
- **📊 Planificación**: [Planificación de capacidad](docs/chapter-06-pre-deployment/capacity-planning.md) - Validación de recursos
- **💰 Selección**: [Selección de SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Opciones rentables
- **✅ Validación**: [Comprobaciones previas](docs/chapter-06-pre-deployment/preflight-checks.md) - Scripts automatizados

#### Ejercicios prácticos
- Ejecuta scripts de validación de capacidad
- Optimiza la selección de SKU para reducir costos
- Implementa comprobaciones automatizadas previas a la implementación

**💡 Resultado del capítulo**: Valida y optimiza las implementaciones antes de ejecutarlas

---

### 🚨 Capítulo 7: Solución de problemas y depuración
**Requisitos previos**: Cualquier capítulo de implementación completado  
**Duración**: 1-1,5 horas  
**Complejidad**: ⭐⭐

#### Lo que aprenderás
- Enfoques sistemáticos de depuración
- Problemas comunes y soluciones
- Solución de problemas específicos de IA

#### Recursos de aprendizaje
- **🔧 Problemas comunes**: [Problemas comunes](docs/chapter-07-troubleshooting/common-issues.md) - Preguntas frecuentes y soluciones
- **🕵️ Depuración**: [Guía de depuración](docs/chapter-07-troubleshooting/debugging.md) - Estrategias paso a paso
- **🤖 Problemas de IA**: [Solución de problemas específicos de IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemas con los servicios de IA

#### Ejercicios prácticos
- Diagnostica fallos de implementación
- Resuelve problemas de autenticación
- Depura la conectividad de los servicios de IA

**💡 Resultado del capítulo**: Diagnostica y resuelve de forma independiente problemas comunes de implementación

---

### 🏢 Capítulo 8: Patrones de producción y empresariales
**Requisitos previos**: Capítulos 1-4 completados  
**Duración**: 2-3 horas  
**Complejidad**: ⭐⭐⭐⭐

#### Lo que aprenderás
- Estrategias de implementación en producción
- Patrones de seguridad empresarial
- Supervisión y optimización de costos

#### Recursos de aprendizaje
- **🏭 Producción**: [Prácticas recomendadas de IA en producción](docs/chapter-08-production/production-ai-practices.md) - Patrones empresariales
- **📝 Ejemplos**: [Ejemplo de microservicios](../../examples/microservices) - Arquitecturas complejas
- **📊 Supervisión**: [Integración de Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Supervisión

#### Ejercicios prácticos
- Implementa patrones de seguridad empresarial
- Configura una supervisión integral
- Implementa en producción con una gobernanza adecuada

**💡 Resultado del capítulo**: Implementa aplicaciones listas para la empresa con todas las capacidades de producción

---

## 🎓 Descripción general del taller: experiencia de aprendizaje práctica

> **⚠️ ESTADO DEL TALLER: en desarrollo activo**  
> Los materiales del taller se están desarrollando y perfeccionando actualmente. Los módulos principales funcionan, pero algunas secciones avanzadas están incompletas. Estamos trabajando activamente para completar todo el contenido. [Consulta el progreso →](workshop/README.md)

### Materiales interactivos del taller
**Aprendizaje práctico integral con herramientas en el navegador y ejercicios guiados**

Los materiales del taller ofrecen una experiencia de aprendizaje estructurada e interactiva que complementa el plan de estudios por capítulos anterior. El taller está diseñado tanto para el aprendizaje a ritmo propio como para sesiones dirigidas por un instructor.

#### 🛠️ Características del taller
- **Interfaz basada en el navegador**: Taller completo con tecnología MkDocs, búsqueda, funciones de copia y temas
- **Integración con GitHub Codespaces**: Configuración del entorno de desarrollo con un solo clic
- **Ruta de aprendizaje estructurada**: Ejercicios guiados en 8 módulos (3-4 horas en total)
- **Metodología progresiva**: Introducción → Selección → Validación → Deconstrucción → Configuración → Personalización → Desmantelamiento → Resumen
- **Entorno interactivo de DevContainer**: Herramientas y dependencias preconfiguradas

#### 📚 Estructura de los módulos del taller
El taller sigue una **metodología progresiva de 8 módulos** que te lleva desde la exploración hasta el dominio de las implementaciones:

| Módulo | Tema | Lo que harás | Duración |
|--------|-------|----------------|----------|
| **0. Introducción** | Descripción general del taller | Comprende los objetivos de aprendizaje, los requisitos previos y la estructura del taller | 15 min |
| **1. Selección** | Descubrimiento de plantillas | Explora las plantillas de AZD y selecciona la plantilla de IA adecuada para tu escenario | 20 min |
| **2. Validación** | Implementación y verificación | Implementa la plantilla con `azd up` y valida que la infraestructura funcione | 30 min |
| **3. Deconstrucción** | Comprensión de la estructura | Usa GitHub Copilot para explorar la arquitectura de la plantilla, los archivos de Bicep y la organización del código | 30 min |
| **4. Configuración** | Análisis detallado de azure.yaml | Domina la `azure.yaml` configuración, los enlaces del ciclo de vida y las variables de entorno | 30 min |
| **5. Personalización** | Hazlo tuyo | Habilita AI Search, el seguimiento y la evaluación, y personaliza la solución para tu escenario | 45 min |
| **6. Desmantelamiento** | Limpieza | Desaprovisiona recursos de forma segura con `azd down --purge` | 15 min |
| **7. Resumen** | Próximos pasos | Repasa los logros y conceptos clave, y continúa tu recorrido de aprendizaje | 15 min |

**Flujo del taller:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Cómo empezar con el taller
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Resultados de aprendizaje del taller
Al completar el taller, los participantes podrán:
- **Implementar aplicaciones de IA en producción**: Usar AZD con los servicios de Microsoft Foundry
- **Dominar las arquitecturas multiagente**: Implementar soluciones coordinadas con agentes de IA
- **Implementar prácticas recomendadas de seguridad**: Configurar la autenticación y el control de acceso
- **Optimizar para la escala**: Diseñar implementaciones rentables y de alto rendimiento
- **Solucionar problemas de implementaciones**: Resolver problemas comunes de forma independiente

#### 📖 Recursos del taller
- **🎥 Guía interactiva**: [Materiales del taller](workshop/README.md) - Entorno de aprendizaje basado en el navegador
- **📋 Instrucciones módulo por módulo**:
  - [0. Introducción](workshop/docs/instructions/0-Introduction.md) - Descripción general y objetivos del taller
  - [1. Selección](workshop/docs/instructions/1-Select-AI-Template.md) - Buscar y seleccionar plantillas de IA
  - [2. Validación](workshop/docs/instructions/2-Validate-AI-Template.md) - Implementar y verificar plantillas
  - [3. Deconstrucción](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Explorar la arquitectura de las plantillas
  - [4. Configuración](workshop/docs/instructions/4-Configure-AI-Template.md) - Dominar azure.yaml
  - [5. Personalización](workshop/docs/instructions/5-Customize-AI-Template.md) - Personalizar para tu escenario
  - [6. Desmantelamiento](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Limpiar los recursos
  - [7. Resumen](workshop/docs/instructions/7-Wrap-up.md) - Repaso y próximos pasos
- **🛠️ Laboratorio del taller de IA**: [Laboratorio del taller de IA](docs/chapter-02-ai-development/ai-workshop-lab.md) - Ejercicios centrados en IA
- **💡 Inicio rápido**: [Guía de configuración del taller](workshop/README.md#browser-based-guide) - Configuración del entorno

**Ideal para**: Capacitación corporativa, cursos universitarios, aprendizaje a ritmo propio y programas intensivos para desarrolladores.

---

## 📖 Análisis detallado: capacidades de AZD

Además de lo básico, AZD ofrece potentes funciones para implementaciones en producción:

- **Implementaciones basadas en plantillas** - Usa plantillas prediseñadas para patrones de aplicación comunes
- **Infraestructura como código** - Administra recursos de Azure con Bicep o Terraform  
- **Flujos de trabajo integrados** - Aprovisiona, implementa y supervisa aplicaciones sin interrupciones
- **Fácil de usar para desarrolladores** - Optimizado para la productividad y la experiencia de los desarrolladores

### **AZD + Microsoft Foundry: ideal para implementaciones de IA**

**Por qué usar AZD para soluciones de IA?** AZD aborda los principales desafíos a los que se enfrentan los desarrolladores de IA:

- **Plantillas listas para IA** - Plantillas preconfiguradas para Microsoft Foundry Models, Azure AI Services y cargas de trabajo de ML
- **Implementaciones de IA seguras** - Patrones de seguridad integrados para servicios de IA, claves de API y puntos de conexión de modelos  
- **Patrones de IA para producción** - Prácticas recomendadas para implementaciones de aplicaciones de IA escalables y rentables
- **Flujos de trabajo de IA de extremo a extremo** - Desde el desarrollo de modelos hasta la implementación en producción con una supervisión adecuada
- **Optimización de costos** - Asignación inteligente de recursos y estrategias de escalado para cargas de trabajo de IA
- **Integración con Microsoft Foundry** - Conexión sencilla al catálogo de modelos y los puntos de conexión de Microsoft Foundry

---

## 🎯 Biblioteca de plantillas y ejemplos

### Destacado: plantillas de Microsoft Foundry
**Empieza aquí si vas a implementar aplicaciones de IA!**

> **Nota:** Estas plantillas muestran diversos patrones de IA. Algunas son ejemplos externos de Azure Samples y otras son implementaciones locales.

| Plantilla | Capítulo | Complejidad | Servicios | Tipo |
|----------|---------|------------|----------|------|
| [**Empezar a usar el chat con IA**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Capítulo 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Externa |
| [**Empezar a usar agentes de IA**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capítulo 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Externa |
| [**Demostración de Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capítulo 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (predeterminado) + Storage | Externa |
| [**Inicio rápido de la aplicación de chat de OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capítulo 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Externa |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capítulo 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Externa |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Capítulo 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Externa |
| [**Solución multiagente para el sector minorista**](examples/retail-scenario.md) | Capítulo 5 | ⭐⭐⭐⭐ | Arquitectura propuesta y esqueleto de infraestructura; se requiere implementar la aplicación | **Plano local** |

### Destacado: escenarios de aprendizaje completos
**Plantillas de aprendizaje asociadas a capítulos; verifica el estado de cada proyecto de origen**

Los `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, y `contoso-chat` repositorios fueron **archivados**
cuando se verificaron el 10 de diciembre de 2026. Los enlaces que aparecen a continuación son referencias históricas,
no recomendaciones de implementación con mantenimiento activo. Usa las
[aplicaciones locales](examples/README.md) o una plantilla activa cuyos requisitos previos
hayas revisado. Aquí no se certifica ninguna plantilla externa como lista para producción.

| Plantilla | Capítulo de aprendizaje | Complejidad | Aprendizaje clave |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Capítulo 2 | ⭐ | Patrones básicos de implementación de IA |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Capítulo 2 | ⭐⭐ | Implementación de RAG con Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Capítulo 2 | ⭐⭐ | Chat con agentes y pruebas de evaluación específicas del ejemplo |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Capítulo 5 | ⭐⭐⭐ | Marco de agentes y llamadas a funciones |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Capítulo 8 | ⭐⭐⭐ | Orquestación de IA empresarial |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Capítulo 5 | ⭐⭐⭐⭐ | Arquitectura multiagente con agentes de clientes e inventario |

### Tipo de aprendizaje mediante ejemplos

> **📌 Ejemplos locales y externos:**  
> **Ejemplos locales** (en este repositorio) = Consulta el README del ejemplo para conocer el estado de implementación y los requisitos previos
> **Ejemplos externos** (Azure Samples) = Clona desde los repositorios vinculados

#### Ejemplos locales (Listo para usar)
- [**Solución multiagente para el comercio minorista**](examples/retail-scenario.md) - Plano de arquitectura con estructura de infraestructura ARM
  - Funciones propuestas para los agentes de clientes e inventario
  - El código de supervisión, evaluación y aplicación debe implementarse y verificarse
  - Aprovisionar recursos por sí solo no crea una aplicación minorista funcional

#### Ejemplos locales: aplicaciones de contenedor (Capítulos 2-5)
**Ejemplos completos de implementación de contenedores en este repositorio:**
- [**Ejemplos de Container Apps**](examples/container-app/README.md) - Guía completa de implementaciones en contenedores
  - [API Flask sencilla](../../examples/container-app/simple-flask-api) - API REST básica con escalado a cero
  - [Arquitectura de microservicios](../../examples/container-app/microservices) - Ejemplo de aprendizaje con dos servicios; el refuerzo para producción requiere trabajo adicional
  - Patrones de implementación de inicio rápido, producción y avanzados
  - Guía de supervisión, seguridad y optimización de costos

#### Ejemplos externos: aplicaciones sencillas (Capítulos 1-2)
**Referencias históricas y un ejemplo activo de contenedor (comprueba el estado antes de usarlo):**
- [Aplicación web sencilla: Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Patrones básicos de implementación
- [Sitio web estático: React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Implementación de contenido estático
- [Container App: Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Implementación de API REST

#### Ejemplos externos: integración con bases de datos (Capítulos 3-4)  
- [Aplicación de base de datos: C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Patrones de conectividad con bases de datos
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Flujo de trabajo de datos sin servidor

#### Ejemplos externos: patrones avanzados (Capítulos 4-8)
- [Microservicios de Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Arquitecturas multiservicio
- [Trabajos de Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Procesamiento en segundo plano  
- [Canalización de ML empresarial](https://github.com/Azure/mlops-v2) - Patrones de referencia de MLOps; no es una plantilla AZD lista para usar

### Colecciones de plantillas externas
- [**Galería oficial de plantillas de AZD**](https://azure.github.io/awesome-azd/) - Colección seleccionada de plantillas oficiales y de la comunidad
- [**Plantillas de Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Documentación de plantillas de Microsoft Learn
- [**Directorio de ejemplos**](examples/README.md) - Ejemplos de aprendizaje locales con explicaciones detalladas

---

## 📚 Recursos de aprendizaje y referencias

### Referencias rápidas
- [**Hoja de referencia de comandos**](resources/cheat-sheet.md) - Comandos esenciales de azd organizados por capítulo
- [**Glosario**](resources/glossary.md) - Terminología de Azure y azd  
- [**Preguntas frecuentes**](resources/faq.md) - Preguntas frecuentes organizadas por capítulo de aprendizaje
- [**Guía de estudio**](resources/study-guide.md) - Ejercicios de práctica completos

### Talleres prácticos
- [**Laboratorio del taller de IA**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Haz que tus soluciones de IA se puedan implementar con AZD (2-3 horas)
- [**Taller interactivo**](workshop/README.md) - Ejercicios guiados de 8 módulos con MkDocs y GitHub Codespaces
  - Sigue: Introducción → Selección → Validación → Análisis → Configuración → Personalización → Desmontaje → Conclusión

### Recursos de aprendizaje externos
- [Documentación de Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centro de arquitectura de Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Calculadora de precios de Azure](https://azure.microsoft.com/pricing/calculator/)
- [Estado de Azure](https://status.azure.com/)

### Habilidades de agente de IA para tu editor
- [**Habilidades de Microsoft Azure en skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 habilidades de agente abiertas para Azure AI, Foundry, implementación, diagnóstico, optimización de costos y más. Instálalas en GitHub Copilot, Cursor, Claude Code o cualquier agente compatible:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Guía rápida de solución de problemas

**Problemas comunes que encuentran los principiantes y soluciones inmediatas:**

<details>
<summary><strong>❌ «azd: command not found»</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ «No subscription found» o «Subscription not set»</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ «InsufficientQuota» o «Quota exceeded»</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ «azd up» falla a mitad del proceso</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ «Authentication failed» o «Token expired»</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ «Resource already exists» o conflictos de nombres</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ La implementación de la plantilla tarda demasiado</strong></summary>

**Tiempos de espera normales:**
- Aplicación web sencilla: 5-10 minutos
- Aplicación con base de datos: 10-15 minutos
- Aplicaciones de IA: 15-25 minutos (El aprovisionamiento de OpenAI es lento)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ «Permission denied» o «Forbidden»</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ No encuentro la URL de la aplicación implementada</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Recursos completos para solucionar problemas

- **Guía de problemas comunes:** [Soluciones detalladas](docs/chapter-07-troubleshooting/common-issues.md)
- **Problemas específicos de IA:** [Solución de problemas de IA](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Guía de depuración:** [Depuración paso a paso](docs/chapter-07-troubleshooting/debugging.md)
- **Obtener ayuda:** [Discord de Azure](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Finalización del curso y certificación

### Seguimiento del progreso
Haz un seguimiento de tu progreso de aprendizaje en cada capítulo:

- [ ] **Capítulo 1**: Fundamentos e inicio rápido ✅
- [ ] **Capítulo 2**: Desarrollo centrado en la IA ✅  
- [ ] **Capítulo 3**: Configuración y autenticación ✅
- [ ] **Capítulo 4**: Infraestructura como código e implementación ✅
- [ ] **Capítulo 5**: Soluciones de IA multiagente ✅
- [ ] **Capítulo 6**: Validación y planificación previas a la implementación ✅
- [ ] **Capítulo 7**: Solución de problemas y depuración ✅
- [ ] **Capítulo 8**: Patrones de producción y empresariales ✅

### Verificación del aprendizaje
Al terminar cada capítulo, verifica tus conocimientos:
1. **Ejercicio práctico**: Completa la implementación práctica del capítulo
2. **Comprobación de conocimientos**: Repasa la sección de preguntas frecuentes de tu capítulo
3. **Debate comunitario**: Comparte tu experiencia en Azure Discord
4. **Capítulo siguiente**: Pasa al siguiente nivel de complejidad

### Beneficios de completar el curso
Al completar todos los capítulos, habrás adquirido:
- **Experiencia en producción**: Implementado aplicaciones reales de IA en Azure
- **Habilidades profesionales**: Capacidad para realizar implementaciones preparadas para empresas  
- **Reconocimiento de la comunidad**: Miembro activo de la comunidad de desarrolladores de Azure
- **Progreso profesional**: Conocimientos muy demandados sobre AZD e implementación de IA

---

## 🤝 Comunidad y soporte

### Obtener ayuda y soporte
- **Problemas técnicos**: [Informar de errores y solicitar funciones](https://github.com/microsoft/azd-for-beginners/issues)
- **Preguntas sobre el aprendizaje**: [Comunidad de Microsoft Azure en Discord](https://discord.gg/microsoft-azure) y [![Discord de Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Ayuda específica sobre IA**: Únete al [![Discord de Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Documentación**: [Documentación oficial de Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Perspectivas de la comunidad de Microsoft Foundry Discord

**Temas debatidos por la comunidad:**
- Implementaciones multiservicio, administración de credenciales y preparación para producción
- Plantillas específicas de IA, guías de solución de problemas y prácticas recomendadas

**Únete a nuestra comunidad para:**
- Compartir tus experiencias con AZD + IA y recibir ayuda
- Acceder a vistas previas anticipadas de nuevas plantillas de IA
- Contribuir a las prácticas recomendadas para la implementación de IA
- Influir en el desarrollo de futuras funciones de IA + AZD

### Contribuir al curso
Agradecemos tus contribuciones! Lee nuestra [Guía para contribuir](CONTRIBUTING.md) para obtener más información sobre:
- **Mejoras de contenido**: Mejorar los capítulos y ejemplos existentes
- **Nuevos ejemplos**: Añadir escenarios y plantillas del mundo real  
- **Traducción**: Ayudar a mantener la compatibilidad con varios idiomas
- **Informes de errores**: Mejorar la precisión y la claridad
- **Normas de la comunidad**: Seguir nuestras pautas para una comunidad inclusiva

---

## 📄 Información del curso

### Licencia
Este proyecto está sujeto a la licencia MIT. Consulta el archivo [LICENSE](../../LICENSE) para obtener más información.

### Recursos de aprendizaje relacionados de Microsoft

Nuestro equipo crea otros cursos de aprendizaje completos:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para principiantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para principiantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para principiantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentes
[![AZD para principiantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA perimetral para principiantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para principiantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para principiantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie de IA generativa
[![IA generativa para principiantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizaje básico
[![Aprendizaje automático para principiantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciencia de datos para principiantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para principiantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciberseguridad para principiantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desarrollo web para principiantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para principiantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desarrollo de XR para principiantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie de Copilot
[![Programación en pareja con IA y Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura de Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Navegación del curso

**🚀 ¿Listo para empezar a aprender?**

**Principiantes**: Empieza con [Capítulo 1: Fundamentos e inicio rápido](#-chapter-1-foundation--quick-start)  
**Desarrolladores de IA**: Ve a [Capítulo 2: Desarrollo con IA como prioridad](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Desarrolladores con experiencia**: Empieza con [Capítulo 3: Configuración y autenticación](#️-chapter-3-configuration--authentication)

**Próximos pasos**: [Comenzar el capítulo 1: Conceptos básicos de AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->