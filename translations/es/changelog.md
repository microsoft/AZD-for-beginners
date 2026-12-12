# Registro de cambios - AZD para principiantes

## Introducción

Este registro de cambios documenta todos los cambios, actualizaciones y mejoras importantes del repositorio AZD para principiantes. Seguimos los principios del control de versiones semántico y mantenemos este registro para ayudar a los usuarios a entender qué ha cambiado entre versiones.

## Objetivos de aprendizaje

Al revisar este registro de cambios, podrás:
- Mantenerte al día de las nuevas funciones y el contenido añadido
- Entender las mejoras realizadas en la documentación existente
- Seguir las correcciones de errores para garantizar la precisión
- Seguir la evolución de los materiales de aprendizaje a lo largo del tiempo

## Resultados de aprendizaje

Después de revisar las entradas del registro de cambios, podrás:
- Identificar el nuevo contenido y los recursos disponibles para aprender
- Entender qué secciones se han actualizado o mejorado
- Planificar tu ruta de aprendizaje con los materiales más actuales
- Aportar comentarios y sugerencias para futuras mejoras

## Historial de versiones

### [Unreleased] - 2026-12-10

#### Modernización y verificación de muestras
- Se registró azd **1.40.2**, las dependencias actuales de las aplicaciones locales y la diferencia entre la versión principal actual y la versión mínima del paquete de Foundry.
- Se modernizaron las cuatro aplicaciones locales y se verificó su comportamiento documentado con Azure: CRUD de Flask, gateway/solicitudes de productos y telemetría correlacionada, persistencia en SQL con la identidad administrada correcta y chat sin contraseña con historial de conversaciones.
- Se corrigió el modelo de venta minorista/versión/valores predeterminados de SKU y se añadió un verificador sintético de inferencia basado en Entra, con protecciones para respuestas completas, respuestas exactas, forma de embeddings, redireccionamientos y errores privados. Once regresiones de venta minorista se ejecutan sin credenciales de Azure en CI de la documentación.
- Se compiló la imagen completa de funciones del contenedor de desarrollo Bookworm y se corrigieron problemas con las funciones de Docker, la instalación opcional de paquetes de Node y el empaquetado de Azure CLI.
- Se fijaron diez repositorios externos y se documentaron los resultados de los 20 componentes: cuatro imágenes, dos compilaciones de C# compilaciones de API y cinco compilaciones de módulos Java/comprobaciones de pruebas completadas; nueve unidades siguen bloqueadas.

#### Documentación y ruta de aprendizaje
- Se enlazó el [registro de validación de muestras](examples/VALIDATION.md) desde los puntos de entrada del curso y los capítulos, manteniendo separadas las revisiones históricas de los capítulos de las comprobaciones recién ejecutadas de las muestras.
- Se actualizaron la [guía de estudio](resources/study-guide.md) y las guías de inicio rápido para principiantes, para que usen la muestra de Flask mantenida en lugar de las plantillas de tareas archivadas.
- Se distinguieron las aplicaciones locales ejecutables, los marcadores de posición de venta minorista, las compilaciones de código fuente externas, la inferencia de modelos y el trabajo de preparación para producción.
- Se documentaron cinco planes de implementación externos independientes, entradas exclusivamente sintéticas, autenticación sin contraseña y responsabilidades explícitas de limpieza.

#### Límites y privacidad
- El aprovisionamiento completo de venta minorista en varias regiones sigue bloqueado por la capacidad del servicio y una restricción de aprovisionamiento del lado del servicio. La inferencia de embeddings de inventario completada/no certifica la aplicación completa de venta minorista.
- La creación posterior predeterminada del contenedor de desarrollo encontró errores TLS de PyPI público; se completó la ruta explícita con un mirror cuyo certificado se verificó. No se probaron el entorno de ejecución privilegiado de Docker-in-Docker ni el inicio interactivo de Codespaces.
- Las comprobaciones de compilación externa usaron código fuente público limpio y etiquetaron explícitamente los transportes alternativos de paquetes públicos; no se usaron implementaciones externas en la nube, datos privados, claves de API almacenadas ni contraseñas.
- Los registros públicos omiten identificadores privados de cuentas y/recursos, valores de endpoints, volcados de entorno, tokens, resultados de modelos y vectores. Las referencias archivadas y las entradas antiguas del registro de cambios son históricas, no recomendaciones de implementación actuales.
- Se completó la limpieza de venta minorista aprobada por separado y se verificó explícitamente la ausencia del grupo de recursos. El grupo dedicado de Foundry para chat sigue presente y se conserva; los grupos temporales originales y el grupo alternativo sin usar ya no existen. No se volvió a enviar ninguna solicitud de eliminación ni se eliminó ningún recurso ajeno ni se purgó ningún elemento eliminado temporalmente.

### [v3.25.0] - 2026-11-09

#### La extensión de Microsoft Foundry 1.0 ya está disponible con carácter general

El `microsoft.foundry` paquete 1.0 está **en producción y disponible con carácter general**, según se anunció el [5 de noviembre de 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). El curso ahora enseña el flujo de trabajo de la versión GA publicada, no una versión futura. Empieza a usar AZD **1.37.0 o posterior** y `azd ext install microsoft.foundry`.

#### Disponible en esta actualización del curso
- La guía en inglés usa el paquete GA como ruta de instalación predeterminada y explica sus siete extensiones principales, cada una con control de versiones independiente.
- Un [recorrido guiado del agente hospedado](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) cubre la muestra de la API Responses de Python Agent Framework ascendente, la versión actual de uv, Python 3.13 o posterior, la selección de proyectos nuevos o existentes/la reutilización de modelos y la revisión de `azure.yaml`.
- El flujo de trabajo de local a la nube abarca las pruebas con Agent Inspector, los costos de llamadas a modelos respaldados por Azure, las compilaciones remotas de código, la invocación de implementaciones, el seguimiento en la nube, la vista previa de implementaciones, los registros y los diagnósticos.
- Una guía de evaluación aparte abarca la generación y revisión de conjuntos de datos/rúbricas, la configuración de una evaluación con nombre, el registro de recursos y la inspección de resultados. Las instrucciones antiguas sobre optimización de evaluaciones/siguen siendo un historial de migración, no la base de referencia de la versión actual.
- CI de Foundry/La guía de CD incluye la instalación de extensiones en el ejecutor, la implementación autenticada, el acceso a recursos de evaluación/y una puerta de calidad explícita.
- La guía de limpieza distingue entre los proyectos de Foundry recién creados y los reutilizados. El taller enlaza con el ejercicio GA independiente sin reemplazar las pruebas específicas de su muestra.
- La navegación del curso, los objetivos de aprendizaje, los requisitos previos de configuración, la hoja de referencia, las preguntas frecuentes y la guía de estudio reflejan el flujo de trabajo GA. Las traducciones generadas no se editan manualmente.

#### Alcance de la revisión
- Basado en el anuncio de GA, la guía vinculada de Microsoft Learn y la configuración de la muestra ascendente. No se realizó ningún aprovisionamiento, implementación, invocación de modelos ni evaluación en Azure activa.
- La disponibilidad general del paquete no implica que todas las características opcionales, extensiones independientes o SDK estén disponibles con carácter general, ni certifica que los ejemplos estén listos para producción.

### [v3.24.0]- 2026-11-04

#### Corregido
- Se repararon la navegación del curso en inglés, las rutas de páginas trasladadas, los anclajes faltantes y las referencias externas obsoletas, incluido el enlace del capítulo 2 a la guía de IA para producción.
- Se revisó la guía actual comparándola con AZD 1.37.2, agents 1.0.0-beta.23 y evaluations 1.0.0-beta.2 publicados. Se documentó la migración independiente de la configuración del `azd ai eval` flujo de trabajo y la optimización.
- Se corrigieron indicadores de CLI no admitidos, límites de autenticación, directrices sobre secretos en texto sin formato en el entorno/actualizaciones de infraestructura, configuración de modelos y ejemplos de recuperación destructiva.
- Se actualizó el taller según la muestra actual de AI Agents, incluidos los hooks reales, las entradas de configuración, las pruebas de evaluación, los puntos de entrada para pruebas de red team y la observabilidad.
- Se corrigieron las afirmaciones sobre la implementación de los ejemplos y los problemas relacionados de/infraestructura de la aplicación/configuración. El material sobre la arquitectura de venta minorista se distingue explícitamente de una aplicación completa y funcional.
- Se restauró la matriz de lenguajes de CodeQL, se seleccionó Node.js 24, compatible, para el contenedor de desarrollo y se hizo que los validadores de configuración informen de los comandos de versión fallidos.

#### Se añadió
- un comprobador de anclajes de enlaces sin conexión y solo en inglés/pruebas de regresión y un flujo de trabajo de documentación que también compila el taller en modo estricto. Se excluyen las traducciones generadas y las imágenes traducidas.

#### Alcance de la validación
- Las comprobaciones de código fuente, sintaxis, configuración, comportamiento local y enlaces de red no demuestran que se pueda implementar en Azure activo, ni confirman cuotas, RBAC, disponibilidad regional de modelos, facturación, cumplimiento de seguridad o preparación para producción.
- Las entradas anteriores son registros históricos, no instrucciones actuales sobre comandos o versiones.

### [v3.23.0] - 2026-07-13

#### Actualización de AZD 1.27.1: actualización de versiones
**Esta versión vuelve a validar el curso con respecto a `azd` `1.27.1` (la versión estable más reciente de julio de 2026) y la extensión de agente de IA en versión preliminar actual `azure.ai.agents` `1.0.0-beta.5`, actualizando todos los avisos de «validado con» después de las versiones 1.26.0, 1.27.0 y 1.27.1.**

#### Cambios
- **✅ Se actualizó la base de referencia de validación** de `azd 1.25.6` (junio de 2026) a `azd 1.27.1` (julio de 2026) en el README raíz, los README de todos los capítulos, la lección del contenedor de desarrollo del capítulo 1 (incluidos los ejemplos con versiones fijadas), la lección sobre plantillas personalizadas del capítulo 4, la lección sobre varios agentes del capítulo 5 y la documentación del taller
- **🤖 Se actualizó la base de referencia del capítulo 2** de `azd 1.23.12` (marzo de 2026) a `azd 1.27.1` en `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`y `microsoft-foundry-integration.md`; las fechas de las notas de validación se actualizaron a 2026-07-13
- **🧩 Se actualizó la extensión de agente de IA** de `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` a la versión actual `1.0.0-beta.5` en el README del capítulo 2 y la `agents.md`
- **🧪 muestra de validación del taller** (`azd version` salida) actualizada a `1.27.1`

#### Notas sobre versiones relevantes de azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Compatibilidad con Go para Azure Functions en Flex Consumption, filtros de suscripción por inquilino y paquetes de extensiones independientes `azd config sub-filter` ; (`azd x pack --bundle`)y `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modelar proyectos de Azure AI Foundry/y agentes directamente en `azure.yaml` (sin Bicep/comandos init sin Terraform), compatibilidad con la implementación de contenedores para App Service (`host: appservice` + `language: docker`), compatibilidad directa con `-s/--source` para `azd extension` comandos, y `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` indicador para `azd extension install`, modelos en desuso excluidos del catálogo/las indicaciones de cuota de forma predeterminada y varias correcciones de errores

#### Archivos actualizados
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Completar lagunas para principiantes #2: Creación de plantillas, contenedores de desarrollo, Pulumi, Azure DevOps, entidades de servicio y más
**Esta versión cubre las lagunas intermedias restantes detectadas por el análisis de cobertura de azd: cómo crear y publicar tu propia plantilla, entornos reproducibles de dev-container/y Codespaces, el proveedor de infraestructura Pulumi, un recorrido de CI/y CD de Azure DevOps, autenticación mediante entidad de servicio, orientación sobre la selección del host (AKS/y Spring Apps), `azd restore`/`azd package` explicaciones, manejo de errores de hooks y prácticas de entornos/compartidos por equipos.**

