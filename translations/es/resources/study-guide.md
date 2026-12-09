# Guía de estudio - Objetivos de aprendizaje integrales

**Navegación de la ruta de aprendizaje**
- **📚 Inicio del curso**: [AZD para principiantes](../README.md)
- **📖 Empieza a aprender**: [Capítulo 1: Fundamentos e inicio rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Seguimiento del progreso**: [Finalización del curso](../README.md#-course-completion--certification)

## Introducción

Esta guía de estudio integral ofrece objetivos de aprendizaje estructurados, conceptos clave, ejercicios prácticos y materiales de evaluación para ayudarte a dominar Azure Developer CLI (azd). Usa esta guía para hacer un seguimiento de tu progreso y asegurarte de haber cubierto todos los temas esenciales.

## Objetivos de aprendizaje

Al completar esta guía de estudio, podrás:
- Dominar todos los conceptos fundamentales y avanzados de Azure Developer CLI
- Desarrollar habilidades prácticas para implementar y administrar aplicaciones de Azure
- Ganar confianza para solucionar problemas y optimizar implementaciones
- Comprender las prácticas de implementación listas para producción y las consideraciones de seguridad

## Resultados de aprendizaje

Después de completar todas las secciones de esta guía de estudio, podrás:
- Diseñar, implementar y administrar arquitecturas completas de aplicaciones con azd
- Implementar estrategias integrales de supervisión, seguridad y optimización de costos
- Solucionar problemas complejos de implementación de forma independiente
- Crear plantillas personalizadas y contribuir a la comunidad de azd

## Estructura de aprendizaje de 8 capítulos

### Capítulo 1: Fundamentos e inicio rápido (Semana 1)
**Duración**: 30-45 minutos | **Complejidad**: ⭐

#### Objetivos de aprendizaje
- Comprender los conceptos básicos y la terminología de Azure Developer CLI
- Instalar y configurar AZD correctamente en tu plataforma de desarrollo
- Implementar tu primera aplicación usando una plantilla existente
- Navegar eficazmente por la interfaz de línea de comandos de AZD

#### Conceptos clave que debes dominar
- Estructura y componentes de los proyectos AZD (azure.yaml, infra/, src/)
- Flujos de trabajo de implementación basados en plantillas
- Fundamentos de la configuración del entorno
- Administración de grupos de recursos y suscripciones

#### Ejercicios prácticos
1. **Verificación de la instalación**: Instala AZD y verifica la instalación con `azd version`
2. **Primera implementación**: Implementa correctamente la plantilla todo-nodejs-mongo
3. **Configuración del entorno**: Configura tus primeras variables de entorno
4. **Exploración de recursos**: Explora los recursos implementados en Azure Portal

#### Preguntas de evaluación
- ¿Cuáles son los componentes básicos de un proyecto AZD?
- ¿Cómo se inicializa un proyecto nuevo a partir de una plantilla?
- ¿Cuál es la diferencia entre `azd up` y `azd deploy`?
- ¿Cómo se administran varios entornos con AZD?

---

### Capítulo 2: Desarrollo con IA como prioridad (Semana 2)
**Duración**: 4-5 horas, incluido el taller | **Complejidad**: ⭐⭐

#### Objetivos de aprendizaje
- Integrar los servicios de Microsoft Foundry con los flujos de trabajo de AZD
- Usar el paquete GA `microsoft.foundry` con AZD 1.37.0+ para el desarrollo de agentes alojados
- Implementar y configurar aplicaciones basadas en IA
- Comprender los patrones de implementación de RAG (generación aumentada por recuperación)
- Administrar las implementaciones y el escalado de modelos de IA

#### Conceptos clave que debes dominar
- Integración del servicio Microsoft Foundry Models y administración de API
- Configuración de AI Search e indexación vectorial
- Estrategias de implementación de modelos y planificación de capacidad
- Supervisión de aplicaciones de IA y optimización del rendimiento
- Local Agent Inspector frente a los seguimientos en la nube, la implementación del código fuente y los recursos de evaluación en el control de versiones

#### Ejercicios prácticos
1. **Implementación de chat con IA**: Implementa la plantilla azure-search-openai-demo
2. **Implementación de RAG**: Configura la indexación y recuperación de documentos
3. **Configuración de modelos**: Configura varios modelos de IA con distintos propósitos
4. **Supervisión de IA**: Implementa Application Insights para cargas de trabajo de IA
5. **Agente alojado GA**: Sigue el [tutorial de agentes alojados](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); compara las respuestas locales y en la nube, revisa un resultado de evaluación y verifica quién es responsable de la limpieza

#### Preguntas de evaluación
- ¿Cómo se configuran los servicios de Microsoft Foundry Models en una plantilla de AZD?
- ¿Cuáles son los componentes clave de una arquitectura RAG?
- ¿Cómo se administran la capacidad y el escalado de los modelos de IA?
- ¿Qué métricas de supervisión son importantes para las aplicaciones de IA?
- ¿Qué extensiones se incluyen en `microsoft.foundry` y por qué se instalan las evaluaciones por separado?
- ¿Por qué las pruebas locales de agentes siguen generando cargos por los modelos de Azure?
- ¿Qué deja atrás `azd down` cuando se reutiliza un proyecto existente de Foundry?

---

### Capítulo 3: Configuración y autenticación (Semana 3)
**Duración**: 45-60 minutos | **Complejidad**: ⭐⭐

#### Objetivos de aprendizaje
- Dominar las estrategias de configuración y administración de entornos
- Implementar patrones de autenticación seguros e identidades administradas
- Organizar los recursos con convenciones de nomenclatura adecuadas
- Configurar implementaciones en varios entornos (desarrollo, ensayo, producción)

#### Conceptos clave que debes dominar
- Jerarquía de entornos y precedencia de configuración
- Identidad administrada y autenticación de entidad de servicio
- Integración de Key Vault para la administración de secretos
- Administración de parámetros específicos de cada entorno

#### Ejercicios prácticos
1. **Configuración de varios entornos**: Configura entornos de desarrollo, ensayo y producción
2. **Configuración de seguridad**: Implementa la autenticación con identidad administrada
3. **Administración de secretos**: Integra Azure Key Vault para los datos confidenciales
4. **Administración de parámetros**: Crea configuraciones específicas para cada entorno

#### Preguntas de evaluación
- ¿Cómo se configuran distintos entornos con AZD?
- ¿Qué ventajas tiene usar la identidad administrada en lugar de entidades de servicio?
- ¿Cómo se administran los secretos de las aplicaciones de forma segura?
- ¿Cuál es la jerarquía de configuración en AZD?

---

### Capítulo 4: Infraestructura como código e implementación (Semanas 4-5)
**Duración**: 1-1.5 horas | **Complejidad**: ⭐⭐⭐

#### Objetivos de aprendizaje
- Crear y personalizar plantillas de infraestructura de Bicep
- Implementar patrones y flujos de trabajo de implementación avanzados
- Comprender las estrategias de aprovisionamiento de recursos
- Diseñar arquitecturas escalables con varios servicios

- Implementar aplicaciones en contenedores con Azure Container Apps y AZD


#### Conceptos clave que debes dominar
- Estructura de las plantillas de Bicep y prácticas recomendadas
- Dependencias entre recursos y orden de implementación
- Archivos de parámetros y modularidad de plantillas
- Ganchos personalizados y automatización de implementaciones
- Patrones de implementación de aplicaciones en contenedores (inicio rápido, producción, microservicios)

#### Ejercicios prácticos
1. **Creación de plantillas personalizadas**: Crea una plantilla para una aplicación con varios servicios
2. **Dominio de Bicep**: Crea componentes de infraestructura modulares y reutilizables
3. **Automatización de implementaciones**: Implementa ganchos previos y posteriores a la implementación
4. **Diseño de arquitectura**: Implementa una arquitectura compleja de microservicios
5. **Implementación de aplicaciones en contenedores**: Implementa los ejemplos de [API simple de Flask](../../../examples/container-app/simple-flask-api) y [Arquitectura de microservicios](../../../examples/container-app/microservices) con AZD

#### Preguntas de evaluación
- ¿Cómo se crean plantillas personalizadas de Bicep para AZD?
- ¿Cuáles son las prácticas recomendadas para organizar el código de infraestructura?
- ¿Cómo se administran las dependencias entre recursos en las plantillas?
- ¿Qué patrones de implementación permiten realizar actualizaciones sin tiempo de inactividad?

---

### Capítulo 5: Soluciones de IA con varios agentes (Semanas 6-7)
**Duración**: 2-3 horas | **Complejidad**: ⭐⭐⭐⭐

#### Objetivos de aprendizaje
- Diseñar e implementar arquitecturas de IA con varios agentes
- Orquestar la coordinación y comunicación entre agentes
- Implementar soluciones de IA listas para producción con supervisión
- Comprender la especialización de agentes y los patrones de flujo de trabajo
- Integrar microservicios en contenedores como parte de soluciones con varios agentes

#### Conceptos clave que debes dominar
- Patrones de arquitectura con varios agentes y principios de diseño
- Protocolos de comunicación entre agentes y flujo de datos
- Estrategias de equilibrio de carga y escalado para agentes de IA
- Supervisión de sistemas con varios agentes en producción
- Comunicación entre servicios en entornos en contenedores

#### Ejercicios prácticos
1. **Revisión de la arquitectura minorista**: Analiza el plano de arquitectura minorista e identifica qué componentes de la aplicación deben implementarse antes de la implementación
2. **Personalización de agentes**: Modifica el comportamiento de los agentes Customer e Inventory
3. **Escalado de arquitectura**: Implementa el equilibrio de carga y el escalado automático
4. **Supervisión de producción**: Configura una supervisión y alertas integrales
5. **Integración de microservicios**: Amplía el ejemplo de [Arquitectura de microservicios](../../../examples/container-app/microservices) para admitir flujos de trabajo basados en agentes

#### Preguntas de evaluación
- ¿Cómo se diseñan patrones eficaces de comunicación entre varios agentes?
- ¿Cuáles son las consideraciones clave para escalar las cargas de trabajo de agentes de IA?
- ¿Cómo se supervisan y depuran los sistemas de IA con varios agentes?
- ¿Qué patrones de producción garantizan la confiabilidad de los agentes de IA?

---

### Capítulo 6: Validación y planificación previas a la implementación (Semana 8)
**Duración**: 1 hora | **Complejidad**: ⭐⭐

#### Objetivos de aprendizaje
- Realizar una planificación integral de capacidad y validar los recursos
- Seleccionar las SKU óptimas de Azure para lograr una buena relación costo-eficacia
- Implementar comprobaciones y validaciones automatizadas previas al vuelo
- Planificar implementaciones con estrategias de optimización de costos

#### Conceptos clave que debes dominar
- Cuotas y limitaciones de capacidad de los recursos de Azure
- Criterios de selección de SKU y optimización de costos
- Scripts automatizados de validación y pruebas
- Planificación de implementaciones y evaluación de riesgos

#### Ejercicios prácticos
1. **Análisis de capacidad**: Analiza los requisitos de recursos de tus aplicaciones
2. **Optimización de SKU**: Compara y selecciona niveles de servicio rentables
3. **Automatización de validaciones**: Implementa scripts de comprobación previos a la implementación
4. **Planificación de costos**: Crea estimaciones de costos y presupuestos de implementación

#### Preguntas de evaluación
- ¿Cómo se valida la capacidad de Azure antes de la implementación?
- ¿Qué factores influyen en las decisiones de selección de SKU?
- ¿Cómo se automatiza la validación previa a la implementación?
- ¿Qué estrategias ayudan a optimizar los costos de implementación?

---

### Capítulo 7: Solución de problemas y depuración (Semana 9)
**Duración**: 1-1.5 horas | **Complejidad**: ⭐⭐

#### Objetivos de aprendizaje
- Desarrollar enfoques sistemáticos de depuración para implementaciones de AZD
- Resolver problemas comunes de implementación y configuración
- Depurar problemas específicos de IA y problemas de rendimiento
- Implementar supervisión y alertas para detectar problemas de forma proactiva

#### Conceptos clave que debes dominar
- Técnicas de diagnóstico y estrategias de registro
- Patrones de errores comunes y sus soluciones
- Supervisión y optimización del rendimiento
- Procedimientos de respuesta a incidentes y recuperación

#### Ejercicios prácticos
1. **Habilidades de diagnóstico**: Practica con implementaciones dañadas intencionalmente
2. **Análisis de registros**: Usa Azure Monitor y Application Insights de manera eficaz
3. **Ajuste del rendimiento**: Optimiza las aplicaciones de rendimiento lento
4. **Procedimientos de recuperación**: Implementa copias de seguridad y recuperación ante desastres

#### Preguntas de evaluación
- ¿Cuáles son los errores más comunes en las implementaciones de AZD?
- ¿Cómo se depuran los problemas de autenticación y permisos?
- ¿Qué estrategias de supervisión ayudan a prevenir problemas en producción?
- ¿Cómo se optimiza el rendimiento de las aplicaciones en Azure?

---

### Capítulo 8: Patrones de producción y empresariales (Semanas 10-11)
**Duración**: 2-3 horas | **Complejidad**: ⭐⭐⭐⭐

#### Objetivos de aprendizaje
- Implementar estrategias de implementación de nivel empresarial
- Diseñar patrones de seguridad y marcos de cumplimiento
- Establecer supervisión, gobernanza y administración de costos
- Crear canalizaciones de CI/CD escalables con integración de AZD
- Aplicar prácticas recomendadas para implementaciones de aplicaciones en contenedores en producción (seguridad, supervisión, costos, CI/CD)

#### Conceptos clave que debes dominar
- Requisitos de seguridad y cumplimiento empresarial
- Marcos de gobernanza e implementación de directivas
- Supervisión avanzada y administración de costos
- Integración de CI/CD y canalizaciones automatizadas de implementación
- Estrategias de implementación azul-verde y canaria para cargas de trabajo en contenedores

#### Ejercicios prácticos
1. **Seguridad empresarial**: Implementa patrones de seguridad integrales
2. **Marco de gobernanza**: Configura Azure Policy y la administración de recursos
3. **Supervisión avanzada**: Crea paneles y alertas automatizadas
4. **Integración de CI/CD**: Crea canalizaciones automatizadas de implementación
5. **Container Apps en producción**: Aplica seguridad, supervisión y optimización de costos al ejemplo de [Arquitectura de microservicios](../../../examples/container-app/microservices)

#### Preguntas de evaluación
- ¿Cómo se implementa la seguridad empresarial en implementaciones de AZD?
- ¿Qué patrones de gobernanza garantizan el cumplimiento y el control de costos?
- ¿Cómo se diseña una supervisión escalable para sistemas de producción?
- ¿Qué patrones de CI/CD funcionan mejor con los flujos de trabajo de AZD?

#### Objetivos de aprendizaje
- Comprender los fundamentos y conceptos básicos de Azure Developer CLI
- Instalar y configurar correctamente azd en tu entorno de desarrollo
- Completar tu primera implementación usando una plantilla existente
- Explorar la estructura del proyecto azd y comprender sus componentes clave

#### Conceptos clave que debes dominar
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
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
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
5. ¿Qué ocurre cuando ejecutas `azd up` por primera vez?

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
1. ¿Cómo administra azd la precedencia de las variables de entorno?
2. ¿Qué son los ganchos de implementación y cuándo se deben usar?
3. ¿Cómo se configuran distintas SKU para distintos entornos?
4. ¿Cuáles son las implicaciones de seguridad de los distintos métodos de autenticación?
5. ¿Cómo se administran los secretos y los datos de configuración confidenciales?

### Módulo 3: Implementación y aprovisionamiento (Semana 4)

#### Objetivos de aprendizaje
- Dominar los flujos de trabajo de implementación y las prácticas recomendadas
- Comprender la infraestructura como código con plantillas de Bicep
- Implementar arquitecturas complejas con varios servicios
- Optimizar el rendimiento y la confiabilidad de las implementaciones

#### Conceptos clave que debes dominar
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

**Ejercicio 3.2: Aplicación multiservicio**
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
1. ¿Cuáles son las ventajas de usar Bicep en lugar de plantillas ARM?
2. ¿Cómo se gestionan las migraciones de bases de datos en las implementaciones de azd?
3. ¿Qué estrategias existen para realizar implementaciones sin tiempo de inactividad?
4. ¿Cómo se gestionan las dependencias entre servicios?
5. ¿Qué aspectos deben tenerse en cuenta para las implementaciones multirregión?

### Módulo 4: Validación previa a la implementación (semana 5)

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
1. ¿Qué factores deberían influir en las decisiones de selección de SKU?
2. ¿Cómo se valida la disponibilidad de recursos de Azure antes de la implementación?
3. ¿Cuáles son los componentes clave de un sistema de comprobación previa?
4. ¿Cómo se estiman y controlan los costos de implementación?
5. ¿Qué supervisión es esencial para la planificación de capacidad?

### Módulo 5: Solución de problemas y depuración (semana 6)

#### Objetivos de aprendizaje
- Dominar metodologías sistemáticas para la solución de problemas
- Desarrollar conocimientos especializados en la depuración de problemas complejos de implementación
- Implementar supervisión y alertas exhaustivas
- Crear procedimientos de respuesta a incidentes y recuperación

#### Conceptos clave que se deben dominar
- Patrones comunes de errores de implementación
- Técnicas de análisis y correlación de registros
- Supervisión y optimización del rendimiento
- Detección y respuesta a incidentes de seguridad
- Recuperación ante desastres y continuidad del negocio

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
3. ¿Qué métricas de supervisión son más importantes para detectar problemas de forma temprana?
4. ¿Cómo se implementan procedimientos eficaces de recuperación ante desastres?
5. ¿Cuáles son los componentes clave de un plan de respuesta a incidentes?

### Módulo 6: Temas avanzados y prácticas recomendadas (semanas 7-8)

#### Objetivos de aprendizaje
- Implementar patrones de implementación de nivel empresarial
- Dominar la integración y automatización de CI/CD
- Desarrollar plantillas personalizadas y contribuir a la comunidad
- Comprender los requisitos avanzados de seguridad y cumplimiento

#### Conceptos clave que se deben dominar
- Patrones de integración de canalizaciones de CI/CD
- Desarrollo y distribución de plantillas personalizadas
- Gobernanza y cumplimiento empresariales
- Configuraciones avanzadas de redes y seguridad
- Optimización del rendimiento y gestión de costos

#### Ejercicios prácticos

**Ejercicio 6.1: Integración de CI/CD**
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
1. ¿Cómo se integra azd en los flujos de trabajo de CI/CD existentes?
2. ¿Cuáles son las consideraciones clave para desarrollar plantillas personalizadas?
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
- Integración de CDN para obtener un rendimiento global
- Canalización de implementación automatizada

**Entregables**:
- Sitio web en funcionamiento implementado en Azure
- Plantilla personalizada de azd para implementar portafolios
- Documentación del proceso de implementación
- Análisis de costos y recomendaciones de optimización

### Proyecto 2: Aplicación de gestión de tareas
**Complejidad**: Intermedio  
**Duración**: 2-3 semanas

Crea una aplicación de gestión de tareas de pila completa con:
- Frontend de React implementado en App Service
- Backend de API de Node.js con autenticación
- Base de datos PostgreSQL con migraciones
- Supervisión de Application Insights

**Entregables**:
- Aplicación completa con autenticación de usuarios
- Esquema de base de datos y scripts de migración
- Paneles de supervisión y reglas de alertas
- Configuración de implementación para varios entornos

### Proyecto 3: Plataforma de comercio electrónico con microservicios
**Complejidad**: Avanzado  
**Duración**: 4-6 semanas

Diseña e implementa una plataforma de comercio electrónico basada en microservicios:
- Varios servicios de API (catálogo, pedidos, pagos, usuarios)
- Integración de colas de mensajes con Service Bus
- Caché de Redis para optimizar el rendimiento
- Registro y supervisión exhaustivos

**Ejemplo de referencia**: Consulta [Arquitectura de microservicios](../../../examples/container-app/microservices) para ver un ejemplo educativo de dos servicios y una guía de implementación. Las colas, la persistencia, la autenticación, el procesamiento de pagos y el refuerzo para producción son tareas de proyecto independientes.

**Entregables**:
- Arquitectura completa de microservicios
- Patrones de comunicación entre servicios
- Pruebas y optimización del rendimiento
- Implementación de seguridad lista para producción

## Evaluación y certificación

### Comprobaciones de conocimientos

Completa estas evaluaciones después de cada módulo:

**Evaluación del módulo 1**: Conceptos básicos e instalación
- Preguntas de opción múltiple sobre conceptos fundamentales
- Tareas prácticas de instalación y configuración
- Ejercicio de implementación sencilla

**Evaluación del módulo 2**: Configuración y entornos
- Escenarios de gestión de entornos
- Ejercicios de solución de problemas de configuración
- Implementación de la configuración de seguridad

**Evaluación del módulo 3**: Implementación y aprovisionamiento
- Desafíos de diseño de infraestructura
- Escenarios de implementación multiservicio
- Ejercicios de optimización del rendimiento

**Evaluación del módulo 4**: Validación previa a la implementación
- Estudios de casos de planificación de capacidad
- Escenarios de optimización de costos
- Implementación de canalizaciones de validación

**Evaluación del módulo 5**: Solución de problemas y depuración
- Ejercicios de diagnóstico de problemas
- Tareas de implementación de la supervisión
- Simulaciones de respuesta a incidentes

**Evaluación del módulo 6**: Temas avanzados
- Diseño de canalizaciones de CI/CD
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
- Cumplimiento de la seguridad y las prácticas recomendadas
- Optimización del rendimiento y los costos
- Eficacia de la solución de problemas y la supervisión

## Recursos de estudio y referencias

### Documentación oficial
- [Documentación de Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Documentación de Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Centro de arquitectura de Azure](https://learn.microsoft.com/en-us/azure/architecture/)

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

## Recomendaciones de horarios de estudio

### Estudio a tiempo completo (8 semanas)
- **Semanas 1-2**: Módulos 1-2 (Primeros pasos, Configuración)
- **Semanas 3-4**: Módulos 3-4 (Implementación, Preparación para la implementación)
- **Semanas 5-6**: Módulos 5-6 (Solución de problemas, Temas avanzados)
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

Haz un seguimiento de tu progreso en cada capítulo con estos resultados cuantificables:

#### 📚 Capítulo 1: Fundamentos e inicio rápido
- [ ] **Instalación completada**: AZD instalado y verificado en tu plataforma
- [ ] **Primera implementación**: Plantilla todo-nodejs-mongo implementada correctamente
- [ ] **Configuración del entorno**: Primeras variables de entorno configuradas
- [ ] **Navegación por los recursos**: Recursos implementados explorados en Azure Portal
- [ ] **Dominio de comandos**: Manejo cómodo de los comandos básicos de AZD

#### 🤖 Capítulo 2: Desarrollo centrado en la IA  
- [ ] **Implementación de plantilla de IA**: azure-search-openai-demo implementada correctamente
- [ ] **Implementación de RAG**: Indexación y recuperación de documentos configuradas
- [ ] **Configuración de modelos**: Varios modelos de IA configurados con distintos propósitos
- [ ] **Supervisión de IA**: Application Insights implementado para cargas de trabajo de IA
- [ ] **Optimización del rendimiento**: Rendimiento de la aplicación de IA ajustado

#### ⚙️ Capítulo 3: Configuración y autenticación
- [ ] **Configuración de varios entornos**: Entornos de desarrollo, ensayo y producción configurados
- [ ] **Implementación de seguridad**: Autenticación de identidad administrada configurada
- [ ] **Administración de secretos**: Azure Key Vault integrado para datos confidenciales
- [ ] **Administración de parámetros**: Configuraciones específicas por entorno creadas
- [ ] **Dominio de la autenticación**: Patrones de acceso seguro implementados

#### 🏗️ Capítulo 4: Infraestructura como código e implementación
- [ ] **Creación de plantilla personalizada**: Plantilla de aplicación multiservicio creada
- [ ] **Dominio de Bicep**: Componentes de infraestructura modulares y reutilizables creados
- [ ] **Automatización de implementaciones**: Hooks previos y posteriores a la implementación implementados
- [ ] **Diseño de arquitectura**: Arquitectura compleja de microservicios implementada
- [ ] **Optimización de plantillas**: Plantillas optimizadas para el rendimiento y los costos

#### 🎯 Capítulo 5: Soluciones de IA multiagente
- [ ] **Revisión de la arquitectura minorista**: Componentes de aplicación faltantes identificados y planificación de su implementación y validación
- [ ] **Personalización de agentes**: Comportamientos de los agentes Customer e Inventory modificados
- [ ] **Escalado de la arquitectura**: Equilibrio de carga y escalado automático implementados
- [ ] **Supervisión de producción**: Supervisión y alertas exhaustivas configuradas
- [ ] **Ajuste del rendimiento**: Rendimiento del sistema multiagente optimizado

#### 🔍 Capítulo 6: Planificación y validación previa a la implementación
- [ ] **Análisis de capacidad**: Requisitos de recursos para las aplicaciones analizados
- [ ] **Optimización de SKU**: Niveles de servicio rentables seleccionados
- [ ] **Automatización de la validación**: Scripts de comprobación previa a la implementación implementados
- [ ] **Planificación de costos**: Estimaciones y presupuestos de costos de implementación creados
- [ ] **Evaluación de riesgos**: Riesgos de implementación identificados y mitigados

#### 🚨 Capítulo 7: Solución de problemas y depuración
- [ ] **Habilidades de diagnóstico**: Implementaciones intencionalmente defectuosas depuradas correctamente
- [ ] **Análisis de registros**: Azure Monitor y Application Insights utilizados eficazmente
- [ ] **Ajuste del rendimiento**: Aplicaciones de rendimiento lento optimizadas
- [ ] **Procedimientos de recuperación**: Copias de seguridad y recuperación ante desastres implementadas
- [ ] **Configuración de supervisión**: Supervisión y alertas proactivas creadas

#### 🏢 Capítulo 8: Patrones empresariales y de producción
- [ ] **Seguridad empresarial**: Patrones de seguridad exhaustivos implementados
- [ ] **Marco de gobernanza**: Azure Policy y administración de recursos configurados
- [ ] **Supervisión avanzada**: Paneles y alertas automatizadas creados
- [ ] **Integración de CI/CD**: Canalizaciones de implementación automatizadas creadas
- [ ] **Implementación de cumplimiento**: Requisitos de cumplimiento empresarial satisfechos

### Cronograma de aprendizaje e hitos

#### Semanas 1-2: Construcción de los fundamentos
- **Hito**: Primera aplicación de IA implementada mediante AZD
- **Validación**: Aplicación funcional accesible mediante una URL pública
- **Habilidades**: Flujos de trabajo básicos de AZD e integración de servicios de IA

#### Semanas 3-4: Dominio de la configuración
- **Hito**: Implementación en varios entornos con autenticación segura
- **Validación**: La misma aplicación implementada en desarrollo/ensayo/producción
- **Habilidades**: Administración de entornos e implementación de seguridad

#### Semanas 5-6: Conocimientos especializados en infraestructura
- **Hito**: Plantilla personalizada para una aplicación multiservicio compleja
- **Validación**: Plantilla reutilizable implementada por otro miembro del equipo
- **Habilidades**: Dominio de Bicep y automatización de infraestructura

#### Semanas 7-8: Implementación avanzada de IA
- **Hito**: Solución de IA multiagente lista para producción
- **Validación**: Sistema que gestiona cargas del mundo real con supervisión
- **Habilidades**: Orquestación multiagente y optimización del rendimiento

#### Semanas 9-10: Preparación para producción
- **Hito**: Implementación de nivel empresarial con cumplimiento integral
- **Validación**: Supera la revisión de seguridad y la auditoría de optimización de costos
- **Habilidades**: Gobernanza, supervisión e integración de CI/CD

### Evaluación y certificación

#### Métodos de validación de conocimientos
1. **Implementaciones prácticas**: Aplicaciones funcionales para cada capítulo
2. **Revisiones de código**: Evaluación de la calidad de plantillas y configuraciones
3. **Resolución de problemas**: Escenarios de diagnóstico y soluciones
4. **Enseñanza entre pares**: Explica conceptos a otros estudiantes
5. **Contribución a la comunidad**: Comparte plantillas o mejoras

#### Resultados del desarrollo profesional
- **Proyectos de portafolio**: Implementaciones de aprendizaje y ejercicios de arquitectura; la preparación para producción requiere una implementación y revisión independientes
- **Habilidades técnicas**: Experiencia en AZD y en implementaciones de IA según los estándares del sector
- **Capacidad para resolver problemas**: Diagnóstico y optimización independientes
- **Reconocimiento de la comunidad**: Participación activa en la comunidad de desarrolladores de Azure
- **Progreso profesional**: Habilidades directamente aplicables a puestos de nube e IA

#### Métricas de éxito
- **Tasa de éxito de las implementaciones**: >95% de implementaciones exitosas
- **Tiempo de diagnóstico**: <30 minutos para problemas comunes
- **Optimización del rendimiento**: Mejoras demostrables en costos y rendimiento
- **Revisión de seguridad**: Documenta los controles y las brechas restantes con respecto a los requisitos de tu organización; completar el curso no certifica el cumplimiento
- **Transferencia de conocimientos**: Capacidad para asesorar a otros desarrolladores

### Aprendizaje continuo y participación en la comunidad

#### Mantente al día
- **Actualizaciones de Azure**: Sigue las notas de la versión de Azure Developer CLI
- **Eventos de la comunidad**: Participa en eventos de Azure y de desarrolladores de IA
- **Documentación**: Contribuye a la documentación y los ejemplos de la comunidad
- **Ciclo de retroalimentación**: Envía comentarios sobre el contenido del curso y los servicios de Azure

#### Desarrollo profesional
- **Red profesional**: Conéctate con expertos en Azure e IA
- **Oportunidades para dar charlas**: Presenta lo aprendido en conferencias o encuentros
- **Contribución al código abierto**: Contribuye a las plantillas y herramientas de AZD
- **Mentoría**: Guía a otros desarrolladores en su proceso de aprendizaje de AZD

---

**Navegación por los capítulos:**
- **📚 Inicio del curso**: [AZD para principiantes](../README.md)
- **📖 Comienza a aprender**: [Capítulo 1: Fundamentos e inicio rápido](../README.md#-chapter-1-foundation--quick-start)
- **🎯 Seguimiento del progreso**: Haz un seguimiento de tu avance en el completo sistema de aprendizaje de 8 capítulos
- **🤝 Comunidad**: [Discord de Azure](https://discord.gg/microsoft-azure) para recibir ayuda y conversar

**Seguimiento del progreso de estudio**: Usa esta guía estructurada para dominar Azure Developer CLI mediante un aprendizaje progresivo y práctico, con resultados medibles y beneficios para el desarrollo profesional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->