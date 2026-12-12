# Tu primer proyecto: tutorial práctico

**Navegación del capítulo:**
- **📚 Inicio del curso**: [AZD para principiantes](../../README.md)
- **📖 Capítulo actual**: Capítulo 1: Fundamentos e inicio rápido
- **⬅️ Anterior**: [Instalación y configuración](installation.md)
- **➡️ Siguiente**: [Usa tu propia aplicación](bring-your-own-app.md)
- **🚀 Capítulo siguiente**: [Capítulo 2: Desarrollo con IA como prioridad](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Introducción

Te damos la bienvenida a tu primer proyecto de Azure Developer CLI! Implementarás una aplicación de tareas con un frontend de React, una API de Node.js y Azure Cosmos DB. La plantilla conserva el nombre histórico `todo-nodejs-mongo`; su infraestructura actual usa Cosmos DB for NoSQL, así que revisa el README descargado y `infra/` en lugar de deducir la API de base de datos a partir del nombre.

> Revisado con `azd 1.37.2` y la plantilla pública en noviembre de 2026. Los ejemplos siguientes usan Bash; la extracción de JSON también requiere `jq`. Las implementaciones en Azure generan cargos y no se ejecutaron durante esta revisión.

> **Aviso sobre la plantilla archivada (2026-12-10):** Los repositorios externos `todo-*` ahora están archivados. La compatibilidad de sus dependencias
> y entornos de ejecución/no está verificada por las pruebas de ejemplo actuales de este curso. Para una
> primera implementación con mantenimiento activo, sigue el
> tutorial de la API local de Flask
> [No consideres los comandos de la plantilla anterior que aparecen abajo como la ruta recomendada actualmente.](../../examples/container-app/simple-flask-api/README.md).
> Objetivos de aprendizaje

## Al completar este tutorial, podrás:

Dominar el flujo de inicialización de proyectos de azd mediante plantillas
- Comprender la estructura de los proyectos de Azure Developer CLI y sus archivos de configuración
- Implementar aplicaciones completas en Azure, incluido el aprovisionamiento de infraestructura
- Aplicar estrategias de actualización y nueva implementación de aplicaciones
- Administrar varios entornos de desarrollo y pruebas
- Aplicar prácticas de limpieza de recursos y administración de costos
- Resultados de aprendizaje

## Al finalizar, podrás:

Inicializar y configurar proyectos de azd a partir de plantillas de forma independiente
- Explorar y modificar eficazmente las estructuras de proyectos de azd
- Implementar aplicaciones de pila completa en Azure mediante comandos únicos
- Solucionar problemas comunes de implementación y autenticación
- Administrar varios entornos de Azure para distintas etapas de implementación
- Implementar flujos de trabajo de implementación continua para actualizar aplicaciones
- Primeros pasos

## Lista de requisitos previos

### ✅ Azure Developer CLI instalado
- Guía de instalación ([✅ Autenticación de AZD completada con](installation.md))
- ✅ Git instalado en el sistema `azd auth login`
- ✅ Node.js 22 LTS
- o una versión compatible requerida por la plantilla descargada (✅ Visual Studio Code)
- recomendado (Antes de continuar, ejecuta el validador de configuración desde la raíz del repositorio:)

Windows

**macOS:** `./validate-setup.ps1`

**Linux / Verifica tu configuración:** `bash ./validate-setup.sh`

### Verifica la autenticación opcional de Azure CLI
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Comprueba la versión de Node.js

```bash
az account show
```

### Paso 1: Elige e inicializa una plantilla
```bash
node --version
```

## Empecemos con una popular plantilla de aplicación de tareas que incluye un frontend de React y un backend de API de Node.js.

¿Qué acaba de ocurrir?

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Se descargó el código de la plantilla en el directorio local
- Se creó un archivo
- con las definiciones de los servicios `azure.yaml` Se configuró el código de infraestructura en el directorio
- Se creó una configuración del entorno `infra/` Paso 2: Explora la estructura del proyecto
- Examinemos lo que azd creó:

## Deberías ver:

Archivos clave que debes conocer

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

azure.yaml
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### : el corazón de tu proyecto de azd:

**infra** main.bicep
```bash
# View the project configuration
cat azure.yaml
```

**: definición de la infraestructura:/Paso 3: Personaliza tu proyecto** Opcional
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Antes de implementar, puedes personalizar la aplicación: (Modifica el frontend)

Haz un cambio sencillo:

### Configura las variables de entorno
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Estos dos valores personalizados solo demuestran el almacenamiento local. La plantilla estándar no los utiliza
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### ni
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

, por lo que no modifican la aplicación. La edición explícita del código anterior cambia el título que se muestra. `WEBSITE_TITLE` Paso 4: Implementa en Azure `API_VERSION`Ahora viene la parte emocionante: implementar todo en Azure

## ¿Qué ocurre durante la implementación?

El flujo de trabajo aprovisiona la infraestructura y empaqueta!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### e implementa el código. El orden exacto se puede personalizar mediante

en/; esta plantilla especifica primero el aprovisionamiento y luego la implementación. No des por sentado que todas las plantillas siguen un orden universal de fases. `workflows.up` Resultado esperado `azure.yaml`Paso 5: Prueba tu aplicación

### Accede a tu aplicación
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Haz clic en la URL proporcionada en el resultado de la implementación o consúltala cuando quieras:

### Prueba la aplicación de tareas
Añade un elemento de tarea
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### : haz clic en «Add Todo» e introduce una tarea
1. **Márcalo como completado** : marca las tareas completadas
2. **Elimina elementos** : elimina las tareas que ya no necesites
3. **Supervisa tu aplicación** ✅ Verifica tu implementación

### Antes de continuar, sigue esta breve lista de comprobación para confirmar que todo funciona realmente; no des por sentado que «la implementación se completó correctamente» significa que «la aplicación funciona»:
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### La implementación se considera verificada cuando

muestra una URL de punto de conexión accesible

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**✅ La URL se abre en el navegador sin errores:**
- ✅ `azd show` ✅ Las funciones principales funcionan
- añadir
- completar (eliminar una tarea/muestra que llegan solicitudes sin errores inesperados/Si alguna comprobación falla, ve a)
- ✅ `azd monitor --logs` Capítulo 7: Solución de problemas

Paso 6: Haz cambios y vuelve a implementar [Hagamos un cambio y veamos lo fácil que es actualizar la aplicación:](../chapter-07-troubleshooting/README.md).

## Modifica la API

Añade un encabezado de respuesta personalizado:

### Implementa solo los cambios de código
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Paso 7: Administra varios entornos
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Crea un entorno de pruebas para probar los cambios antes de producción:
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Comparación de entornos

Paso 8: Limpia los recursos

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Cuando termines de experimentar, limpia los recursos para evitar cargos continuos:
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Aplicación clásica y aplicación con IA: el mismo flujo de trabajo

Acabas de implementar una aplicación web tradicional. Pero ¿y si quisieras implementar una aplicación con IA, por ejemplo, una aplicación de chat respaldada por Microsoft Foundry Models?

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## La buena noticia:

el flujo de trabajo es idéntico

Paso **Aplicación clásica de tareas.**

| Aplicación de chat con IA | Inicializar | directorio vacío |
|------|-----------------|-------------|
| Autenticar (Implementar) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Supervisar | `azd auth login` | `azd auth login` |
| Limpiar | `azd up` | `azd up` |
| Los comandos del ciclo de vida son los mismos, pero los requisitos previos varían. Una plantilla de IA puede requerir acceso a modelos, cuota regional, ingesta de datos y configuración adicional. Lee su README antes de implementar; | `azd monitor` | `azd monitor` |
| no puede proporcionar los permisos ni la cuota que falten. | `azd down --force --purge` | `azd down --force --purge` |

Este es el principio fundamental de azd: `azd up` un flujo de trabajo para cualquier carga de trabajo

Las habilidades que practicaste en este tutorial —inicializar, implementar, supervisar, volver a implementar y limpiar— se aplican por igual a las aplicaciones y los agentes de IA. **Lo que has aprendido.** ¡Felicidades

---

## Has logrado:

✅ Inicializar un proyecto de azd a partir de una plantilla! ✅ Explorar la estructura del proyecto y los archivos clave
- ✅ Implementar una aplicación de pila completa en Azure
- ✅ Hacer cambios en el código y volver a implementarlo
- ✅ Administrar varios entornos
- ✅ Limpiar los recursos
- 🎯 Ejercicios de validación de habilidades
- Ejercicio 1: Implementa otra plantilla

## 15 minutos

### Objetivo (Demostrar dominio de azd init y del flujo de trabajo de implementación)
**Criterios de éxito**: La aplicación se implementa sin errores

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Se puede acceder a la URL de la aplicación desde el navegador:**
- [ ] La aplicación funciona correctamente
- [ ] añadir
- [ ] eliminar tareas (Se limpiaron correctamente todos los recursos/Ejercicio 2: Personaliza la configuración)
- [ ] 20 minutos

### Objetivo (Practicar el almacenamiento local de valores de entorno sin confundirlo con la configuración en tiempo de ejecución)
**Criterios de éxito**: El entorno personalizado se creó correctamente

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Las variables de entorno se establecieron y se pueden recuperar:**
- [ ] muestra
- [ ] Puedes explicar por qué estos valores no cambian la aplicación estándar, a menos que el código
- [ ] `azd env get-value APP_TITLE` o la infraestructura los utilicen `My Custom Todo App`
- [ ] Ejercicio 3: Flujo de trabajo con varios entornos/25 minutos

### Objetivo (Dominar la administración de entornos y las estrategias de implementación)
**Criterios de éxito**: Se crearon dos entornos con configuraciones distintas

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Ambos entornos se implementaron correctamente:**
- [ ] Puedes cambiar de entorno mediante
- [ ] Las variables de entorno difieren entre los entornos
- [ ] Se limpiaron correctamente ambos entornos `azd env select`
- [ ] 📊 Tu progreso
- [ ] Tiempo invertido

## 60-90 minutos

**Habilidades adquiridas**: ~✅ Inicialización de proyectos basada en plantillas  
**✅ Aprovisionamiento de recursos de Azure**:
- ✅ Flujos de trabajo de implementación de aplicaciones
- ✅ Administración de entornos
- ✅ Administración de la configuración
- ✅ Limpieza de recursos y administración de costos
- Siguiente nivel
- Ya estás preparado para consultar

**Guía de configuración**: y aprender patrones de configuración avanzados [Solución de problemas comunes](../chapter-03-configuration/configuration.md) Errores de autenticación!

## Errores de implementación

### Conflictos de nombres de recursos
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Puerto
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Problemas de red
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Pasos siguientes/Ahora que completaste tu primer proyecto, explora estos temas avanzados:
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## 1. Personaliza la infraestructura

Infraestructura como código

### Añade infraestructura de base de datos
- [2. Configura CI](../chapter-04-infrastructure/provisioning.md)
- [CD](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### Guía de implementación/: flujos de trabajo completos de CI
- [CD](../chapter-04-infrastructure/deployment-guide.md) Documentación de Azure Developer CLI/: configuración de canalizaciones
- [3. Prácticas recomendadas para producción](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) Guía de implementación

### : seguridad, rendimiento y supervisión
- [4. Explora más plantillas](../chapter-04-infrastructure/deployment-guide.md) Recursos adicionales

### Materiales de aprendizaje
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Documentación de Azure Developer CLI

### Centro de arquitectura de Azure
- [Marco de buena arquitectura de Azure](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Comunidad y soporte](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Developer CLI en GitHub](https://learn.microsoft.com/en-us/azure/well-architected/)

### Comunidad de desarrolladores de Azure
- [Stack Overflow: azure-developer-cli](https://github.com/Azure/azure-dev)
- [Plantillas y ejemplos](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Galería oficial de plantillas](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Contribuciones de plantillas de la comunidad
- [Código fuente de la plantilla de tareas](https://azure.github.io/awesome-azd/)
- [¡Felicidades por completar tu primer proyecto de azd](https://github.com/Azure/awesome-azd)
- [Ahora estás listo para crear e implementar aplicaciones increíbles en Azure con confianza.](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Navegación del capítulo!** Inicio del curso

---

**AZD para principiantes:**
- **📚 Capítulo actual**: [Capítulo 1: Fundamentos e inicio rápido](../../README.md)
- **📖 ️ Anterior**: Instalación y configuración
- **⬅️ Siguiente**: [Usa tu propia aplicación](installation.md)
- **➡Capítulo siguiente**: [Capítulo 2: Desarrollo con IA como prioridad](bring-your-own-app.md)
- **🚀 Siguiente capítulo**: [Capítulo 2: Desarrollo con IA como prioridad](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->