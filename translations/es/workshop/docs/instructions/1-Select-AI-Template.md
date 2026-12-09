# 1. Selecciona una plantilla

> [!TIP]
> **Al final de este módulo, podrás:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Una analogía con la construcción

Crear desde cero una aplicación de IA moderna y lista para la empresa puede ser abrumador. Es un poco como construir tu nueva casa por tu cuenta, ladrillo a ladrillo. ¡Sí, se puede hacer! Pero no es la forma más eficaz de obtener el resultado final deseado.

En cambio, a menudo empezamos con un _plano de diseño_ existente y trabajamos con un arquitecto para personalizarlo según nuestros requisitos personales. Y ese es exactamente el enfoque que debemos adoptar al crear aplicaciones inteligentes. Primero, busca una arquitectura de diseño que se adapte a tu ámbito del problema. Luego, trabaja con un arquitecto de soluciones para personalizar y desarrollar la solución para tu escenario específico.

Pero ¿dónde podemos encontrar estos planos de diseño? ¿Y cómo encontramos a un arquitecto que esté dispuesto a enseñarnos a personalizar e implementar estos planos por nuestra cuenta? En este taller, respondemos a esas preguntas presentándote tres tecnologías:

1. [Azure Developer CLI](https://aka.ms/azd) - una herramienta de código abierto que acelera el recorrido del desarrollador desde el desarrollo local (compilar) hasta la implementación en la nube (publicar).
1. [Plantillas de Microsoft Foundry](https://ai.azure.com/templates) - repositorios estandarizados de código abierto que contienen código de ejemplo, infraestructura y archivos de configuración para implementar una arquitectura de solución de IA.
1. [Modo de agente de GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - un agente de programación fundamentado en el conocimiento de Azure, que puede guiarnos para navegar por el código base y realizar cambios mediante lenguaje natural.

Con estas herramientas a mano, ahora podemos _descubrir_ la plantilla adecuada, _implementarla_ para validar que funciona y _personalizarla_ para adaptarla a nuestros escenarios específicos. Profundicemos y aprendamos cómo funcionan.


---

## 2. Azure Developer CLI

[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (o `azd`) es una herramienta de línea de comandos de código abierto que puede acelerar tu recorrido del código a la nube con un conjunto de comandos fáciles de usar para desarrolladores que funcionan de manera coherente en tu IDE (desarrollo) y en tus entornos de CI/CD (operaciones de desarrollo).

Con `azd`, tu recorrido de implementación puede ser así de sencillo:

- `azd init` - Inicializa un nuevo proyecto de IA a partir de una plantilla AZD existente.
- `azd up` - Aprovisiona la infraestructura e implementa tu aplicación en un solo paso.
- `azd monitor` - Obtén supervisión y diagnósticos en tiempo real para tu aplicación implementada.
- `azd pipeline config` - Configura canalizaciones de CI/CD para automatizar la implementación en Azure.

**🎯 | EJERCICIO**: <br/> Explora ahora la herramienta de línea de comandos `azd` en tu entorno actual del taller. Puede ser GitHub Codespaces, un contenedor de desarrollo o un clon local con los requisitos previos instalados. Empieza escribiendo este comando para ver qué puede hacer la herramienta:

```bash title="" linenums="0"
azd help
```

![Flujo](../../../../../translated_images/es/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. La plantilla AZD

Para que `azd` pueda lograrlo, debe conocer la infraestructura que se aprovisionará, los ajustes de configuración que se aplicarán y la aplicación que se implementará. Aquí es donde entran en juego las [plantillas AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp).

Las plantillas AZD son repositorios de código abierto que combinan código de ejemplo con archivos de infraestructura y configuración necesarios para implementar la arquitectura de la solución.
Al usar un enfoque de _Infraestructura como código_ (IaC), permiten controlar las versiones de las definiciones de recursos y los ajustes de configuración de las plantillas (igual que el código fuente de la aplicación), creando flujos de trabajo reutilizables y coherentes para los usuarios de ese proyecto.

Al crear o reutilizar una plantilla AZD para _tu_ escenario, ten en cuenta estas preguntas:

1. ¿Qué estás creando? → ¿Hay una plantilla con código inicial para ese escenario?
1. ¿Cómo está diseñada tu solución? → ¿Hay una plantilla con los recursos necesarios?
1. ¿Cómo se implementa tu solución? → ¡Piensa en `azd deploy` con enlaces de preprocesamiento y posprocesamiento!
1. ¿Cómo puedes optimizarla aún más? → ¡Piensa en supervisión integrada y canalizaciones de automatización!

**🎯 | EJERCICIO**: <br/>
Visita la galería [Awesome AZD](https://azure.github.io/awesome-azd/) y usa los filtros para explorar las más de 250 plantillas disponibles actualmente. Comprueba si puedes encontrar una que se ajuste a los requisitos de _tu_ escenario.

![Código](../../../../../translated_images/es/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Plantillas de aplicaciones de IA

Para las aplicaciones con tecnología de IA, Microsoft ofrece plantillas especializadas con **Microsoft Foundry** y **Foundry Agents**. Estas plantillas aceleran tu camino hacia la creación de aplicaciones inteligentes listas para producción.

### Plantillas de Microsoft Foundry y Foundry Agents

Selecciona una plantilla a continuación para implementarla. Cada plantilla está disponible en [Awesome AZD](https://azure.github.io/awesome-azd/) y se puede inicializar con un solo comando.

| Plantilla | Descripción | Comando de implementación |
|----------|-------------|----------------|
| **[Chat de IA con RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Aplicación de chat con búsqueda como fundamento | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Comenzar con agentes de IA](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Aplicación de chat respaldada por agentes; se usa en todo este taller | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Comenzar con el chat de IA](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Aplicación de chat de IA inicial | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

Estas plantillas son alternativas: inicializa **una** plantilla en su propio directorio vacío. El `.` final selecciona ese directorio; si se omite en las versiones actuales de AZD, se crea un subdirectorio con el nombre de la plantilla. La inicialización descarga un proyecto; `azd up` realiza la implementación facturable después de que revises los requisitos previos, los recursos, la compatibilidad de la región y la cuota.

### Inicio rápido

1. **Explora las plantillas**: Visita [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) y filtra por `AI`, `Agents` o `Microsoft Foundry`
2. **Selecciona tu plantilla**: Elige una que coincida con tu caso de uso
3. **Inicializa**: Ejecuta el comando `azd init` para la plantilla que elegiste
4. **Implementa**: Ejecuta `azd up` para aprovisionar e implementar

**🎯 | EJERCICIO**: <br/>
Selecciona una de las plantillas anteriores según tu escenario:

- **¿Vas a continuar este taller?** → Elige **Comenzar con agentes de IA**
- **¿Vas a crear un chat basado en búsquedas?** → Explora **Chat de IA con RAG** por separado
- **¿Necesitas otra arquitectura?** → Busca en la galería y verifica el repositorio real, el estado de implementación y los requisitos previos

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Explora más plantillas**
> La [galería Awesome AZD](https://azure.github.io/awesome-azd/) contiene más de 250 plantillas. Usa los filtros para encontrar plantillas que coincidan con tus requisitos específicos de lenguaje, marco de trabajo y servicios de Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->