#### Añadido
- **🧱 Nueva lección del capítulo 4** `docs/chapter-04-infrastructure/custom-templates.md` — creación de tu propia plantilla azd: estructura necesaria (`azure.yaml`, `infra/`, `src/`), el `metadata.template` campo `uniqueString()` token de recurso y `azd-env-name` etiqueta, pruebas locales con `azd init --template <local-path>`, publicación en GitHub y envío a la galería Awesome AZD
- **📦 Nueva lección del capítulo 1** `docs/chapter-01-foundation/dev-containers.md` — entornos azd reproducibles con Dev Containers y GitHub Codespaces: un `.devcontainer/devcontainer.json` que usa la función oficial `ghcr.io/azure/azure-dev/azd` función, funciones específicas de lenguajes, `docker-in-docker` para hosts de contenedores y `azd auth login --use-device-code` para iniciar sesión de forma remota
- **🧩 Pulumi con azd** sección en `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, estructura de carpetas de Pulumi, pilas asignadas a entornos azd y salidas necesarias/etiquetado y el mismo flujo de trabajo `azd up` / `azd down` flujo de trabajo
- **🎯 Orientación para elegir el host** en `docs/chapter-04-infrastructure/provisioning.md` — una comparación sencilla para principiantes de `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`y `springapp`, con orientación sobre cuándo elegir AKS o Azure Spring Apps
- **🛠️ Recorrido de CI de Azure DevOps/y CD** en `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, conexión de servicio con federación de identidad de carga de trabajo (OIDC), el archivo `azure-dev.yml`generado y la configuración de grupos de variables
- **🔑 Entidades de servicio (Patrón 4)** añadido a `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, `azd auth login` con secreto de cliente frente a credenciales federadas/OIDC, cuándo usarlas y almacenamiento seguro de credenciales
- **🪝 Manejo de errores de hooks** subsección en `docs/chapter-04-infrastructure/deployment-guide.md` : códigos de salida y `set -e`, `continueOnError`, pruebas aisladas de hooks con `azd hooks run`, shells específicos del sistema operativo y `--debug`
- **👥 Equipo / entornos compartidos** sección en `docs/chapter-03-configuration/configuration.md` — qué se guarda en `.azure/`, qué incluir en gitignore, entornos por desarrollador, `azd env list`/`select`y cómo proporcionar valores de entorno en CI/y CD
- **🧰 `azd restore` y amplía `azd package`** explicaciones en `resources/cheat-sheet.md` — restaurando las dependencias y creando un artefacto listo para implementar, sin implementarlo

#### Cambios
- **🧭 tabla de lecciones del capítulo 4** actualizada para incluir la nueva lección «Crea tu propia plantilla» (Lección 3)
- **🧭 tabla de lecciones del capítulo 1** actualizada para incluir la nueva lección «Contenedores de desarrollo y Codespaces» (Lección 5); pies de navegación enlazados entre `bring-your-own-app.md` y `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Completar las lagunas para principiantes: lección práctica con varios agentes, «Trae tu propia aplicación», Terraform y CI/recorrido de CD
**Esta versión cierra las principales lagunas para ofrecer una guía completa para principiantes al añadir dos nuevas lecciones prácticas (un recorrido implementable con varios agentes y la incorporación de azd a una aplicación existente), una introducción a los hooks para principiantes, una sección sobre Terraform con azd, un recorrido paso a paso por una canalización de GitHub Actions, una explicación de las nuevas extensiones en vista previa y una lista de verificación explícita para verificar la implementación.**

#### Añadido
- **🤝 Nueva lección del capítulo 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — un recorrido totalmente práctico e implementable con dos agentes (orquestador + especialistas) con una plantilla real (`contoso-creative-writer`), que explica cuándo usar varios agentes, el `azd up` flujo de trabajo, cómo entender los recursos implementados, el rastreo entre agentes, la personalización y la limpieza
- **📦 Nueva lección del capítulo 1** `docs/chapter-01-foundation/bring-your-own-app.md` — cómo añadir azd a un proyecto existente usando `azd init` («usar el código del directorio actual»), cómo entender `azure.yaml` y `infra/`, `azd infra generate`, la detección del entorno de hospedaje y la implementación con `azd up`
- **🌐 Sección sobre Terraform con azd** añadida a `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` configuración, `.tf` estructura de carpetas, `AZURE_*` salidas requeridas y `azd-env-name` etiquetado, y el mismo `azd up` / `azd down` flujo de trabajo (cierra la brecha entre afirmar que se admite Terraform y mostrar solo Bicep)
- **⚙️ Recorrido paso a paso por GitHub Actions** en `docs/chapter-08-production/production-ai-practices.md` — del repositorio de GitHub a las implementaciones automatizadas: `azd pipeline config`, credenciales federadas de OIDC (sin secretos almacenados), el `azure-dev.yml`generado y orientación sobre secretos frente a variables
- **🪝 Introducción para principiantes «¿Nunca has usado hooks?»** en `docs/chapter-04-infrastructure/deployment-guide.md` — qué es un hook, una tabla de etapas de hooks, un primer hook mínimo y cómo ejecutar hooks manualmente con `azd hooks run`
- **✅ "Lista de verificación «Verifica tu implementación"** añadida al paso 5 de `docs/chapter-01-foundation/first-project.md` — prueba de humo, comprobación del endpoint de estado y criterios de éxito explícitos
- **🧩 Explicación de las nuevas extensiones en vista previa** `azure.ai.skills` y `azure.ai.connections` (qué son y cuándo conviene usarlas) en `docs/chapter-08-production/production-ai-practices.md`

#### Cambios
- **🧭 tabla de lecciones del capítulo 5** corregida: `multi-agent-basics.md` ahora es la lección 1 (la única lección totalmente práctica), con una indicación clara de que la lección 2 está en el capítulo 6 y de que el escenario Retail es un plano de arquitectura, no una plantilla de un solo comando
- **🧭 tabla de lecciones del capítulo 1** ahora incluye la nueva lección «Trae tu propia aplicación» (Lección 4)
- **🔗 Pies de navegación** actualizados: `first-project.md` ahora enlazan hacia adelante a `bring-your-own-app.md`

#### Corregido
- **🧱 Se cerró la brecha de Terraform, que se mencionaba pero no se mostraba** — el curso hacía referencia anteriormente a la compatibilidad con Terraform sin mostrarla
- **🔀 Se corrigieron los enlaces cruzados engañosos del capítulo 5** que daban a entender que existía una implementación completa con varios agentes, cuando solo había un plano de arquitectura

#### Archivos actualizados
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(nueva)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(nueva)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Actualización de AZD 1.25.6, comandos completos del ciclo de vida de agentes y cambio de nombre de Aspire
**Esta versión vuelve a validar el curso con `azd` `1.25.6` (junio de 2026) y la extensión `azure.ai.agents` `0.1.40-preview` ; amplía la orientación sobre IA de «crear la estructura básica de un agente» a todo el ciclo de vida del agente (probar → evaluar → optimizar → inspeccionar → eliminar), presenta las nuevas extensiones `azure.ai.skills` y `azure.ai.connections` en vista previa, y señala el cambio de nombre del producto de «.NET Aspire» a «Aspire».**

#### Añadido
- **🔁 Cobertura completa del ciclo de vida de los agentes** para principiantes e ingenieros de IA en toda la documentación:
  - `docs/chapter-01-foundation/azd-basics.md` — Tabla del ciclo de vida (crear la estructura básica → probar → medir → mejorar → inspeccionar → limpiar) añadida a la sección Extensiones y comandos de IA
  - `docs/chapter-08-production/production-ai-practices.md` — Nueva sección «Administrar el ciclo de vida del agente» que abarca `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`y `delete --force`
  - `resources/cheat-sheet.md` — Comandos de agentes de IA ampliados con `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`y `delete --force`
- **🧩 Nuevas extensiones en vista previa** documentadas: `azure.ai.skills` (habilidades reutilizables para agentes) y `azure.ai.connections` (conexiones de Foundry) añadidas a la tabla de extensiones y a la hoja de referencia rápida
- **⏱️ Orientación sobre tiempos de respuesta** — `azd ai agent invoke` los ejemplos ahora indican que se muestra la latencia total y el tiempo hasta el primer byte
- **📌 Aviso de versión** en el README raíz, que dirige a los estudiantes a `azd version` y `azd upgrade`

#### Cambios
- **✅ La base de validación se actualizó** de `azd 1.23.12` (marzo de 2026) a `azd 1.25.6` (junio de 2026) en todos los README de los capítulos y la documentación del taller
- **🤖 Nota sobre extensiones del capítulo 2** actualizada de `azure.ai.agents` `0.1.18-preview` a `0.1.40-preview`
- **🧪 Ejemplo de validación del taller** (`azd version` de salida) actualizado para `1.25.6`
- **🧭 README «Novedades de azd hoy"** actualizado para destacar el ciclo de vida integral de los agentes, las nuevas extensiones de IA y las recientes mejoras de calidad de vida (`azd init` idempotencia, `azd auth login` borrado de tokens obsoletos, `azd tool` mensaje durante la primera ejecución)
- **📖 agents.md del capítulo 2 (Opción 4)** ahora dirige a los estudiantes a los comandos del ciclo de vida posteriores a la implementación, en lugar de detenerse en `azd up`

