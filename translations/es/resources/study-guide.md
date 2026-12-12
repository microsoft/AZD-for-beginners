# Guía de estudio: objetivos de aprendizaje integrales

**Navegación por la ruta de aprendizaje**
- **📚 Página principal del curso**: [AZD para principiantes](../README.md)
- **📖 Empieza a aprender**: [Capítulo 1: Fundamentos e inicio rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Seguimiento del progreso**: [Finalización del curso](../README.md#-course-completion--certification)

## Introducción

Esta guía de estudio integral ofrece objetivos de aprendizaje estructurados, conceptos clave, ejercicios prácticos y materiales de evaluación para ayudarte a dominar Azure Developer CLI (azd). Usa esta guía para hacer un seguimiento de tu progreso y asegurarte de haber cubierto todos los temas esenciales.

## Objetivos de aprendizaje

Al completar esta guía de estudio, podrás:
- Dominar todos los conceptos fundamentales y avanzados de Azure Developer CLI
- Desarrollar habilidades prácticas para implementar y administrar aplicaciones de Azure
- Adquirir confianza para solucionar problemas y optimizar implementaciones
- Comprender las prácticas de implementación listas para producción y las consideraciones de seguridad

## Resultados de aprendizaje

Después de completar todas las secciones de esta guía de estudio, podrás:
- Diseñar, implementar y administrar arquitecturas de aplicaciones completas con azd
- Implementar estrategias integrales de supervisión, seguridad y optimización de costos
- Solucionar por tu cuenta problemas complejos de implementación
- Crear plantillas personalizadas y contribuir a la comunidad de azd

## Estructura de aprendizaje de 8 capítulos

Usa el [registro de validación de muestra fechado](../examples/VALIDATION.md) junto con
esta guía. Su referencia de diciembre es **azd 1.40.2**; el mínimo del paquete Foundry de
**1.37.0** no es una afirmación de que sea la versión más reciente. Una prueba de humo es una comprobación pequeña de
un servicio real en ejecución, como su respuesta de estado. Una compilación correcta
por sí sola no demuestra que el servicio se implemente ni funcione.

Empieza con la [ruta de aprendizaje de aplicaciones locales](../examples/README.md#recommended-learning-path).
Usa entradas generadas y autenticación con identidad de Microsoft Entra, no claves de API
guardadas ni datos reales de clientes. El scaffold de comercio minorista y los proyectos externos tienen
límites independientes de implementación, red de paquetes e implementación; usa sus
pruebas documentadas para elegir un ejercicio, en lugar de suponer que todos los ejemplos están
listos para ejecutarse sin cambios.

### Capítulo 1: Fundamentos e inicio rápido (Semana 1)
**Duración**: 75-120 minutos, incluida la primera implementación | **Complejidad**: ⭐

#### Objetivos de aprendizaje
- Comprender los conceptos básicos y la terminología de Azure Developer CLI
- Instalar y configurar correctamente AZD en tu plataforma de desarrollo
- Implementar tu primera aplicación usando una plantilla existente
- Navegar eficazmente por la interfaz de línea de comandos de AZD

#### Conceptos clave que debes dominar
- Estructura y componentes de un proyecto de AZD (azure.yaml, infra/, src/)
- Flujos de trabajo de implementación basados en plantillas
- Fundamentos de la configuración del entorno
- Administración de grupos de recursos y suscripciones

#### Ejercicios prácticos
1. **Verificación de la instalación**: Instala AZD y verifícalo con `azd version`
2. **Primera implementación**: Implementa la [API local de Flask](../../../examples/container-app/simple-flask-api) y verifica su estado y las respuestas CRUD; no empieces con las plantillas de tareas pendientes archivadas
3. **Configuración del entorno**: Configura las variables de entorno iniciales
4. **Exploración de recursos**: Navega por los recursos implementados en Azure Portal
5. **Entorno de desarrollo**: Comprueba `azd version` en el [contenedor de desarrollo](../docs/chapter-01-foundation/dev-containers.md); distingue entre una compilación correcta de la imagen, la configuración posterior a la creación y el inicio interactivo
6. **Verificación de la limpieza**: Revisa `azd down` para el entorno seleccionado y confirma que sus recursos desaparezcan; no purgues ni elimines automáticamente proyectos reutilizados

#### Preguntas de evaluación
- ¿Cuáles son los componentes principales de un proyecto de AZD?
- ¿Cómo se inicializa un proyecto nuevo a partir de una plantilla?
- ¿Cuál es la diferencia entre `azd up` y `azd deploy`?
- ¿Cómo se administran varios entornos con AZD?

---

### Capítulo 2: Desarrollo centrado en la IA (Semana 2)
**Duración**: 4-5 horas, incluido el taller | **Complejidad**: ⭐⭐

#### Objetivos de aprendizaje
- Integrar los servicios de Microsoft Foundry en los flujos de trabajo de AZD
- Usar el paquete GA `microsoft.foundry` con AZD 1.37.0 o posterior para el desarrollo de agentes hospedados
- Implementar y configurar aplicaciones con tecnología de IA
- Comprender la implementación de RAG (Generación aumentada por recuperación) y sus patrones
- Administrar las implementaciones y el escalado de modelos de IA

#### Conceptos clave que debes dominar
- Integración del servicio Microsoft Foundry Models y administración de API
- Configuración de AI Search e indexación vectorial
- Estrategias de implementación de modelos y planificación de capacidad
- Supervisión de aplicaciones de IA y optimización del rendimiento
- Agent Inspector local frente a seguimientos en la nube, implementación de código fuente y recursos de evaluación en el control de versiones

#### Ejercicios prácticos
1. **Chat sin contraseña**: Sigue la guía de [CLI de chat local](../../../examples/azure-openai-chat) para aprovisionar sus recursos específicos y verificar una respuesta sintética y el historial de conversación
2. **Proyecto RAG opcional**: Revisa el [plan de implementación de Search + OpenAI](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) antes de indexar documentos generados; la compilación de la imagen del backend no certifica la aplicación completa
3. **Configuración de modelos**: Configura varios modelos de IA con distintos propósitos
4. **Supervisión de IA**: Implementa Application Insights para cargas de trabajo de IA
5. **Agente hospedado GA**: Sigue el [tutorial de agentes hospedados](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); compara las respuestas locales y en la nube, revisa un resultado de evaluación y verifica quién es responsable de la limpieza

#### Preguntas de evaluación
- ¿Cómo se configuran los servicios de Microsoft Foundry Models en una plantilla de AZD?
- ¿Cuáles son los componentes clave de una arquitectura RAG?
- ¿Cómo se administran la capacidad y el escalado de los modelos de IA?
- ¿Qué métricas de supervisión son importantes para las aplicaciones de IA?
- ¿Qué extensiones se incluyen en `microsoft.foundry`, y por qué las evaluaciones se instalan por separado?
- ¿Por qué las pruebas locales de agentes siguen generando cargos por modelos de Azure?
- ¿Qué deja `azd down` al reutilizar un proyecto de Foundry existente?
- ¿Por qué el funcionamiento de una CLI de chat local no demuestra que se haya implementado una aplicación RAG o de agente hospedado?

---

### Capítulo 3: Configuración y autenticación (Semana 3)
**Duración**: 90-150 minutos, incluida la práctica de integración | **Complejidad**: ⭐⭐

#### Objetivos de aprendizaje
- Dominar las estrategias de configuración y administración de entornos
- Implementar patrones de autenticación seguros e identidad administrada
- Organizar los recursos con convenciones de nomenclatura adecuadas
- Configurar implementaciones en varios entornos (desarrollo, preparación y producción)

#### Conceptos clave que debes dominar
- Jerarquía de entornos y precedencia de configuración
- Identidad administrada y autenticación de entidades de servicio
- Integración con Key Vault para administrar secretos
- Administración de parámetros específicos de cada entorno

#### Ejercicios prácticos
1. **Configuración de varios entornos**: Configura los entornos de desarrollo, preparación y producción
2. **Configuración de seguridad**: Implementa la autenticación con identidad administrada
3. **Administración de secretos**: Integra Azure Key Vault para datos confidenciales
4. **Administración de parámetros**: Crea configuraciones específicas para cada entorno

#### Preguntas de evaluación
- ¿Cómo se configuran distintos entornos con AZD?
- ¿Qué ventajas tiene usar una identidad administrada en lugar de entidades de servicio?
- ¿Cómo se administran de forma segura los secretos de las aplicaciones?
- ¿Cuál es la jerarquía de configuración en AZD?

---

### Capítulo 4: Infraestructura como código e implementación (Semanas 4-5)
**Duración**: 2-3 horas de lectura; reserva tiempo adicional para la implementación | **Complejidad**: ⭐⭐⭐

#### Objetivos de aprendizaje
- Crear y personalizar plantillas de infraestructura de Bicep
- Implementar patrones y flujos de trabajo de implementación avanzados
- Comprender las estrategias de aprovisionamiento de recursos
- Diseñar arquitecturas escalables con varios servicios

- Implementar aplicaciones en contenedores con Azure Container Apps y AZD


#### Conceptos clave que debes dominar
- Estructura de las plantillas de Bicep y procedimientos recomendados
- Dependencias entre recursos y orden de implementación
- Archivos de parámetros y modularidad de plantillas
- Hooks personalizados y automatización de implementaciones
- Patrones de implementación de aplicaciones en contenedores (inicio rápido, producción y microservicios)

#### Ejercicios prácticos
1. **Creación de plantillas personalizadas**: Crea una plantilla de aplicación con varios servicios
2. **Dominio de Bicep**: Crea componentes de infraestructura modulares y reutilizables
3. **Automatización de implementaciones**: Implementa hooks previos a/y posteriores a la implementación
4. **Diseño de arquitectura**: Implementa una arquitectura compleja de microservicios
5. **Implementación de aplicaciones en contenedores**: Implementa los ejemplos de [API sencilla de Flask](../../../examples/container-app/simple-flask-api) y [arquitectura de microservicios](../../../examples/container-app/microservices) con AZD

#### Preguntas de evaluación
- ¿Cómo se crean plantillas personalizadas de Bicep para AZD?
- ¿Cuáles son los procedimientos recomendados para organizar el código de infraestructura?
- ¿Cómo se administran las dependencias entre recursos en las plantillas?
- ¿Qué patrones de implementación permiten actualizar sin tiempo de inactividad?

---

### Capítulo 5: Soluciones de IA con varios agentes (Semanas 6-7)
**Duración**: 2-3 horas | **Complejidad**: ⭐⭐⭐⭐

#### Objetivos de aprendizaje
- Diseñar e implementar arquitecturas de IA con varios agentes
- Orquestar la coordinación y comunicación entre agentes
- Identificar el trabajo de implementación y supervisión necesario antes de pasar a producción
- Comprender la especialización de agentes y los patrones de flujo de trabajo
- Integrar microservicios en contenedores como parte de soluciones con varios agentes

#### Conceptos clave que debes dominar
- Patrones de arquitectura con varios agentes y principios de diseño
- Protocolos de comunicación entre agentes y flujo de datos
- Estrategias de equilibrio de carga y escalado para agentes de IA
- Supervisión en producción de sistemas con varios agentes
- Comunicación entre servicios en entornos de contenedores

#### Ejercicios prácticos
1. **Revisión de la arquitectura minorista**: Analiza el diseño de referencia de comercio minorista e identifica qué componentes de la aplicación deben implementarse antes de la implementación
2. **Diseño de agentes**: Especifica el comportamiento de los agentes Customer e Inventory como trabajo de implementación; los contenedores del proyecto minorista no contienen código de agentes
3. **Escalado de la arquitectura**: Redacta pruebas de equilibrio de carga y conmutación por error en lugar de suponer que ya están incluidas
4. **Supervisión de producción**: Define los requisitos de supervisión y alertas; aprovisionar Application Insights no instrumenta una aplicación
5. **Integración de microservicios**: Amplía el ejemplo de [arquitectura de microservicios](../../../examples/container-app/microservices) para admitir flujos de trabajo basados en agentes
6. **Prueba de humo de modelos opcional**: Revisa el [comprobador de inferencia sintética](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) del proyecto minorista después de que se apruebe el aprovisionamiento por separado; se requieren las cuatro implementaciones, y la inferencia de modelos no es una prueba integral de agentes

#### Preguntas de evaluación
- ¿Cómo se diseñan patrones eficaces de comunicación entre varios agentes?
- ¿Cuáles son las consideraciones clave para escalar cargas de trabajo de agentes de IA?
- ¿Cómo se supervisan y depuran los sistemas de IA con varios agentes?
- ¿Qué patrones de producción garantizan la confiabilidad de los agentes de IA?

---

### Capítulo 6: Planificación y validación previas a la implementación (Semana 8)
**Duración**: 2-4 horas de lectura; reserva tiempo adicional para adaptar el laboratorio | **Complejidad**: ⭐⭐

#### Objetivos de aprendizaje
- Realizar una planificación de capacidad y validación de recursos exhaustivas
- Elegir SKU de Azure óptimas para obtener una buena relación costo-eficacia
- Implementar comprobaciones y validaciones previas automatizadas
- Planificar implementaciones con estrategias de optimización de costos

#### Conceptos clave que debes dominar
- Cuotas de recursos de Azure y limitaciones de capacidad
- Criterios de selección de SKU y optimización de costos
- Scripts de validación automatizada y pruebas
- Planificación de implementaciones y evaluación de riesgos

#### Ejercicios prácticos
1. **Análisis de capacidad**: Analiza los requisitos de recursos de tus aplicaciones
2. **Optimización de SKU**: Compara y selecciona niveles de servicio rentables
3. **Automatización de la validación**: Implementa scripts de comprobación previos a la implementación
4. **Planificación de costos**: Calcula los costos y presupuestos de implementación

#### Preguntas de evaluación
- ¿Cómo se valida la capacidad de Azure antes de la implementación?
- ¿Qué factores influyen en las decisiones de selección de SKU?
- ¿Cómo se automatiza la validación previa a la implementación?
- ¿Qué estrategias ayudan a optimizar los costos de implementación?
- ¿Por qué pueden aprobarse la validación de ARM y la cuota de modelos disponible y, aun así, un servicio rechazar el aprovisionamiento?
- ¿Qué debes hacer cuando Azure informa de una restricción de aprovisionamiento a nivel de cuenta, en lugar de una falta de capacidad?

---

### Capítulo 7: Solución de problemas y depuración (Semana 9)
**Duración**: 1-1,5 horas | **Complejidad**: ⭐⭐

#### Objetivos de aprendizaje
- Desarrollar enfoques sistemáticos para depurar implementaciones de AZD
- Resolver problemas habituales de implementación y configuración
- Depurar problemas específicos de IA y de rendimiento
- Implementar supervisión y alertas para detectar problemas de forma proactiva

#### Conceptos clave que debes dominar
- Técnicas de diagnóstico y estrategias de registro
- Patrones de error habituales y sus soluciones
- Supervisión y optimización del rendimiento
- Procedimientos de respuesta a incidentes y recuperación

#### Ejercicios prácticos
1. **Habilidades de diagnóstico**: Practica con implementaciones que se hayan dañado intencionadamente
2. **Análisis de registros**: Usa Azure Monitor y Application Insights de forma eficaz
3. **Ajuste del rendimiento**: Optimiza las aplicaciones de bajo rendimiento
4. **Procedimientos de recuperación**: Implementa copias de seguridad y recuperación ante desastres
5. **Gestión segura de errores**: Redacta los datos de diagnóstico privados; si se produce una restricción de aprovisionamiento del servicio, detente y ponte en contacto con el soporte técnico de Azure, en lugar de cambiar identidades, regiones o API para eludirla

#### Preguntas de evaluación
- ¿Cuáles son los errores de implementación más habituales de AZD?
- ¿Cómo se depuran los problemas de autenticación y permisos?
- ¿Qué estrategias de supervisión ayudan a prevenir problemas en producción?
- ¿Cómo se optimiza el rendimiento de las aplicaciones en Azure?

---

### Capítulo 8: Patrones empresariales y de producción (Semanas 10-11)
**Duración**: 2-3 horas | **Complejidad**: ⭐⭐⭐⭐

#### Objetivos de aprendizaje
- Implementar estrategias de implementación de nivel empresarial
- Diseñar patrones de seguridad y marcos de cumplimiento
- Establecer la supervisión, la gobernanza y la administración de costos
- Crear canalizaciones escalables de CI/y CD con integración de AZD
- Aplicar los procedimientos recomendados para implementar aplicaciones en contenedores en producción (seguridad, supervisión, costos, CI/y CD)

#### Conceptos clave que debes dominar
- Requisitos empresariales de seguridad y cumplimiento
- Marcos de gobernanza e implementación de directivas
- Supervisión avanzada y administración de costos
- CI/y CD, integración y canalizaciones de implementación automatizadas
- Estrategias de implementación azul-verde y canario para cargas de trabajo en contenedores

#### Ejercicios prácticos
1. **Seguridad empresarial**: Implementa patrones de seguridad integrales
2. **Marco de gobernanza**: Configura Azure Policy y la administración de recursos
3. **Supervisión avanzada**: Crea paneles y alertas automatizadas
4. **CI/y CD, integración**: Crea canalizaciones de implementación automatizadas
5. **Aplicaciones de contenedor en producción**: Aplica seguridad, supervisión y optimización de costos a la [Arquitectura de microservicios](../../../examples/container-app/microservices) de ejemplo

#### Preguntas de evaluación
- ¿Cómo se implementa la seguridad empresarial en las implementaciones de AZD?
- ¿Qué patrones de gobernanza garantizan el cumplimiento y el control de costos?
- ¿Cómo se diseña una supervisión escalable para sistemas de producción?
- ¿Qué patrones de CI/y CD funcionan mejor con los flujos de trabajo de AZD?

#### Objetivos de aprendizaje
- Comprender los fundamentos y conceptos básicos de Azure Developer CLI
- Instalar y configurar azd correctamente en el entorno de desarrollo
- Completar la primera implementación con una plantilla existente
- Explorar la estructura del proyecto de azd y comprender sus componentes clave

#### Conceptos clave que se deben dominar
- Plantillas, entornos y servicios
- Estructura de configuración de azure.yaml
- Comandos básicos de azd (init, up, down, deploy)
- Principios de infraestructura como código
- Autenticación y autorización de Azure

#### Ejercicios prácticos

**Ejercicio 1.1: Instalación y configuración**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Ejercicio 1.2: Primera implementación**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Ejercicio 1.3: Análisis de la estructura del proyecto**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Preguntas de autoevaluación
1. ¿Cuáles son los tres conceptos básicos de la arquitectura de azd?
2. ¿Cuál es el propósito del archivo azure.yaml?
3. ¿Cómo ayudan los entornos a administrar distintos destinos de implementación?
4. ¿Qué métodos de autenticación se pueden usar con azd?
5. ¿Qué sucede cuando se ejecuta `azd up` por primera vez?

---

## Seguimiento del progreso y marco de evaluación
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Ejercicio 2.2: Configuración avanzada**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Ejercicio 2.3: Configuración de seguridad**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Preguntas de autoevaluación
1. ¿Cómo gestiona azd la precedencia de las variables de entorno?
2. ¿Qué son los enlaces de implementación y cuándo se deben usar?
3. ¿Cómo se configuran distintos SKU para distintos entornos?
4. ¿Cuáles son las implicaciones de seguridad de los distintos métodos de autenticación?
5. ¿Cómo se administran los secretos y los datos de configuración confidenciales?

### Módulo 3: Implementación y aprovisionamiento (Semana 4)

#### Objetivos de aprendizaje
- Dominar los flujos de trabajo de implementación y sus prácticas recomendadas
- Comprender la infraestructura como código con plantillas de Bicep
- Implementar arquitecturas complejas de varios servicios
- Optimizar el rendimiento y la confiabilidad de las implementaciones

#### Conceptos clave que se deben dominar
- Estructura y módulos de las plantillas de Bicep
- Dependencias y orden de los recursos
- Estrategias de implementación (azul-verde, actualizaciones graduales)
- Implementaciones en varias regiones
- Migraciones de bases de datos y administración de datos

#### Ejercicios prácticos

**Ejercicio 3.1: Infraestructura personalizada**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Ejercicio 3.2: Aplicación de varios servicios**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Ejercicio 3.3: Integración de bases de datos**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Preguntas de autoevaluación
1. ¿Cuáles son las ventajas de usar Bicep en lugar de plantillas de ARM?
2. ¿Cómo se gestionan las migraciones de bases de datos en las implementaciones de azd?
3. ¿Qué estrategias existen para implementar sin tiempo de inactividad?
4. ¿Cómo se administran las dependencias entre servicios?
5. ¿Qué aspectos se deben tener en cuenta para las implementaciones en varias regiones?

### Módulo 4: Validación previa a la implementación (Semana 5)

#### Objetivos de aprendizaje
- Implementar comprobaciones exhaustivas previas a la implementación
- Dominar la planificación de capacidad y la validación de recursos
- Comprender la selección de SKU y la optimización de costos
- Crear canalizaciones de validación automatizadas

#### Conceptos clave que se deben dominar
- Cuotas y límites de recursos de Azure
- Criterios de selección de SKU e implicaciones de costos
- Herramientas y scripts de validación automatizados
- Metodologías de planificación de capacidad
- Pruebas y optimización del rendimiento

#### Ejercicios prácticos

**Ejercicio 4.1: Planificación de capacidad**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Ejercicio 4.2: Validación previa**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Ejercicio 4.3: Optimización de SKU**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Preguntas de autoevaluación
1. ¿Qué factores deben influir en las decisiones de selección de SKU?
2. ¿Cómo se valida la disponibilidad de recursos de Azure antes de la implementación?
3. ¿Cuáles son los componentes clave de un sistema de comprobaciones previas?
4. ¿Cómo se estiman y controlan los costos de implementación?
5. ¿Qué supervisión es esencial para planificar la capacidad?

### Módulo 5: Solución de problemas y depuración (Semana 6)

#### Objetivos de aprendizaje
- Dominar metodologías sistemáticas de solución de problemas
- Desarrollar experiencia en la depuración de problemas complejos de implementación
- Implementar supervisión y alertas exhaustivas
- Crear procedimientos de respuesta a incidentes y recuperación

#### Conceptos clave que se deben dominar
- Patrones comunes de fallos de implementación
- Técnicas de análisis y correlación de registros
- Supervisión y optimización del rendimiento
- Detección y respuesta a incidentes de seguridad
- Recuperación ante desastres y continuidad empresarial

#### Ejercicios prácticos

**Ejercicio 5.1: Escenarios de solución de problemas**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Ejercicio 5.2: Implementación de la supervisión**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Ejercicio 5.3: Respuesta a incidentes**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Preguntas de autoevaluación
1. ¿Cuál es el enfoque sistemático para solucionar problemas en las implementaciones de azd?
2. ¿Cómo se correlacionan los registros de varios servicios y recursos?
3. ¿Qué métricas de supervisión son más importantes para detectar problemas cuanto antes?
4. ¿Cómo se implementan procedimientos eficaces de recuperación ante desastres?
5. ¿Cuáles son los componentes clave de un plan de respuesta a incidentes?

### Módulo 6: Temas avanzados y prácticas recomendadas (Semanas 7-8)

#### Objetivos de aprendizaje
- Implementar patrones de implementación de nivel empresarial
- Dominar la integración de CI/y CD y la automatización
- Desarrollar plantillas personalizadas y contribuir a la comunidad
- Comprender los requisitos avanzados de seguridad y cumplimiento

#### Conceptos clave que se deben dominar
- Integración de CI/y CD en canalizaciones
- Desarrollo y distribución de plantillas personalizadas
- Gobernanza empresarial y cumplimiento
- Configuraciones avanzadas de redes y seguridad
- Optimización del rendimiento y administración de costos

#### Ejercicios prácticos

**Ejercicio 6.1: Integración de CI/y CD**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Ejercicio 6.2: Desarrollo de plantillas personalizadas**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Ejercicio 6.3: Implementación empresarial**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Preguntas de autoevaluación
1. ¿Cómo se integra azd en los flujos de trabajo existentes de CI/y CD?
2. ¿Qué aspectos clave se deben tener en cuenta al desarrollar plantillas personalizadas?
3. ¿Cómo se implementan la gobernanza y el cumplimiento en las implementaciones de azd?
4. ¿Cuáles son las prácticas recomendadas para las implementaciones a escala empresarial?
5. ¿Cómo se puede contribuir eficazmente a la comunidad de azd?

## Proyectos prácticos

### Proyecto 1: Sitio web de portafolio personal
**Complejidad**: Principiante  
**Duración**: 1-2 semanas

Crea e implementa un sitio web de portafolio personal con:
- Alojamiento de sitios web estáticos en Azure Storage
- Configuración de dominio personalizado
- Integración de CDN para un rendimiento global
- Canalización de implementación automatizada

**Entregables**:
- Sitio web funcional implementado en Azure
- Plantilla de azd personalizada para implementar portafolios
- Documentación del proceso de implementación
- Análisis de costos y recomendaciones de optimización

### Proyecto 2: Aplicación de administración de tareas
**Complejidad**: Intermedio  
**Duración**: 2-3 semanas

Crea una aplicación de administración de tareas de pila completa con:
- Interfaz de React implementada en App Service
- Backend de API de Node.js con autenticación
- Base de datos PostgreSQL con migraciones
- Supervisión de Application Insights

**Entregables**:
- Aplicación completa con autenticación de usuarios
- Esquema de base de datos y scripts de migración
- Paneles de supervisión y reglas de alertas
- Configuración de implementación para varios entornos

### Proyecto 3: Plataforma de comercio electrónico de microservicios
**Complejidad**: Avanzado  
**Duración**: 4-6 semanas

Diseña e implementa una plataforma de comercio electrónico basada en microservicios:
- Varios servicios de API (catálogo, pedidos, pagos, usuarios)
- Integración de cola de mensajes con Service Bus
- Caché de Redis para optimizar el rendimiento
- Registro y supervisión exhaustivos

**Ejemplo de referencia**: Consulta [Arquitectura de microservicios](../../../examples/container-app/microservices) para ver un ejemplo didáctico con dos servicios y una guía de implementación. Las colas, la persistencia, la autenticación, el procesamiento de pagos y el refuerzo para producción son tareas de proyecto independientes.

**Entregables**:
- Arquitectura completa de microservicios
- Patrones de comunicación entre servicios
- Pruebas y optimización del rendimiento
- Implementación de seguridad lista para producción

## Evaluación y certificación

### Pruebas de conocimientos

Completa estas evaluaciones después de cada módulo:

**Evaluación del módulo 1**: Conceptos básicos e instalación
- Preguntas de opción múltiple sobre los conceptos básicos
- Tareas prácticas de instalación y configuración
- Ejercicio sencillo de implementación

**Evaluación del módulo 2**: Configuración y entornos
- Escenarios de administración de entornos
- Ejercicios de solución de problemas de configuración
- Implementación de la configuración de seguridad

**Evaluación del módulo 3**: Implementación y aprovisionamiento
- Desafíos de diseño de infraestructura
- Escenarios de implementación de varios servicios
- Ejercicios de optimización del rendimiento

**Evaluación del módulo 4**: Validación previa a la implementación
- Estudios de caso de planificación de capacidad
- Escenarios de optimización de costos
- Implementación de una canalización de validación

**Evaluación del módulo 5**: Solución de problemas y depuración
- Ejercicios de diagnóstico de problemas
- Tareas de implementación de supervisión
- Simulaciones de respuesta a incidentes

**Evaluación del módulo 6**: Temas avanzados
- CI/Diseño de canalizaciones de CD
- Desarrollo de plantillas personalizadas
- Escenarios de arquitectura empresarial

### Proyecto final integrador

Diseña e implementa una solución completa que demuestre el dominio de todos los conceptos:

**Requisitos**:
- Arquitectura de aplicación multinivel
- Varios entornos de implementación
- Supervisión y alertas exhaustivas
- Implementación de seguridad y cumplimiento
- Optimización de costos y ajuste del rendimiento
- Documentación y manuales de operaciones completos

**Criterios de evaluación**:
- Calidad de la implementación técnica
- Exhaustividad de la documentación
- Cumplimiento de las prácticas recomendadas y de seguridad
- Optimización del rendimiento y los costos
- Eficacia de la solución de problemas y la supervisión

## Recursos de estudio y referencias

### Documentación oficial
- [Documentación de Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Documentación de Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Recursos de la comunidad
- [Galería de plantillas de AZD](https://azure.github.io/awesome-azd/)
- [Organización Azure-Samples en GitHub](https://github.com/Azure-Samples)
- [Repositorio de Azure Developer CLI en GitHub](https://github.com/Azure/azure-dev)

### Entornos de práctica
- [Cuenta gratuita de Azure](https://azure.microsoft.com/free/)
- [Nivel gratuito de Azure DevOps](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Herramientas adicionales
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Paquete de extensiones de Azure Tools](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Recomendaciones de calendario de estudio

### Estudio a tiempo completo (8 semanas)
- **Semanas 1-2**: Módulos 1-2 (Primeros pasos, configuración)
- **Semanas 3-4**: Módulos 3-4 (Implementación, validación previa a la implementación)
- **Semanas 5-6**: Módulos 5-6 (Solución de problemas, temas avanzados)
- **Semanas 7-8**: Proyectos prácticos y evaluación final

### Estudio a tiempo parcial (16 semanas)
- **Semanas 1-4**: Módulo 1 (Primeros pasos)
- **Semanas 5-7**: Módulo 2 (Configuración y entornos)
- **Semanas 8-10**: Módulo 3 (Implementación y aprovisionamiento)
- **Semanas 11-12**: Módulo 4 (Validación previa a la implementación)
- **Semanas 13-14**: Módulo 5 (Solución de problemas y depuración)
- **Semanas 15-16**: Módulo 6 (Temas avanzados y evaluación)

---

## Seguimiento del progreso y marco de evaluación

### Lista de comprobación para completar los capítulos

Haz un seguimiento de tu progreso en cada capítulo con estos resultados medibles:

#### 📚 Capítulo 1: Fundamentos e inicio rápido
- [ ] **Instalación completada**: AZD instalado y verificado en tu plataforma
- [ ] **Primera implementación**: Plantilla todo-nodejs-mongo implementada correctamente
- [ ] **Configuración del entorno**: Primeras variables de entorno configuradas
- [ ] **Exploración de recursos**: Recursos implementados explorados en Azure Portal
- [ ] **Dominio de comandos**: Comodidad al usar los comandos básicos de AZD

#### 🤖 Capítulo 2: Desarrollo con IA como prioridad  
- [ ] **Implementación de plantilla de IA**: azure-search-openai-demo implementada correctamente
- [ ] **Implementación de RAG**: Indexación y recuperación de documentos configuradas
- [ ] **Configuración de modelos**: Varios modelos de IA configurados para distintos propósitos
- [ ] **Supervisión de IA**: Application Insights implementado para cargas de trabajo de IA
- [ ] **Optimización del rendimiento**: Rendimiento de la aplicación de IA optimizado

#### ⚙️ Capítulo 3: Configuración y autenticación
- [ ] **Configuración de varios entornos**: Entornos de desarrollo, ensayo y producción configurados
- [ ] **Implementación de seguridad**: Autenticación con identidad administrada configurada
- [ ] **Administración de secretos**: Azure Key Vault integrado para datos confidenciales
- [ ] **Administración de parámetros**: Configuraciones específicas de cada entorno creadas
- [ ] **Dominio de la autenticación**: Patrones de acceso seguro implementados

#### 🏗️ Capítulo 4: Infraestructura como código e implementación
- [ ] **Creación de plantillas personalizadas**: Plantilla de aplicación de varios servicios creada
- [ ] **Dominio de Bicep**: Componentes de infraestructura modulares y reutilizables creados
- [ ] **Automatización de implementaciones**: Enlaces previos a la implementación/y posteriores a la implementación implementados
- [ ] **Diseño de arquitectura**: Arquitectura compleja de microservicios implementada
- [ ] **Optimización de plantillas**: Plantillas optimizadas para el rendimiento y los costos

#### 🎯 Capítulo 5: Soluciones de IA multiagente
- [ ] **Revisión de arquitectura de venta minorista**: Componentes de aplicación faltantes identificados; implementación y validación planificadas
- [ ] **Personalización de agentes**: Comportamientos de los agentes de clientes e inventario modificados
- [ ] **Escalado de arquitectura**: Balanceo de carga y escalado automático implementados
- [ ] **Supervisión de producción**: Supervisión y alertas exhaustivas configuradas
- [ ] **Ajuste del rendimiento**: Rendimiento del sistema multiagente optimizado

#### 🔍 Capítulo 6: Validación y planificación previas a la implementación
- [ ] **Análisis de capacidad**: Se analizaron los requisitos de recursos de las aplicaciones
- [ ] **Optimización de SKU**: Se seleccionaron niveles de servicio rentables
- [ ] **Automatización de la validación**: Se implementaron scripts de comprobación previos a la implementación
- [ ] **Planificación de costos**: Se crearon estimaciones de costos y presupuestos de implementación
- [ ] **Evaluación de riesgos**: Se identificaron y mitigaron los riesgos de implementación

#### 🚨 Capítulo 7: Solución de problemas y depuración
- [ ] **Habilidades de diagnóstico**: Se depuraron correctamente implementaciones que se habían dañado intencionalmente
- [ ] **Análisis de registros**: Se utilizaron Azure Monitor y Application Insights de manera eficaz
- [ ] **Ajuste del rendimiento**: Se optimizaron aplicaciones de bajo rendimiento
- [ ] **Procedimientos de recuperación**: Se implementaron copias de seguridad y recuperación ante desastres
- [ ] **Configuración de la supervisión**: Se crearon alertas y supervisión proactivas

#### 🏢 Capítulo 8: Patrones empresariales y de producción
- [ ] **Seguridad empresarial**: Se implementaron patrones de seguridad integrales
- [ ] **Marco de gobernanza**: Se configuraron Azure Policy y la administración de recursos
- [ ] **Supervisión avanzada**: Se crearon paneles y alertas automatizadas
- [ ] **CI/Integración de CD**: Se crearon canalizaciones de implementación automatizadas
- [ ] **Implementación del cumplimiento normativo**: Se cumplieron los requisitos empresariales de cumplimiento normativo

### Cronograma de aprendizaje e hitos

#### Semana 1-2: Creación de los fundamentos
- **Hito**: Implementar la primera aplicación de IA con AZD
- **Validación**: Aplicación funcional accesible mediante una URL pública
- **Habilidades**: Flujos de trabajo básicos de AZD e integración de servicios de IA

#### Semana 3-4: Dominio de la configuración
- **Hito**: Implementación en varios entornos con autenticación segura
- **Validación**: La misma aplicación implementada en dev/staging/prod
- **Habilidades**: Administración de entornos e implementación de seguridad

#### Semana 5-6: Dominio de la infraestructura
- **Hito**: Plantilla personalizada para una aplicación compleja con varios servicios
- **Validación**: Otro miembro del equipo implementó una plantilla reutilizable
- **Habilidades**: Dominio de Bicep y automatización de la infraestructura

#### Semana 7-8: Implementación avanzada de IA
- **Hito**: Solución de IA multiagente lista para producción
- **Validación**: Sistema que gestiona cargas del mundo real con supervisión
- **Habilidades**: Orquestación multiagente y optimización del rendimiento

#### Semana 9-10: Preparación para producción
- **Hito**: Implementación de nivel empresarial con cumplimiento normativo integral
- **Validación**: Supera la revisión de seguridad y la auditoría de optimización de costos
- **Habilidades**: Gobernanza, supervisión e integración de CI/de CD

### Evaluación y certificación

#### Métodos de validación de conocimientos
1. **Implementaciones prácticas**: Aplicaciones funcionales para cada capítulo
2. **Revisiones de código**: Evaluación de la calidad de las plantillas y la configuración
3. **Resolución de problemas**: Escenarios y soluciones para la solución de problemas
4. **Enseñanza entre pares**: Explicar conceptos a otros estudiantes
5. **Contribución a la comunidad**: Compartir plantillas o mejoras

#### Resultados del desarrollo profesional
- **Proyectos para el portafolio**: Implementaciones de aprendizaje y ejercicios de arquitectura; la preparación para producción requiere una implementación y revisión independientes
- **Habilidades técnicas**: Experiencia en implementaciones de AZD e IA según los estándares del sector
- **Capacidad para resolver problemas**: Solución de problemas y optimización de forma autónoma
- **Reconocimiento de la comunidad**: Participación activa en la comunidad de desarrolladores de Azure
- **Progreso profesional**: Habilidades directamente aplicables a puestos de nube e IA

#### Métricas de éxito
- **Tasa de éxito de las implementaciones**: >95 % de implementaciones correctas
- **Tiempo de solución de problemas**: <30 minutos para problemas habituales
- **Optimización del rendimiento**: Mejoras demostrables en costos y rendimiento
- **Revisión de seguridad**: Documente los controles y las brechas restantes con respecto a los requisitos de su organización; completar el curso no certifica el cumplimiento normativo
- **Transferencia de conocimientos**: Capacidad para orientar a otros desarrolladores

### Aprendizaje continuo y participación en la comunidad

#### Manténgase al día
- **Actualizaciones de Azure**: Siga las notas de la versión de Azure Developer CLI
- **Eventos de la comunidad**: Participe en eventos para desarrolladores de Azure e IA
- **Documentación**: Contribuya a la documentación y los ejemplos de la comunidad
- **Ciclo de retroalimentación**: Envíe comentarios sobre el contenido del curso y los servicios de Azure

#### Desarrollo profesional
- **Red profesional**: Conéctese con expertos en Azure e IA
- **Oportunidades para dar charlas**: Presente lo aprendido en conferencias o encuentros
- **Contribución al código abierto**: Contribuya a las herramientas y plantillas de AZD
- **Mentoría**: Oriente a otros desarrolladores en su proceso de aprendizaje de AZD

---

**Navegación por los capítulos:**
- **📚 Página principal del curso**: [AZD para principiantes](../README.md)
- **📖 Empezar a aprender**: [Capítulo 1: Fundamentos e inicio rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Seguimiento del progreso**: Realice un seguimiento de su avance en el completo programa de aprendizaje de 8 capítulos
- **🤝 Comunidad**: [Discord de Azure](https://discord.gg/microsoft-azure) para obtener ayuda y conversar

**Seguimiento del progreso de estudio**: Utilice esta guía estructurada para dominar Azure Developer CLI mediante un aprendizaje progresivo y práctico, con resultados medibles y beneficios para el desarrollo profesional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->