#### Corregido
- **🏷️ Nombre del producto** — se añadió una nota sobre el cambio de nombre de Aspire («.NET Aspire» ahora es simplemente «Aspire»); la compatibilidad de azd con Aspire no ha cambiado
- **🔎 Validación de versiones publicadas** confirmada con la fuente de versiones de Azure Developer CLI: CLI estable `1.25.6` (2026-06-12) y `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Archivos actualizados
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Aclaraciones para la incorporación de principiantes, validación de la configuración y limpieza final de comandos de AZD
**Esta versión da seguimiento a la ronda de validación de AZD 1.23 con una revisión de la documentación centrada en principiantes: aclara la orientación para la autenticación priorizando AZD, añade scripts para validar la configuración local, verifica los comandos clave con la CLI de AZD en funcionamiento y elimina las últimas referencias obsoletas a comandos en inglés fuera del registro de cambios.**

#### Añadido
- **🧪 Scripts para validar la configuración inicial de principiantes** con `validate-setup.ps1` y `validate-setup.sh` para que los estudiantes puedan comprobar las herramientas necesarias antes de empezar el capítulo 1
- **✅ Pasos iniciales para validar la configuración** en el README raíz y el README del capítulo 1, para detectar los requisitos previos que falten antes de `azd up`

#### Cambios
- **🔐 Orientación para principiantes sobre la autenticación** ahora considera sistemáticamente que `azd auth login` es la opción principal para los flujos de trabajo de AZD, y señala que `az login` es opcional salvo que se usen directamente comandos de Azure CLI
- **📚 Flujo de incorporación del capítulo 1** ahora indica a los estudiantes que validen su configuración local antes de los pasos de instalación, autenticación y primera implementación
- **🛠️ Mensajes del validador** ahora distinguen claramente entre requisitos obligatorios y advertencias opcionales de Azure CLI para el flujo para principiantes que solo usa AZD
- **📖 Documentación de configuración, solución de problemas y ejemplos** ahora distingue entre la autenticación requerida de AZD y el inicio de sesión opcional de Azure CLI, que antes se presentaban sin contexto

#### Corregido
- **📋 Referencias restantes a comandos de la fuente en inglés** actualizadas a las formas actuales de AZD, incluido `azd config show` en la hoja de referencia rápida y `azd monitor --overview` cuando se pretendía ofrecer una descripción general de Azure Portal
- **🧭 Afirmaciones para principiantes en el capítulo 1** moderadas para evitar prometer en exceso que no habrá errores o que se podrá revertir la operación en todas las plantillas y recursos de Azure
- **🔎 Validación de la CLI en funcionamiento** confirmó la compatibilidad actual con `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`y `azd down --force --purge`

#### Archivos actualizados
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Validación de AZD 1.23.12, ampliación del entorno del taller y actualización de modelos de IA
**Esta versión realiza una ronda de validación de la documentación con `azd` `1.23.12`, actualiza ejemplos obsoletos de comandos de AZD, renueva las recomendaciones sobre modelos de IA para ajustarlas a los valores predeterminados actuales y amplía las instrucciones del taller para que, además de GitHub Codespaces, admitan contenedores de desarrollo y clones locales.**

#### Añadido
- **✅ Notas de validación en los capítulos principales y la documentación del taller** para que los estudiantes conozcan explícitamente la versión base de AZD probada al usar compilaciones de CLI más recientes o antiguas
- **⏱️ Orientación sobre tiempos de espera de implementación** para implementaciones prolongadas de aplicaciones de IA con `azd deploy --timeout 1800`
- **🔎 Pasos para inspeccionar extensiones** con `azd extension show azure.ai.agents` en la documentación de flujos de trabajo de IA
- **🌐 Orientación ampliada sobre los entornos del taller** que abarca GitHub Codespaces, contenedores de desarrollo y clones locales con MkDocs

#### Cambios
- **📚 Archivos README introductorios de los capítulos** ahora indican sistemáticamente que la validación se realizó con `azd 1.23.12` en las secciones de fundamentos, configuración, infraestructura, varios agentes, preimplementación, solución de problemas y producción
- **🛠️ Referencias a comandos de AZD** actualizadas a las formas actuales en toda la documentación:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` o `azd env get-value(s)` según el contexto
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` cuando se pretende ofrecer una descripción general de Application Insights
- **🧪 Ejemplos de aprovisionamiento de vistas previas** simplificados para reflejar el uso admitido actual, como `azd provision --preview` y `azd provision --preview -e production`
- **🧭 Flujo del taller** actualizado para que los estudiantes puedan completar los laboratorios en Codespaces, un contenedor de desarrollo o un clon local, en lugar de dar por sentado que solo se ejecutan en Codespaces
- **🔐 Orientación sobre autenticación** ahora prioriza `azd auth login` para los flujos de trabajo de AZD, y `az login` se presenta como opcional cuando se usan directamente comandos de Azure CLI

#### Corregido
- **🪟 Comandos de instalación para Windows** normalizados para usar las mayúsculas y minúsculas actuales del paquete `winget` en la guía de instalación
- **🐧 Instrucciones de instalación para Linux** corregidas para evitar instrucciones no admitidas de gestores de paquetes específicos de distribuciones y, en su lugar, remitir a los recursos de la versión cuando corresponda `azd` ∎
- **📦 Ejemplos de modelos de IA** actualizados desde valores predeterminados anteriores como `gpt-35-turbo` y `text-embedding-ada-002` a ejemplos actuales como `gpt-4.1-mini`, `gpt-4.1`, y `text-embedding-3-large`
- **📋 Fragmentos de implementación y diagnóstico** corregidos para usar comandos actuales de entorno y estado en registros, scripts y pasos de resolución de problemas
- **⚙️ Directrices de GitHub Actions** actualizadas de `Azure/setup-azd@v1.0.0` a `Azure/setup-azd@v2`
- **🤖 MCP/Directrices de consentimiento de Copilot** actualizadas de `azd mcp consent` a `azd copilot consent list`

#### Mejorado
- **🧠 Directrices del capítulo de IA** ahora explican mejor el comportamiento sensible a la vista previa `azd ai` el inicio de sesión específico del inquilino, el uso actual de extensiones y recomendaciones actualizadas para la implementación de modelos
- **🧪 Instrucciones del taller** ahora usan ejemplos de versiones más realistas y un lenguaje más claro para configurar el entorno de los laboratorios prácticos
- **📈 Documentación de producción y resolución de problemas** ahora se ajusta mejor a los ejemplos actuales de supervisión, modelos de reserva y niveles de costos

#### Archivos actualizados
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### Comandos de AZD AI CLI, validación de contenido y ampliación de plantillas
**Esta versión añade `azd ai`, `azd extension`, y `azd mcp` cobertura de comandos en todos los capítulos relacionados con la IA, corrige enlaces rotos y código obsoleto en agents.md, actualiza la hoja de referencia y renueva por completo la sección Example Templates con descripciones validadas y nuevas plantillas de Azure AI AZD.**

#### Añadido
- **🤖 Cobertura de AZD AI CLI** en 7 archivos (antes solo en el capítulo 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nueva sección «Extensiones y comandos de IA» que presenta `azd extension`, `azd ai agent init`, y `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Opción 4: `azd ai agent init` con tabla comparativa (enfoque de plantilla frente a manifiesto)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Subsecciones «Extensiones de AZD para Foundry» e «Implementación con prioridad en agentes»
  - `docs/chapter-05-multi-agent/README.md` — Quick Start ahora muestra las rutas de implementación con plantillas y con manifiestos
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — La sección Deploy ahora incluye la opción `azd ai agent init` de opción
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Subsección «Comandos de la extensión de AZD AI para diagnóstico»
  - `resources/cheat-sheet.md` — Nueva sección «Comandos de IA y extensiones» con `azd extension`, `azd ai agent init`, `azd mcp`, y `azd infra generate`
- **📦 Nuevas plantillas de ejemplo de AZD AI** en `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Chat RAG de .NET con Blazor WebAssembly, Semantic Kernel y compatibilidad con chat de voz
  - **azure-search-openai-demo-java** — Chat RAG de Java con Langchain4J y opciones de implementación de ACA/e implementación de AKS
  - **contoso-creative-writer** — Aplicación de escritura creativa multiagente con Azure AI Agent Service, Bing Grounding y Prompty
  - **serverless-chat-langchainjs** — RAG sin servidor con Azure Functions + LangChain.js + Cosmos DB y compatibilidad con desarrollo local mediante Ollama
  - **chat-with-your-data-solution-accelerator** — Acelerador de RAG empresarial con portal de administración, integración con Teams y opciones de PostgreSQL/y Cosmos DB
  - **azure-ai-travel-agents** — Aplicación de referencia de orquestación MCP multiagente con servidores en .NET, Python, Java y TypeScript
  - **azd-ai-starter** — Plantilla de inicio mínima de infraestructura de Azure AI con Bicep
  - **🔗 Enlace a Awesome AZD AI Gallery** — Referencia a la [galería awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (más de 80 plantillas)

#### Corregido
- **🔗 Navegación de agents.md**: Los enlaces Anterior/y Siguiente ahora coinciden con el orden de las lecciones del README del capítulo 2 (Integración con Microsoft Foundry → Agentes → Implementación de modelos de IA)
- **🔗 Enlaces rotos de agents.md**: `production-ai-practices.md` corregidos en `../chapter-08-production/production-ai-practices.md` (3 casos)
- **📦 Código obsoleto de agents.md**: Reemplazado `opencensus` por `azure-monitor-opentelemetry` + SDK de OpenTelemetry
- **🐛 API no válida de agents.md**: Movida `max_tokens` de `create_agent()` a `create_run()` como `max_completion_tokens`
- **🔢 Recuento de tokens de agents.md**: Reemplazada la estimación aproximada `len//4` por `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Servicios corregidos de «Cognitive Search + App Service» a «Azure AI Search + Azure Container Apps» (el host predeterminado cambió en octubre de 2024)
- **contoso-chat**: Descripción actualizada para mencionar Azure AI Foundry + Prompty, de acuerdo con el título real y la pila tecnológica del repositorio

#### Eliminado
- **ai-document-processing**: Referencia a una plantilla no funcional eliminada (el repositorio no está disponible públicamente como plantilla de AZD)

#### Mejorados
- **📝 Ejercicios de agents.md**: El ejercicio 1 ahora muestra el resultado esperado y el paso `azd monitor` ; el ejercicio 2 incluye el código completo de `FunctionTool` registro; el ejercicio 3 reemplaza las indicaciones vagas por comandos concretos de `prepdocs.py` comandos
- **📚 Recursos de agents.md**: Enlaces de documentación actualizados a la documentación actual de Azure AI Agent Service y a la guía de inicio rápido
- **📋 Tabla de pasos siguientes de agents.md**: Se añadió el enlace al laboratorio del taller de IA para completar la cobertura del capítulo

#### Archivos actualizados
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Mejora de la navegación del curso
**Esta versión mejora la navegación por capítulos de README.md con un formato de tabla mejorado.**

#### Modificado
- **Tabla de mapa del curso**: Mejorada con enlaces directos a las lecciones, estimaciones de duración y niveles de complejidad
- **Limpieza de carpetas**: Se eliminaron las carpetas antiguas redundantes (implementación/, primeros pasos/, preparación previa a la implementación/, resolución de problemas/)
- **Validación de enlaces**: Se verificaron más de 21 enlaces internos de la tabla del mapa del curso

### [v3.16.0] - 2026-02-05

#### Actualizaciones de nombres de productos
**Esta versión actualiza las referencias a productos para reflejar la marca actual de Microsoft.**

#### Modificado
- **Microsoft Foundry → Microsoft Foundry**: Se actualizaron todas las referencias en archivos que no son de traducción
- **Azure AI Agent Service → Foundry Agents**: Nombre del servicio actualizado para reflejar la marca actual

#### Archivos actualizados
- `README.md` - Página principal del curso
- `changelog.md` - Historial de versiones
- `course-outline.md` - Estructura del curso
- `docs/chapter-02-ai-development/agents.md` - Guía de agentes de IA
- `examples/README.md` - Documentación de ejemplos
- `workshop/README.md` - Página principal del taller
- `workshop/docs/index.md` - Índice del taller
- `workshop/docs/instructions/*.md` - Todos los archivos de instrucciones del taller

---

### [v3.15.0] - 2026-02-05

#### Reestructuración importante del repositorio: nombres de carpetas basados en capítulos
**Esta versión reorganiza la documentación en carpetas específicas para cada capítulo, lo que facilita la navegación.**

#### Cambios de nombre de carpetas
Las carpetas antiguas se reemplazaron por carpetas numeradas por capítulo:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Añadida nueva: `docs/chapter-05-multi-agent/`

#### Migraciones de archivos
| Archivo | Desde | Hasta |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Todos los archivos de preparación previa a la implementación | pre-deployment/ | chapter-06-pre-deployment/ |
| Todos los archivos de resolución de problemas | troubleshooting/ | chapter-07-troubleshooting/ |

#### Añadidos
- **📚 Archivos README de los capítulos**: Se creó un README.md en cada carpeta de capítulo con:
  - Objetivos de aprendizaje y duración
  - Tabla de lecciones con descripciones
  - Comandos de inicio rápido
  - Navegación a otros capítulos

#### Modificado
- **🔗 Se actualizaron todos los enlaces internos**: Más de 78 rutas actualizadas en todos los archivos de documentación
- **🗺️ README.md principal**: Mapa del curso actualizado con la nueva estructura de capítulos
- **📝 ejemplos/README.md**: Referencias cruzadas actualizadas a las carpetas de capítulos

#### Eliminada
- Estructura de carpetas antigua (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Reestructuración del repositorio: navegación por capítulos
**Esta versión añadió archivos README de navegación por capítulos (reemplazada por v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Nueva guía de agentes de IA
**Esta versión añade una guía completa para implementar agentes de IA con Azure Developer CLI.**

#### Añadido
- **🤖 docs/microsoft-foundry/agents.md**: Guía completa que abarca:
  - Qué son los agentes de IA y en qué se diferencian de los chatbots
  - Tres plantillas de agentes de inicio rápido (Foundry Agents, Prompty, RAG)
  - Patrones de arquitectura de agentes (agente único, RAG, multiagente)
  - Configuración y personalización de herramientas
  - Supervisión y seguimiento de métricas
  - Consideraciones de costos y optimización
  - Situaciones habituales de resolución de problemas
  - Tres ejercicios prácticos con criterios de éxito

#### Estructura del contenido
- **Introducción**: Conceptos de agentes para principiantes
- **Inicio rápido**: Implementación de agentes con `azd init --template get-started-with-ai-agents`
- **Patrones de arquitectura**: Diagramas visuales de patrones de agentes
- **Configuración**: Configuración de herramientas y variables de entorno
- **Supervisión**: Integración con Application Insights
- **Ejercicios**: Aprendizaje práctico progresivo (20-45 minutos cada uno)

---

### [v3.12.0] - 2026-02-05

#### Actualización del entorno de DevContainer
**Esta versión actualiza la configuración del contenedor de desarrollo con herramientas modernas y mejores valores predeterminados para la experiencia de aprendizaje de AZD.**

#### Modificado
- **🐳 Imagen base**: Actualizada de `python:3.12-bullseye` a `python:3.12-bookworm` (la versión estable más reciente de Debian)
- **📛 Nombre del contenedor**: Se cambió el nombre de «Python 3» a «AZD para principiantes» para mayor claridad

#### Añadidas
- **🔧 Nuevas características del contenedor de desarrollo**:
  - `azure-cli` con compatibilidad con Bicep habilitada
  - `node:20` (versión LTS para plantillas de AZD)
  - `github-cli` para administrar plantillas
  - `docker-in-docker` para implementar aplicaciones de contenedor

- **🔌 Reenvío de puertos**: Puertos preconfigurados para tareas de desarrollo habituales:
  - 8000 (Vista previa de MkDocs)
  - 3000 (Aplicaciones web)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 Nuevas extensiones de VS Code**:
  - `ms-python.vscode-pylance` - IntelliSense mejorado para Python
  - `ms-azuretools.vscode-azurefunctions` - Compatibilidad con Azure Functions
  - `ms-azuretools.vscode-docker` - Compatibilidad con Docker
  - `ms-azuretools.vscode-bicep` - Compatibilidad con el lenguaje Bicep
  - `ms-azure-devtools.azure-resource-groups` - Administración de recursos de Azure
  - `yzhang.markdown-all-in-one` - Edición de Markdown
  - `DavidAnson.vscode-markdownlint` - Análisis de Markdown
  - `bierner.markdown-mermaid` - Compatibilidad con diagramas Mermaid
  - `redhat.vscode-yaml` - Compatibilidad con YAML (para azure.yaml)
  - `eamodio.gitlens` - Visualización de Git
  - `mhutchie.git-graph` - Historial de Git

- **⚙Configuración de VS Code**: Se añadieron valores predeterminados para el intérprete de Python, el formato al guardar y la eliminación de espacios en blanco

- **📦 Se actualizó requirements-dev.txt**:
  - Se añadió el complemento de minificación de MkDocs
  - Se añadió pre-commit para la calidad del código
  - Se añadieron paquetes del SDK de Azure (azure-identity, azure-mgmt-resource)

#### Correcciones
- **Comando posterior a la creación**: Ahora verifica la instalación de AZD y Azure CLI al iniciar el contenedor

---

### [v3.11.0] - 2026-02-05

#### Revisión del README para facilitar el inicio a principiantes
**Esta versión mejora considerablemente README.md para que sea más accesible para principiantes y añade recursos esenciales para desarrolladores de IA.**

#### Añadido
- **🆚 Comparación entre Azure CLI y AZD**: Explicación clara de cuándo usar cada herramienta, con ejemplos prácticos
- **🌟 Enlaces destacados de AZD**: Enlaces directos a la galería de plantillas de la comunidad y a recursos para contribuir:
  - [Galería de Awesome AZD](https://azure.github.io/awesome-azd/) - Más de 200 plantillas listas para implementar
  - [Enviar una plantilla](https://github.com/Azure/awesome-azd/issues) - Contribuciones de la comunidad
- **🎯 Guía de inicio rápido**: Sección simplificada de 3 pasos para empezar (Instalar → Iniciar sesión → Implementar)
- **📊 Tabla de navegación según la experiencia**: Orientación clara sobre dónde empezar, según la experiencia del desarrollador

#### Modificado
- **Estructura del README**: Reorganizada para presentar la información progresivamente: primero la información clave
- **Sección de introducción**: Reescrita para explicar «La magia de `azd up`» a principiantes absolutos
- **Contenido duplicado eliminado**: Se eliminó la sección de solución de problemas duplicada
- **Comandos para solucionar problemas**: Se corrigió la `azd logs` referencia para usar un `azd monitor --logs`

#### Se corrigieron
- **🔐 Comandos de autenticación**: Se añadieron `azd auth login` y `azd auth logout` a cheat-sheet.md
- **Referencias a comandos no válidos**: Se eliminaron las referencias restantes a `azd logs` de la sección de solución de problemas del README

#### Notas
- **Alcance**: Cambios aplicados al README principal y a/cheat-sheet.md
- **Público objetivo**: Mejoras dirigidas específicamente a desarrolladores que recién empiezan a usar AZD

---

### [v3.10.0] - 2026-02-05

#### Actualización de la precisión de los comandos de Azure Developer CLI
**Esta versión corrige comandos de AZD inexistentes en toda la documentación y garantiza que todos los ejemplos de código usen una sintaxis válida de Azure Developer CLI.**

#### Corregido
- **🔧 Eliminación de comandos de AZD inexistentes**: Auditoría exhaustiva y corrección de comandos no válidos:
  - `azd logs` (no existe) → se sustituyó por `azd monitor --logs` o alternativas de Azure CLI
  - `azd service` subcomandos (no existen) → se sustituyeron por `azd show` y Azure CLI
  - `azd infra import/export/validate` (no existen) → se eliminaron o sustituyeron por alternativas válidas
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` indicadores (no existen) → se eliminaron
  - `azd provision --what-if/--rollback` indicadores (no existen) → se actualizaron para usar `--preview`
  - `azd config validate` (no existe) → se sustituyó por `azd config list`
  - `azd info`, `azd history`, `azd metrics` (no existen) → se eliminaron

- **📚 Archivos actualizados con correcciones de comandos**:
  - `resources/cheat-sheet.md`: revisión exhaustiva de la referencia de comandos
  - `docs/deployment/deployment-guide.md`: se corrigieron las estrategias de reversión e implementación
  - `docs/troubleshooting/debugging.md`: se corrigieron las secciones de análisis de registros
  - `docs/troubleshooting/common-issues.md`: se actualizaron los comandos para solucionar problemas
  - `docs/troubleshooting/ai-troubleshooting.md`: se corrigió la sección de depuración de AZD
  - `docs/getting-started/azd-basics.md`: se corrigieron los comandos de supervisión
  - `docs/getting-started/first-project.md`: se actualizaron los ejemplos de supervisión y depuración
  - `docs/getting-started/installation.md`: se corrigieron los ejemplos de ayuda y versión
  - `docs/pre-deployment/application-insights.md`: se corrigieron los comandos para ver registros
  - `docs/pre-deployment/coordination-patterns.md`: se corrigieron los comandos de depuración de agentes

- **📝 Actualización de la referencia de versión**: 
  - `docs/getting-started/installation.md`: se cambió la `1.5.0` versión codificada de forma fija por una genérica `1.x.x` con un enlace a las versiones

#### Modificado
- **Estrategias de reversión**: Se actualizó la documentación para usar la reversión basada en Git (AZD no tiene una función de reversión nativa)
- **Visualización de registros**: Se sustituyeron las referencias a `azd logs` por `azd monitor --logs`, `azd monitor --live`y comandos de Azure CLI
- **Sección de rendimiento**: Se eliminaron los indicadores inexistentes de implementación paralela/e incremental y se proporcionaron alternativas válidas

#### Detalles técnicos
- **Comandos válidos de AZD**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Indicadores válidos de azd monitor**: `--live`, `--logs`, `--overview`
- **Funciones eliminadas**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Notas
- **Verificación**: Comandos validados con Azure Developer CLI v1.23.x

---

### [v3.9.0] - 2026-02-05

#### Finalización del taller y actualización de la calidad de la documentación
**Esta versión completa los módulos interactivos del taller, corrige todos los enlaces rotos de la documentación y mejora la calidad general del contenido para desarrolladores de IA que usan Microsoft AZD.**

#### Añadido
- **📝 CONTRIBUTING.md**: Nuevo documento de pautas para contribuir que incluye:
  - Instrucciones claras para informar de problemas y proponer cambios
  - Estándares de documentación para contenido nuevo
  - Pautas para ejemplos de código y convenciones para mensajes de confirmación
  - Información sobre la participación en la comunidad

#### Completado
- **🎯 Módulo 7 del taller (Conclusión)**: Módulo de conclusión completado en su totalidad, con:
  - Resumen completo de los logros del taller
  - Sección de conceptos clave aprendidos que abarca AZD, las plantillas y Microsoft Foundry
  - Recomendaciones para continuar el recorrido de aprendizaje
  - Ejercicios de desafío del taller con niveles de dificultad
  - Enlaces de comentarios y asistencia de la comunidad

- **📚 Módulo 3 del taller (Análisis de componentes)**: Objetivos de aprendizaje actualizados con:
  - Orientación para activar GitHub Copilot con servidores MCP
  - Comprensión de la estructura de carpetas de las plantillas de AZD
  - Infraestructura como código (Bicep) patrones de organización
  - Instrucciones para el laboratorio práctico

- **🔧 Módulo 6 del taller (Desmantelamiento)**: Completado con:
  - Objetivos de limpieza de recursos y administración de costos
  - `azd down` uso para desaprovisionar la infraestructura de forma segura
  - Orientación para recuperar servicios cognitivos eliminados temporalmente
  - Sugerencias de exploración adicionales para GitHub Copilot y Azure Portal

#### Corregido
- **🔗 Correcciones de enlaces rotos**: Se resolvieron más de 15 enlaces internos rotos de la documentación:
  - `docs/ai-foundry/ai-model-deployment.md`: se corrigieron las rutas a microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: se corrigieron las rutas de ai-model-deployment.md y production-ai-practices.md
  - `docs/getting-started/first-project.md`: se sustituyó el inexistente cicd-integration.md por deployment-guide.md
  - `examples/retail-scenario.md`: se corrigieron las rutas de las guías de preguntas frecuentes y solución de problemas
  - `examples/container-app/microservices/README.md`: se corrigieron las rutas a la página de inicio del curso y a la guía de implementación
  - `resources/faq.md` y `resources/glossary.md`: se actualizaron las referencias de los capítulos sobre IA
  - `course-outline.md`: se corrigieron las referencias a la guía del instructor y al laboratorio del taller de IA

- **📅 Banner del estado del taller**: Se cambió de «En construcción» al estado de taller activo, con fecha de febrero de 2026

- **🔗 Navegación del taller**: Se corrigieron los enlaces de navegación rotos en workshop README.md que apuntaban a la carpeta inexistente lab-1-azd-basics

#### Modificado
- **Presentación del taller**: Se eliminó el aviso de «en construcción»; el taller ya está completo y listo para usarse
- **Coherencia de la navegación**: Se garantizó que todos los módulos del taller incluyan una navegación adecuada entre módulos
- **Referencias a la ruta de aprendizaje**: Se actualizaron las referencias cruzadas de los capítulos para usar las rutas correctas de microsoft-foundry

#### Validado
- ✅ Todos los archivos Markdown en inglés tienen enlaces internos válidos
- ✅ Los módulos del taller del 0 al 7 están completos e incluyen objetivos de aprendizaje
- ✅ La navegación entre capítulos y módulos funciona correctamente
- ✅ El contenido es adecuado para desarrolladores de IA que usan Microsoft AZD
- ✅ Se mantuvieron en todo momento un lenguaje y una estructura accesibles para principiantes
- ✅ CONTRIBUTING.md ofrece instrucciones claras para quienes contribuyen a la comunidad

#### Implementación técnica
- **Validación de enlaces**: Un script automatizado de PowerShell verificó todos los enlaces internos a archivos .md
- **Auditoría del contenido**: Revisión manual de la integridad del taller y de su adecuación para principiantes
- **Sistema de navegación**: Se aplicaron patrones coherentes de navegación entre capítulos y módulos

#### Notas
- **Alcance**: Los cambios se aplicaron únicamente a la documentación en inglés
- **Traducciones**: Las carpetas de traducciones no se actualizaron en esta versión (la traducción automatizada se sincronizará más adelante)
- **Duración del taller**: El taller completo ofrece ahora entre 3 y 4 horas de aprendizaje práctico

---

### [v3.8.0] - 2025-11-19

#### Documentación avanzada: supervisión, seguridad y patrones multiagente
**Esta versión añade lecciones exhaustivas de nivel A sobre la integración con Application Insights, los patrones de autenticación y la coordinación multiagente para implementaciones de producción.**

#### Añadido
- **📊 Lección de integración con Application Insights**: en `docs/pre-deployment/application-insights.md`:
  - Implementación centrada en AZD con aprovisionamiento automático
  - Plantillas completas de Bicep para Application Insights + Log Analytics
  - Aplicaciones de Python funcionales con telemetría personalizada (Más de 1.200 líneas)
  - de IA/patrones de supervisión de LLM (seguimiento de tokens de modelos de Microsoft Foundry/y costos)
  - 6 diagramas Mermaid (arquitectura, seguimiento distribuido, flujo de telemetría)
  - 3 ejercicios prácticos (alertas, paneles, supervisión de IA)
  - Ejemplos de consultas Kusto y estrategias de optimización de costos
  - Transmisión de métricas en directo y depuración en tiempo real
  - Entre 40 y 50 minutos de aprendizaje, con patrones listos para producción

- **🔐 Lección sobre patrones de autenticación y seguridad**: en `docs/getting-started/authsecurity.md`:
  - 3 patrones de autenticación (cadenas de conexión, Key Vault, identidad administrada)
  - Plantillas completas de infraestructura de Bicep para implementaciones seguras
  - Código de aplicación Node.js con integración del SDK de Azure
  - 3 ejercicios completos (habilitar la identidad administrada, identidad asignada por el usuario, rotación de Key Vault)
  - Procedimientos recomendados de seguridad y configuraciones de RBAC
  - Guía para solucionar problemas y análisis de costos
  - Patrones de autenticación sin contraseña listos para producción

- **🤖 Lección sobre patrones de coordinación multiagente**: en `docs/pre-deployment/coordination-patterns.md`:
  - 5 patrones de coordinación (secuencial, paralelo, jerárquico, basado en eventos, consenso)
  - Implementación completa del servicio orquestador (Python/Flask, más de 1.500 líneas)
  - 3 implementaciones de agentes especializados (Investigador, Redactor, Editor)
  - Integración con Service Bus para poner mensajes en cola
  - Administración del estado en Cosmos DB para sistemas distribuidos
  - 6 diagramas Mermaid que muestran las interacciones entre agentes
  - 3 ejercicios avanzados (manejo de tiempos de espera, lógica de reintentos, disyuntor)
  - Desglose de costos ($240-565/mes) con estrategias de optimización
  - Integración con Application Insights para la supervisión

#### Mejorado
- **Capítulo previo a la implementación**: Ahora incluye patrones completos de supervisión y coordinación
- **Capítulo de introducción**: Mejorado con patrones profesionales de autenticación
- **Preparación para producción**: Cobertura completa, desde la seguridad hasta la observabilidad
- **Programa del curso**: Actualizado para hacer referencia a las nuevas lecciones de los capítulos 3 y 6

#### Modificado
- **Progresión del aprendizaje**: Mejor integración de la seguridad y la supervisión a lo largo del curso
- **Calidad de la documentación**: Estándares de nivel A coherentes (95-97%) en las nuevas lecciones
- **Patrones de producción**: Cobertura integral de principio a fin para implementaciones empresariales

#### Mejorado
- **Experiencia del desarrollador**: Un camino claro desde el desarrollo hasta la supervisión en producción
- **Estándares de seguridad**: Patrones profesionales para la administración de la autenticación y los secretos
- **Observabilidad**: Integración completa de Application Insights con AZD
- **Cargas de trabajo de IA**: Supervisión especializada para los modelos de Microsoft Foundry y los sistemas multiagente

#### Validado
- ✅ Todas las lecciones incluyen código funcional completo (no fragmentos de código)
- ✅ Diagramas Mermaid para el aprendizaje visual (19 en total en 3 lecciones)
- ✅ Ejercicios prácticos con pasos de verificación (9 en total)
- ✅ Plantillas de Bicep listas para producción que se pueden implementar mediante `azd up`
- ✅ Análisis de costos y estrategias de optimización
- ✅ Guías para solucionar problemas y procedimientos recomendados
- ✅ Puntos de comprobación de conocimientos con comandos de verificación

#### Resultados de evaluación de la documentación
- **docs/pre-deployment/application-insights.md**: - Guía completa de supervisión
- **docs/getting-started/authsecurity.md**: - Patrones de seguridad profesionales
- **docs/pre-deployment/coordination-patterns.md**: - Arquitecturas multiagente avanzadas
- **Nuevo contenido general**: - Estándares coherentes de alta calidad

#### Implementación técnica
- **Application Insights**: Log Analytics + telemetría personalizada + seguimiento distribuido
- **Autenticación**: Identidad administrada + Key Vault + patrones de RBAC
- **Multiagente**: Service Bus + Cosmos DB + Container Apps + orquestación
- **Supervisión**: Métricas en tiempo real + consultas de Kusto + alertas + paneles
- **Administración de costos**: Estrategias de muestreo, políticas de retención, controles de presupuesto

### [v3.7.0] - 2025-11-19

#### Mejoras en la calidad de la documentación y nuevo ejemplo de modelos de Microsoft Foundry
**Esta versión mejora la calidad de la documentación en todo el repositorio y agrega un ejemplo completo de implementación de Microsoft Foundry Models con una interfaz de chat gpt-4.1.**

#### Agregado
- **🤖 Ejemplo de chat de Microsoft Foundry Models**: Implementación completa de gpt-4.1 con una implementación funcional en `examples/azure-openai-chat/`:
  - Infraestructura completa de Microsoft Foundry Models (Implementación del modelo gpt-4.1)
  - Interfaz de chat de línea de comandos en Python con historial de conversación
  - Integración con Key Vault para almacenar de forma segura la clave de API
  - Seguimiento del uso de tokens y estimación de costos
  - Limitación de velocidad y manejo de errores
  - README completo con guía de implementación de 35-45 minutos
  - 11 archivos listos para producción (Plantillas de Bicep, aplicación de Python, configuración)
- **📚 Ejercicios de documentación**: Se agregaron ejercicios prácticos a la guía de configuración:
  - Ejercicio 1: Configuración multientorno (15 minutos)
  - Ejercicio 2: Práctica de administración de secretos (10 minutos)
  - Criterios de éxito claros y pasos de verificación
- **✅ Verificación de la implementación**: Se agregó una sección de verificación a la guía de implementación:
  - Procedimientos de comprobación del estado
  - Lista de criterios de éxito
  - Resultados esperados para todos los comandos de implementación
  - Referencia rápida para la solución de problemas

#### Mejorado
- **ejemplos/README.md**: Actualizado para alcanzar una calidad de grado A (93%):
  - Se agregó azure-openai-chat a todas las secciones pertinentes
  - Se actualizó de 3 a 4 el número de ejemplos locales
  - Se agregó a la tabla de ejemplos de aplicaciones de IA
  - Se integró en Inicio rápido para usuarios de nivel intermedio
  - Se agregó a la sección de plantillas de Microsoft Foundry
  - Se actualizaron la matriz de comparación y las secciones de identificación de tecnologías
- **Calidad de la documentación**: Mejorada de B+ (87%) → A- (92%) en toda la carpeta docs:
  - Se agregaron resultados esperados a ejemplos de comandos críticos
  - Se incluyeron pasos de verificación para los cambios de configuración
  - Se mejoró el aprendizaje práctico con ejercicios aplicados

#### Cambió
- **Progresión del aprendizaje**: Mejor integración de ejemplos de IA para estudiantes de nivel intermedio
- **Estructura de la documentación**: Ejercicios más prácticos con resultados claros
- **Proceso de verificación**: Se agregaron criterios de éxito explícitos a los flujos de trabajo clave

#### Mejorada
- **Experiencia del desarrollador**: La implementación de Microsoft Foundry Models ahora tarda entre 35 y 45 minutos (frente a 60-90 en alternativas complejas)
- **Transparencia de costos**: Estimaciones claras de costos ($50-200/mes) para el ejemplo de Microsoft Foundry Models
- **Ruta de aprendizaje**: Los desarrolladores de IA tienen un punto de entrada claro con azure-openai-chat
- **Estándares de documentación**: Resultados esperados y pasos de verificación coherentes

#### Validado
- ✅ El ejemplo de Microsoft Foundry Models funciona correctamente con `azd up`
- ✅ Los 11 archivos de implementación tienen sintaxis correcta
- ✅ Las instrucciones del README coinciden con la experiencia real de implementación
- ✅ Se actualizaron los enlaces de documentación en más de 8 ubicaciones
- ✅ El índice de ejemplos refleja correctamente los 4 ejemplos locales
- ✅ No hay enlaces externos duplicados en las tablas
- ✅ Todas las referencias de navegación son correctas

#### Implementación técnica
- **Arquitectura de Microsoft Foundry Models**: Patrón gpt-4.1 + Key Vault + Container Apps
- **Seguridad**: Compatible con identidad administrada; secretos en Key Vault
- **Supervisión**: Integración con Application Insights
- **Administración de costos**: Seguimiento de tokens y optimización del uso
- **Implementación**: Un solo `azd up` comando para la configuración completa

### [v3.6.0] - 2025-11-19

#### Actualización importante: ejemplos de implementación de Container Apps
**Esta versión incorpora ejemplos completos, listos para producción, de implementación de aplicaciones en contenedores con Azure Developer CLI (AZD), junto con documentación completa e integración en la ruta de aprendizaje.**

#### Agregado
- **🚀 Ejemplos de Container Apps**: Nuevos ejemplos locales en `examples/container-app/`:
  - [Guía maestra](examples/container-app/README.md): Resumen completo de implementaciones en contenedores, inicio rápido, patrones de producción y avanzados
  - [API sencilla con Flask](../../examples/container-app/simple-flask-api): API REST para principiantes con escalado a cero, comprobaciones de estado, supervisión y solución de problemas
  - [Arquitectura de microservicios](../../examples/container-app/microservices): Implementación multi servicio lista para producción (API Gateway, Product, Order, User, Notification), mensajería asincrónica, Service Bus, Cosmos DB, Azure SQL, seguimiento distribuido, implementaciones blue-green/canary
- **Procedimientos recomendados**: Seguridad, supervisión, optimización de costos y CI/CD para cargas de trabajo en contenedores
- **Ejemplos de código**: Completo `azure.yaml`, plantillas de Bicep e implementaciones de servicios en varios lenguajes (Python, Node.js, C#, Go)
- **Pruebas y solución de problemas**: Escenarios de pruebas integrales, comandos de supervisión y orientación para la solución de problemas

#### Cambió
- **README.md**: Se actualizó para destacar y enlazar los nuevos ejemplos de Container Apps en «Ejemplos locales - Aplicaciones en contenedores»
- **ejemplos/README.md**: Se actualizó para destacar los ejemplos de Container Apps, agregar entradas a la matriz de comparación y actualizar la tecnología/referencias de arquitectura
- **Programa del curso y guía de estudio**: Se actualizó para hacer referencia a los nuevos ejemplos de Container Apps y patrones de implementación en los capítulos pertinentes

#### Validado
- ✅ Todos los ejemplos nuevos se pueden implementar con `azd up` y siguen los procedimientos recomendados
- ✅ Se actualizaron los enlaces cruzados y la navegación de la documentación
- ✅ Los ejemplos abarcan desde escenarios para principiantes hasta avanzados, incluidos microservicios de producción

#### Notas
- **Alcance**: Solo documentación y ejemplos en inglés
- **Próximos pasos**: Ampliar con patrones adicionales avanzados para contenedores y automatización de CI/CD en futuras versiones

### [v3.5.0] - 2025-11-19

#### Cambio de marca del producto: Microsoft Foundry
**Esta versión implementa un cambio integral del nombre del producto de «Microsoft Foundry» a «Microsoft Foundry» en toda la documentación en inglés, conforme al cambio de marca oficial de Microsoft.**

#### Cambió
- **🔄 Actualización del nombre del producto**: Cambio de marca completo de «Microsoft Foundry» a «Microsoft Foundry»
  - Se actualizaron todas las referencias de la documentación en inglés en la `docs/` carpeta
  - Se cambió el nombre de la carpeta: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Se cambió el nombre del archivo: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - En total: se actualizaron 23 referencias de contenido en 7 archivos de documentación

- **📁 Cambios en la estructura de carpetas**:
  - `docs/ai-foundry/` se cambió el nombre por `docs/microsoft-foundry/`
  - Se actualizaron todas las referencias cruzadas para reflejar la nueva estructura de carpetas
  - Se validaron los enlaces de navegación en toda la documentación

- **📄 Cambios de nombre de archivos**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Se actualizaron todos los enlaces internos para que apunten al nuevo nombre de archivo

#### Archivos actualizados
- **Documentación de capítulos** (7 archivos):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 actualizaciones de enlaces de navegación
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Se actualizaron 4 referencias al nombre del producto
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Ya usaba Microsoft Foundry (de actualizaciones anteriores)
  - `docs/microsoft-foundry/production-ai-practices.md` - Se actualizaron 3 referencias (descripción general, comentarios de la comunidad, documentación)
  - `docs/getting-started/azd-basics.md` - Se actualizaron 4 enlaces de referencia cruzada
  - `docs/getting-started/first-project.md` - Se actualizaron 2 enlaces de navegación de capítulos
  - `docs/getting-started/installation.md` - Se actualizaron 2 enlaces al capítulo siguiente
  - `docs/troubleshooting/ai-troubleshooting.md` - Se actualizaron 3 referencias (navegación, comunidad de Discord)
  - `docs/troubleshooting/common-issues.md` - Se actualizó 1 enlace de navegación
  - `docs/troubleshooting/debugging.md` - Se actualizó 1 enlace de navegación

- **Archivos de estructura del curso** (2 archivos):
  - `README.md` - Se actualizaron 17 referencias (descripción general del curso, títulos de capítulos, sección de plantillas, perspectivas de la comunidad)
  - `course-outline.md` - Se actualizaron 14 referencias (descripción general, objetivos de aprendizaje, recursos del capítulo)

#### Validado
- ✅ No quedan referencias a rutas de carpetas «ai-foundry» en la documentación en inglés
- ✅ No quedan referencias al nombre de producto «Microsoft Foundry» en la documentación en inglés
- ✅ Todos los enlaces de navegación funcionan con la nueva estructura de carpetas
- ✅ Se completaron correctamente los cambios de nombre de archivos y carpetas
- ✅ Se validaron las referencias cruzadas entre capítulos

#### Notas
- **Alcance**: Cambios aplicados únicamente a la documentación en inglés de la `docs/` carpeta
- **Traducciones**: Carpetas de traducción (`translations/`) no se actualizaron en esta versión
- **Taller**: Materiales del taller (`workshop/`) no se actualizaron en esta versión
- **Ejemplos**: Es posible que los archivos de ejemplo aún hagan referencia a nombres antiguos (se abordará en una actualización futura)
- **Enlaces externos**: Las URL externas y las referencias al repositorio de GitHub no han cambiado

#### Guía de migración para colaboradores
Si tienes ramas locales o documentación que hagan referencia a la estructura anterior:
1. Actualiza las referencias a carpetas: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Actualiza las referencias a archivos: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Reemplaza el nombre del producto: «Microsoft Foundry» → «Microsoft Foundry»
4. Valida que todos los enlaces internos de la documentación sigan funcionando

---

### [v3.4.0] - 2025-10-24

#### Mejoras de vista previa y validación de infraestructura
**Esta versión incorpora compatibilidad completa con la nueva característica de vista previa de Azure Developer CLI y mejora la experiencia de usuario del taller.**

#### Agregado
- **🧪 Documentación de la característica azd provision --preview**: Cobertura completa de la nueva capacidad de vista previa de infraestructura
  - Referencia de comandos y ejemplos de uso en la hoja de referencia
  - Integración detallada en la guía de aprovisionamiento con casos de uso y ventajas
  - Integración de una comprobación previa para validar las implementaciones de forma más segura
  - Actualizaciones de la guía de inicio con prácticas de implementación que priorizan la seguridad
- **🚧 Banner de estado del taller**: Banner HTML profesional que indica el estado de desarrollo del taller
  - Diseño degradado con indicadores de construcción para comunicar la información claramente a los usuarios
  - Marca de tiempo de la última actualización para mayor transparencia
  - Diseño adaptable a dispositivos móviles de todos los tipos

#### Mejorado
- **Seguridad de la infraestructura**: La funcionalidad de vista previa se integró en toda la documentación de implementación
- **Validación previa a la implementación**: Los scripts automatizados ahora incluyen pruebas de vista previa de infraestructura
- **Flujo de trabajo del desarrollador**: Se actualizaron las secuencias de comandos para incluir la vista previa como procedimiento recomendado
- **Experiencia del taller**: Se aclararon las expectativas de los usuarios sobre el estado de desarrollo del contenido

#### Cambió
- **Procedimientos recomendados de implementación**: Ahora se recomienda un flujo de trabajo que prioriza la vista previa
- **Flujo de la documentación**: La validación de infraestructura se adelantó en el proceso de aprendizaje
- **Presentación del taller**: Comunicación profesional del estado con un cronograma de desarrollo claro

#### Mejorado
- **Enfoque que prioriza la seguridad**: Ahora es posible validar los cambios de infraestructura antes de la implementación
- **Colaboración en equipo**: Los resultados de la vista previa se pueden compartir para su revisión y aprobación
- **Conciencia de los costos**: Mejor comprensión de los costos de recursos antes del aprovisionamiento
- **Mitigación de riesgos**: Menos fallos de implementación gracias a la validación anticipada

#### Implementación técnica
- **Integración en varios documentos**: La característica de vista previa se documentó en 4 archivos clave
- **Patrones de comandos**: Sintaxis y ejemplos coherentes en toda la documentación
- **Integración de procedimientos recomendados**: La vista previa se incluyó en los flujos de trabajo y scripts de validación
- **Indicadores visuales**: Etiquetas claras de NUEVO para facilitar el descubrimiento

#### Infraestructura del taller
- **Comunicación del estado**: Banner HTML profesional con estilo degradado
- **Experiencia del usuario**: Un estado de desarrollo claro evita confusiones
- **Presentación profesional**: Mantiene la credibilidad del repositorio y, a la vez, establece las expectativas
- **Transparencia del cronograma**: Marca de tiempo de última actualización de octubre de 2025 para garantizar la rendición de cuentas

### [v3.3.0] - 2025-09-24

#### Materiales del taller mejorados y experiencia de aprendizaje interactiva
**Esta versión incorpora materiales completos para el taller, con guías interactivas en el navegador y rutas de aprendizaje estructuradas.**

#### Agregado
- **🎥 Guía interactiva del taller**: Experiencia de taller en el navegador con capacidad de vista previa de MkDocs
- **📝 Instrucciones estructuradas del taller**: Ruta de aprendizaje guiada en 7 pasos, desde el descubrimiento hasta la personalización
  - 0-Introducción: descripción general y configuración del taller
  - 1-Seleccionar-plantilla-de-IA: proceso de descubrimiento y selección de plantillas
  - 2-Validar-plantilla-de-IA: procedimientos de implementación y validación
  - 3-Analizar-plantilla-de-IA: comprensión de la arquitectura de la plantilla
  - 4-Configurar-plantilla-de-IA: configuración y personalización
  - 5-Personalizar-plantilla-de-IA: modificaciones avanzadas e iteraciones
  - 6-Desmantelar-infraestructura: limpieza y administración de recursos
  - 7-Resumen: síntesis y próximos pasos
- **🛠️ Herramientas del taller**: Configuración de MkDocs con el tema Material para mejorar la experiencia de aprendizaje
- **🎯 Ruta de aprendizaje práctico**: Metodología de 3 pasos (Descubrimiento → Implementación → Personalización)
- **📱 Integración con GitHub Codespaces**: Configuración sencilla del entorno de desarrollo

#### Mejorado
- **Laboratorio del taller de IA**: Ampliado para ofrecer una experiencia de aprendizaje estructurada e integral de 2-3 horas
- **Documentación del taller**: Presentación profesional con navegación y recursos visuales
- **Progresión del aprendizaje**: Orientación paso a paso clara, desde la selección de plantillas hasta la implementación en producción
- **Experiencia del desarrollador**: Herramientas integradas para optimizar los flujos de trabajo de desarrollo

#### Mejorado
- **Accesibilidad**: Interfaz en el navegador con búsqueda, función de copia y selector de tema
- **Aprendizaje a ritmo propio**: Estructura flexible del taller que se adapta a distintas velocidades de aprendizaje
- **Aplicación práctica**: Escenarios reales de implementación de plantillas de IA
- **Integración con la comunidad**: Integración con Discord para brindar soporte y facilitar la colaboración en el taller

#### Características del taller
- **Búsqueda integrada**: Búsqueda rápida de palabras clave y lecciones
- **Copiar bloques de código**: Funcionalidad de copia al pasar el cursor para todos los ejemplos de código
- **Alternancia de tema**: modo oscuro/compatibilidad con el modo claro para distintas preferencias
- **Recursos visuales**: Capturas de pantalla y diagramas para facilitar la comprensión
- **Integración de ayuda**: Acceso directo a Discord para recibir ayuda de la comunidad

### [v3.2.0] - 2025-09-17

#### Reestructuración principal de la navegación y sistema de aprendizaje por capítulos
**Esta versión incorpora una estructura integral de aprendizaje por capítulos, con una navegación mejorada en todo el repositorio.**

#### Añadido
- **📚 Sistema de aprendizaje por capítulos**: Reestructuración de todo el curso en 8 capítulos de aprendizaje progresivo
  - Capítulo 1: Fundamentos e inicio rápido (⭐ - 30-45 min)
  - Capítulo 2: Desarrollo centrado en la IA (⭐⭐ - 1-2 horas)
  - Capítulo 3: Configuración y autenticación (⭐⭐ - 45-60 min)
  - Capítulo 4: Infraestructura como código e implementación (⭐⭐⭐ - 1-1,5 horas)
  - Capítulo 5: Soluciones de IA multiagente (⭐⭐⭐⭐ - 2-3 horas)
  - Capítulo 6: Validación y planificación previas a la implementación (⭐⭐ - 1 hora)
  - Capítulo 7: Solución de problemas y depuración (⭐⭐ - 1-1,5 horas)
  - Capítulo 8: Patrones de producción y empresariales (⭐⭐⭐⭐ - 2-3 horas)
- **📚 Sistema integral de navegación**: Encabezados y pies de página de navegación coherentes en toda la documentación
- **🎯 Seguimiento del progreso**: Lista de verificación para completar el curso y sistema de comprobación del aprendizaje
- **🗺️ Orientación sobre la ruta de aprendizaje**: Puntos de entrada claros según la experiencia y los objetivos
- **🔗 Navegación con referencias cruzadas**: Enlaces claros a capítulos relacionados y requisitos previos

#### Mejorado
- **Estructura del README**: Convertido en una plataforma de aprendizaje estructurada y organizada por capítulos
- **Navegación de la documentación**: Ahora todas las páginas incluyen contexto sobre el capítulo y orientación para avanzar
- **Organización de plantillas**: Ejemplos y plantillas asignados a los capítulos de aprendizaje correspondientes
- **Integración de recursos**: Hojas de referencia, preguntas frecuentes y guías de estudio vinculadas a los capítulos pertinentes
- **Integración de talleres**: Laboratorios prácticos vinculados a los objetivos de aprendizaje de varios capítulos

#### Modificado
- **Progresión del aprendizaje**: Se pasó de documentación lineal a un aprendizaje flexible organizado por capítulos
- **Ubicación de la configuración**: Se reubicó la guía de configuración como Capítulo 3 para mejorar el flujo de aprendizaje
- **Integración del contenido de IA**: Mejor integración del contenido específico de IA a lo largo del recorrido de aprendizaje
- **Contenido de producción**: Patrones avanzados consolidados en el Capítulo 8 para estudiantes del ámbito empresarial

#### Mejorado
- **Experiencia del usuario**: Migas de pan de navegación claras e indicadores de progresión por capítulos
- **Accesibilidad**: Patrones de navegación coherentes para recorrer el curso con mayor facilidad
- **Presentación profesional**: Estructura de curso de estilo universitario, adecuada para la formación académica y empresarial
- **Eficiencia del aprendizaje**: Menos tiempo para encontrar contenido relevante gracias a una organización mejorada

#### Implementación técnica
- **Encabezados de navegación**: Navegación estandarizada por capítulos en más de 40 archivos de documentación
- **Navegación del pie de página**: Orientación coherente para avanzar e indicadores de finalización de capítulos
- **Enlaces cruzados**: Sistema integral de enlaces internos que conecta conceptos relacionados
- **Asignación de capítulos**: Plantillas y ejemplos claramente asociados a los objetivos de aprendizaje

#### Mejoras de la guía de estudio
- **📚 Objetivos de aprendizaje integrales**: Guía de estudio reestructurada para adaptarse al sistema de 8 capítulos
- **🎯 Evaluación por capítulos**: Cada capítulo incluye objetivos de aprendizaje específicos y ejercicios prácticos
- **📋 Seguimiento del progreso**: Plan semanal de aprendizaje con resultados medibles y listas de verificación de finalización
- **❓ Preguntas de evaluación**: Preguntas de validación de conocimientos para cada capítulo, con resultados profesionales
- **🛠️ Ejercicios prácticos**: Actividades prácticas con escenarios reales de implementación y solución de problemas
- **📊 Progresión de habilidades**: Avance claro desde los conceptos básicos hasta los patrones empresariales, con énfasis en el desarrollo profesional
- **🎓 Marco de certificación**: Resultados de desarrollo profesional y sistema de reconocimiento comunitario
- **⏱️ Gestión de plazos**: Plan de aprendizaje estructurado de 10 semanas con validación de hitos

### [v3.1.0] - 2025-09-17

#### Mejoras en las soluciones de IA multiagente
**Esta versión mejora la solución minorista multiagente con nombres más claros para los agentes y documentación mejorada.**

#### Modificado
- **Terminología multiagente**: Se reemplazó «agente Cora» por «agente Customer» en toda la solución minorista multiagente para facilitar la comprensión
- **Arquitectura de agentes**: Se actualizó toda la documentación, las plantillas ARM y los ejemplos de código para usar el nombre coherente «agente Customer»
- **Ejemplos de configuración**: Patrones de configuración de agentes modernizados con convenciones de nomenclatura actualizadas
- **Coherencia de la documentación**: Se garantizó que todas las referencias utilicen nombres de agentes profesionales y descriptivos

#### Mejorado
- **Paquete de plantillas ARM**: Se actualizó retail-multiagent-arm-template con referencias al agente Customer
- **Diagramas de arquitectura**: Diagramas Mermaid actualizados con la nueva nomenclatura de agentes
- **Ejemplos de código**: Las clases de Python y los ejemplos de implementación ahora usan el nombre CustomerAgent
- **Variables de entorno**: Se actualizaron todos los scripts de implementación para usar las CUSTOMER_AGENT_NAME convenciones

#### Mejorado
- **Experiencia del desarrollador**: Funciones y responsabilidades de los agentes más claras en la documentación
- **Preparación para producción**: Mejor alineación con las convenciones de nomenclatura empresariales
- **Materiales de aprendizaje**: Nombres de agentes más intuitivos con fines educativos
- **Facilidad de uso de las plantillas**: Comprensión simplificada de las funciones de los agentes y los patrones de implementación

#### Detalles técnicos
- Diagramas de arquitectura Mermaid actualizados con referencias a CustomerAgent
- Se reemplazaron los nombres de clase CoraAgent por CustomerAgent en los ejemplos de Python
- Se modificaron las configuraciones JSON de las plantillas ARM para usar el tipo de agente «customer»
- Se actualizaron las variables de entorno de CORA_AGENT_* a los patrones CUSTOMER_AGENT_* actualizados
- Se actualizaron todos los comandos de implementación y las configuraciones de contenedores

### [v3.0.0] - 2025-09-12

#### Cambios principales: enfoque en desarrolladores de IA e integración con Microsoft Foundry
**Esta versión convierte el repositorio en un recurso integral de aprendizaje centrado en la IA, con integración de Microsoft Foundry.**

#### Añadido
- **🤖 Ruta de aprendizaje centrada en la IA**: Reestructuración completa que prioriza a desarrolladores e ingenieros de IA
- **Guía de integración de Microsoft Foundry**: Documentación integral para conectar AZD con los servicios de Microsoft Foundry
- **Patrones de implementación de modelos de IA**: Guía detallada sobre selección y configuración de modelos, y estrategias de implementación en producción
- **Laboratorio práctico de IA**: Taller práctico de 2-3 horas para convertir aplicaciones de IA en soluciones implementables con AZD
- **Prácticas recomendadas para IA en producción**: Patrones listos para el entorno empresarial para escalar, supervisar y proteger cargas de trabajo de IA
- **Guía de solución de problemas específicos de IA**: Solución integral de problemas de Microsoft Foundry Models, Cognitive Services y la implementación de IA
- **Galería de plantillas de IA**: Colección destacada de plantillas de Microsoft Foundry con niveles de complejidad
- **Materiales del taller**: Estructura completa del taller con laboratorios prácticos y materiales de referencia

#### Mejorado
- **Estructura del README**: Enfocado en desarrolladores de IA, con datos de interés comunitario del 45 % procedentes de Microsoft Foundry Discord
- **Rutas de aprendizaje**: Recorrido dedicado para desarrolladores de IA junto con las rutas tradicionales para estudiantes e ingenieros de DevOps
- **Recomendaciones de plantillas**: Plantillas de IA destacadas, incluidas azure-search-openai-demo, contoso-chat y openai-chat-app-quickstart
- **Integración comunitaria**: Mayor apoyo de la comunidad de Discord con canales y debates específicos sobre IA

#### Enfoque en seguridad y producción
- **Patrones de identidad administrada**: Configuraciones de autenticación y seguridad específicas para IA
- **Optimización de costos**: Seguimiento del uso de tokens y controles presupuestarios para cargas de trabajo de IA
- **Implementación en varias regiones**: Estrategias para implementar aplicaciones de IA a nivel mundial
- **Supervisión del rendimiento**: Métricas específicas de IA e integración con Application Insights

#### Calidad de la documentación
- **Estructura lineal del curso**: Progresión lógica desde los patrones básicos hasta los avanzados de implementación de IA
- **URL validadas**: Se verificaron todos los enlaces externos a repositorios y se confirmó que son accesibles
- **Referencia completa**: Se validaron todos los enlaces internos de la documentación y se confirmó que funcionan
- **Listo para producción**: Patrones de implementación empresarial con ejemplos del mundo real

### [v2.0.0] - 2025-09-09

#### Cambios principales: reestructuración del repositorio y mejoras profesionales
**Esta versión supone una renovación importante de la estructura del repositorio y de la presentación del contenido.**

#### Añadido
- **Marco de aprendizaje estructurado**: Todas las páginas de documentación incluyen ahora secciones de introducción, objetivos de aprendizaje y resultados de aprendizaje
- **Sistema de navegación**: Se añadieron enlaces a la lección anterior/y a la siguiente en toda la documentación para facilitar una progresión de aprendizaje guiada
- **Guía de estudio**: study-guide.md integral con objetivos de aprendizaje, ejercicios prácticos y materiales de evaluación
- **Presentación profesional**: Se eliminaron todos los iconos emoji para mejorar la accesibilidad y ofrecer una apariencia profesional
- **Estructura del contenido mejorada**: Organización y flujo de los materiales de aprendizaje mejorados

#### Modificado
- **Formato de la documentación**: Toda la documentación se estandarizó con una estructura coherente y centrada en el aprendizaje
- **Flujo de navegación**: Se implementó una progresión lógica en todos los materiales de aprendizaje
- **Presentación del contenido**: Se eliminaron los elementos decorativos en favor de un formato claro y profesional
- **Estructura de enlaces**: Se actualizaron todos los enlaces internos para admitir el nuevo sistema de navegación

#### Mejorado
- **Accesibilidad**: Se eliminaron las dependencias de emojis para mejorar la compatibilidad con lectores de pantalla
- **Apariencia profesional**: Presentación limpia, de estilo académico y adecuada para el aprendizaje empresarial
- **Experiencia de aprendizaje**: Enfoque estructurado con objetivos y resultados claros para cada lección
- **Organización del contenido**: Mejor flujo lógico y conexión entre temas relacionados

### [v1.0.0] - 2025-09-09

#### Versión inicial: repositorio integral de aprendizaje de AZD

#### Añadido
- **Estructura básica de la documentación**
  - Serie completa de guías de inicio
  - Documentación integral de implementación y aprovisionamiento
  - Recursos detallados para la solución de problemas y guías de depuración
  - Herramientas y procedimientos de validación previos a la implementación

- **Módulo de introducción**
  - Fundamentos de AZD: conceptos y terminología básicos
  - Guía de instalación: instrucciones de configuración específicas para cada plataforma
  - Guía de configuración: configuración del entorno y autenticación
  - Tutorial del primer proyecto: aprendizaje práctico paso a paso

- **Módulo de implementación y aprovisionamiento**
  - Guía de implementación: documentación completa del flujo de trabajo
  - Guía de aprovisionamiento: infraestructura como código con Bicep
  - Prácticas recomendadas para implementaciones de producción
  - Patrones de arquitectura multiservicio

- **Módulo de validación previa a la implementación**
  - Planificación de capacidad: validación de la disponibilidad de recursos de Azure
  - Selección de SKU: guía integral de niveles de servicio
  - Comprobaciones previas: scripts de validación automatizados (PowerShell y Bash)
  - Herramientas de estimación de costos y planificación presupuestaria

- **Módulo de solución de problemas**
  - Problemas comunes: problemas frecuentes y sus soluciones
  - Guía de depuración: metodologías sistemáticas para solucionar problemas
  - Técnicas y herramientas avanzadas de diagnóstico
  - Supervisión y optimización del rendimiento

- **Recursos y referencias**
  - Hoja de referencia de comandos: consulta rápida de comandos esenciales
  - Glosario: definiciones exhaustivas de términos y siglas
  - Preguntas frecuentes: respuestas detalladas a las preguntas más comunes
  - Enlaces a recursos externos y contactos de la comunidad

- **Ejemplos y plantillas**
  - Ejemplo de aplicación web sencilla
  - Plantilla de implementación de sitio web estático
  - Configuración de aplicaciones en contenedores
  - Patrones de integración de bases de datos
  - Ejemplos de arquitectura de microservicios
  - Implementaciones de funciones sin servidor

#### Características
- **Compatibilidad multiplataforma**: Guías de instalación y configuración para Windows, macOS y Linux
- **Varios niveles de experiencia**: Contenido diseñado para estudiantes y desarrolladores profesionales
- **Enfoque práctico**: Ejemplos prácticos y escenarios del mundo real
- **Cobertura integral**: Desde los conceptos básicos hasta los patrones empresariales avanzados
- **Enfoque centrado en la seguridad**: Prácticas recomendadas de seguridad integradas en todo el contenido
- **Optimización de costos**: Orientación para implementar soluciones rentables y gestionar recursos

#### Calidad de la documentación
- **Ejemplos de código detallados**: Ejemplos de código prácticos y probados
- **Instrucciones paso a paso**: Orientación clara y práctica
- **Gestión integral de errores**: Solución de problemas comunes
- **Integración de prácticas recomendadas**: Estándares y recomendaciones del sector
- **Compatibilidad de versiones**: Actualizado con los servicios de Azure y las características de azd más recientes

## Mejoras futuras previstas

### Versión 3.1.0 (Previsto)
#### Ampliación de la plataforma de IA
- **Compatibilidad con varios modelos**: Patrones de integración para Hugging Face, Azure Machine Learning y modelos personalizados
- **Marcos de agentes de IA**: Plantillas para implementaciones de LangChain, Semantic Kernel y AutoGen
- **Patrones RAG avanzados**: Opciones de bases de datos vectoriales más allá de Azure AI Search (Pinecone, Weaviate, etc.)
- **Observabilidad de IA**: Supervisión mejorada del rendimiento de los modelos, el uso de tokens y la calidad de las respuestas

#### Experiencia del desarrollador
- **Extensión para VS Code**: Experiencia de desarrollo integrada de AZD y Microsoft Foundry
- **Integración con GitHub Copilot**: Generación de plantillas de AZD asistida por IA
- **Tutoriales interactivos**: Ejercicios prácticos de programación con validación automatizada para escenarios de IA
- **Contenido en vídeo**: Tutoriales en vídeo complementarios para estudiantes visuales, centrados en implementaciones de IA

### Versión 4.0.0 (Previsto)
#### Patrones empresariales de IA
- **Marco de gobernanza**: Gobernanza de modelos de IA, cumplimiento y registros de auditoría
- **IA multiinquilino**: Patrones para prestar servicios a varios clientes con servicios de IA aislados
- **Implementación de IA en el perímetro**: Integración con Azure IoT Edge e instancias de contenedores
- **IA en nube híbrida**: Patrones de implementación multinube e híbrida para cargas de trabajo de IA

#### Características avanzadas
- **Automatización de canalizaciones de IA**: Integración de MLOps con canalizaciones de Azure Machine Learning
- **Seguridad avanzada**: Patrones de confianza cero, puntos de conexión privados y protección avanzada contra amenazas
- **Optimización del rendimiento**: Estrategias avanzadas de ajuste y escalado para aplicaciones de IA de alto rendimiento
- **Distribución global**: Patrones de distribución de contenido y almacenamiento en caché perimetral para aplicaciones de IA

### Versión 3.0.0 (Previsto) - Sustituido por la versión actual
#### Adiciones propuestas, ahora implementadas en v3.0.0
- ✅ **Contenido centrado en IA**: Integración integral con Microsoft Foundry (Completado)
- ✅ **Tutoriales interactivos**: Laboratorio práctico de IA (Completado)
- ✅ **Módulo de seguridad avanzada**: Patrones de seguridad específicos para IA (Completado)
- ✅ **Optimización del rendimiento**: Estrategias para ajustar cargas de trabajo de IA (Completado)

### Versión 2.1.0 (Planificado) - Implementado parcialmente en v3.0.0
#### Mejoras menores: algunas completadas en la versión actual
- ✅ **Ejemplos adicionales**: Escenarios de implementación centrados en IA (Completado)
- ✅ **Preguntas frecuentes ampliadas**: Preguntas específicas sobre IA y solución de problemas (Completado)
- **Integración de herramientas**: Guías mejoradas de integración con IDE y editores
- ✅ **Ampliación de la supervisión**: Patrones de supervisión y alertas específicos para IA (Completado)

#### Aún planificado para una versión futura
- **Documentación optimizada para dispositivos móviles**: Diseño adaptable para aprender desde dispositivos móviles
- **Acceso sin conexión**: Paquetes de documentación descargables
- **Integración mejorada con IDE**: Extensión de VS Code para flujos de trabajo de AZD + IA
- **Panel de la comunidad**: Métricas comunitarias en tiempo real y seguimiento de contribuciones

## Contribuir al registro de cambios

### Notificar cambios
Al contribuir a este repositorio, asegúrate de que las entradas del registro de cambios incluyan:

1. **Número de versión**: De acuerdo con el control de versiones semántico (major.minor.patch)
2. **Fecha**: Fecha de lanzamiento o actualización en formato AAAA-MM-DD
3. **Categoría**: Añadido, Cambiado, En desuso, Eliminado, Corregido, Seguridad
4. **Descripción clara**: Descripción concisa de lo que cambió
5. **Evaluación del impacto**: Cómo afectan los cambios a los usuarios existentes

### Categorías de cambios

#### Añadido
- Nuevas funciones, secciones de documentación o capacidades
- Nuevos ejemplos, plantillas o recursos de aprendizaje
- Herramientas, scripts o utilidades adicionales

#### Cambiado
- Modificaciones a la funcionalidad o documentación existentes
- Actualizaciones para mejorar la claridad o precisión
- Reestructuración del contenido o de la organización

#### En desuso
- Funciones o enfoques que se están retirando gradualmente
- Secciones de documentación programadas para su eliminación
- Métodos que cuentan con mejores alternativas

#### Eliminado
- Funciones, documentación o ejemplos que ya no son pertinentes
- Información obsoleta o enfoques en desuso
- Contenido redundante o consolidado

#### Corregido
- Correcciones de errores en la documentación o el código
- Resolución de problemas o incidencias notificadas
- Mejoras en la precisión o la funcionalidad

#### Seguridad
- Mejoras o correcciones relacionadas con la seguridad
- Actualizaciones de las prácticas recomendadas de seguridad
- Resolución de vulnerabilidades de seguridad

### Pautas de control de versiones semántico

#### Versión principal (X.0.0)
- Cambios importantes que requieren que el usuario realice una acción
- Reestructuración significativa del contenido o de la organización
- Cambios que alteran el enfoque o la metodología fundamentales

#### Versión menor (X.Y.0)
- Nuevas funciones o adiciones de contenido
- Mejoras que mantienen la compatibilidad con versiones anteriores
- Ejemplos, herramientas o recursos adicionales

#### Versión de parche (X.Y.Z)
- Correcciones de errores y otros arreglos
- Mejoras menores en el contenido existente
- Aclaraciones y pequeñas mejoras

## Comentarios y sugerencias de la comunidad

Te animamos a compartir tus comentarios para mejorar este recurso de aprendizaje:

### Cómo enviar comentarios
- **Incidencias de GitHub**: Notifica problemas o sugiere mejoras (También son bienvenidas las incidencias específicas sobre IA)
- **Debates en Discord**: Comparte ideas y participa con la comunidad de Microsoft Foundry
- **Solicitudes de incorporación de cambios**: Contribuye con mejoras directas al contenido, especialmente con plantillas y guías de IA
- **Discord de Microsoft Foundry**: Participa en el #canal de Azure para conversaciones sobre AZD + IA
- **Foros de la comunidad**: Participa en conversaciones más amplias para desarrolladores de Azure

### Categorías de comentarios
- **Precisión del contenido de IA**: Correcciones a la información sobre integración e implementación de servicios de IA
- **Experiencia de aprendizaje**: Sugerencias para mejorar el flujo de aprendizaje para desarrolladores de IA
- **Contenido de IA faltante**: Solicitudes de plantillas, patrones o ejemplos de IA adicionales
- **Accesibilidad**: Mejoras para diversas necesidades de aprendizaje
- **Integración de herramientas de IA**: Sugerencias para integrar mejor los flujos de trabajo de desarrollo de IA
- **Patrones de IA para producción**: Solicitudes de patrones de implementación de IA empresarial

### Compromiso de respuesta
- **Respuesta a incidencias**: En un plazo de 48 horas para los problemas notificados
- **Solicitudes de funciones**: Evaluación en el plazo de una semana
- **Contribuciones de la comunidad**: Revisión en el plazo de una semana
- **Problemas de seguridad**: Prioridad inmediata con respuesta acelerada

## Calendario de mantenimiento

### Actualizaciones periódicas
- **Revisiones mensuales**: Precisión del contenido y validación de enlaces
- **Actualizaciones trimestrales**: Adiciones y mejoras importantes al contenido
- **Revisiones semestrales**: Reestructuración y mejora integrales
- **Versiones anuales**: Actualizaciones de versión principal con mejoras significativas

### Supervisión y garantía de calidad
- **Pruebas automatizadas**: Validación periódica de ejemplos de código y enlaces
- **Integración de comentarios de la comunidad**: Incorporación periódica de las sugerencias de los usuarios
- **Actualizaciones tecnológicas**: Adaptación a los servicios de Azure y las versiones de azd más recientes
- **Auditorías de accesibilidad**: Revisión periódica de los principios de diseño inclusivo

## Política de soporte de versiones

### Soporte de la versión actual
- **Versión principal más reciente**: Soporte completo con actualizaciones periódicas
- **Versión principal anterior**: Actualizaciones de seguridad y correcciones críticas durante 12 meses
- **Versiones heredadas**: Solo soporte de la comunidad, sin actualizaciones oficiales

### Guía de migración
Cuando se publiquen versiones principales, proporcionaremos:
- **Guías de migración**: Instrucciones de transición paso a paso
- **Notas de compatibilidad**: Detalles sobre los cambios incompatibles
- **Soporte para herramientas**: Scripts o utilidades para facilitar la migración
- **Soporte de la comunidad**: Foros dedicados a preguntas sobre migración

---

**Navegación**
- **Lección anterior**: [Guía de estudio](resources/study-guide.md)
- **Lección siguiente**: Volver a [README principal](README.md)

**Mantente al día**: Sigue este repositorio para recibir notificaciones sobre nuevas versiones y actualizaciones importantes de los materiales de aprendizaje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->