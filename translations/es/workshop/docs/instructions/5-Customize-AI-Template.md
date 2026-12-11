# 5. Personalizar una plantilla

[!TIP]
> **AL FINAL DE ESTE MÓDULO PODRÁS:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Establecer una referencia

Usa el repositorio inicializado [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) de los módulos anteriores. Registra la revisión de la plantilla, la versión de AZD, el entorno seleccionado, la implementación del modelo y las preguntas de ejemplo que funcionan antes de cambiar nada.

El ejemplo implementa una aplicación de chat respaldada por un agente. **No** se convierte en un sistema minorista con dos agentes simplemente al establecer variables de entorno o guardar archivos de instrucciones adicionales. Los agentes adicionales, los controladores de herramientas, el enrutamiento, la autorización y el acceso a los datos requieren código de la aplicación.

Inspecciona las instrucciones y herramientas del agente implementado actualmente en Foundry. Prueba una pregunta objetiva, una pregunta de recuperación y una pregunta que los datos de ejemplo no puedan responder. Comprueba las citas con los documentos de origen reales en lugar de dar por sentado que una respuesta fluida es correcta.

## 5.2 Personalizar la recuperación de conocimiento

La plantilla admite la recuperación basada en archivos y la integración opcional con Azure AI Search. Sigue la [guía actual de AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) para configurar la indexación y las herramientas.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Habilitar el servicio es solo una parte de la recuperación. Antes de cargar tus propios datos:

1. Confirma que tienes permiso para usar los documentos y elimina la información confidencial.
2. Selecciona un modelo de incrustación compatible con tu región y establece su versión compatible, tipo de implementación y dimensiones del vector.
3. Crea y completa el índice mediante el proceso documentado del ejemplo.
4. Configura la herramienta de recuperación del agente para que use ese índice.
5. Prueba la recuperación, las citas, la autorización y el comportamiento cuando no existe ningún documento relevante.

No cambies de `text-embedding-3-small` a otro modelo de incrustación sin comprobar las dimensiones y reconstruir o volver a indexar los vectores según sea necesario. Un nombre como `retail-products` no es un catálogo implementado ni una política de control de acceso.

## 5.3 Seguimiento y supervisión

Sigue la [guía de observabilidad del ejemplo](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Asegúrate de que el recurso y la conexión necesarios de Application Insights ya existan; si cambias la configuración de la infraestructura, usa `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Envía una solicitud de prueba y, luego, inspecciona los registros de la aplicación de Container App y la vista de seguimiento del agente en Foundry. Comprueba la latencia, las llamadas a herramientas, los errores y la correlación entre la solicitud y el seguimiento. No des por sentado que la telemetría está conectada solo porque la implementación se haya completado correctamente.

Deja `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` deshabilitado, a menos que hayas revisado explícitamente el consentimiento, la eliminación de datos confidenciales, la retención y los controles de acceso. Los seguimientos pueden contener argumentos confidenciales de herramientas o contenido de documentos, incluso cuando los registros habituales de la aplicación parecen inofensivos.

## 5.4 Evaluación del agente

El punto de entrada de evaluación del ejemplo ahora es [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), no un directorio `evals/`. Desde la raíz del ejemplo, usa un entorno de Python que cumpla los requisitos documentados:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Antes de ejecutar las pruebas, completa los [requisitos previos de evaluación](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Las pruebas cargan la configuración del `.azure/<environment>/.env` seleccionado; confirma que esté seleccionado el entorno previsto. Entre las entradas importantes se incluyen:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, con el formato requerido por el ejemplo actual (la versión revisada usa `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, que se usa como implementación del modelo evaluador

Inspecciona las pruebas para entender la elección del evaluador, los umbrales, los roles necesarios y los costos del modelo. Una ejecución completada no es automáticamente una puerta de calidad superada; inspecciona las puntuaciones, los casos fallidos o con errores y los resultados vinculados en Foundry.

### Extensión independiente de evaluaciones de AZD

La prueba de Python anterior es un **flujo de trabajo específico del ejemplo**. La extensión opcional `azure.ai.evaluations` ofrece un flujo de trabajo diferente, con su propia configuración `evals/azure.eval.yaml`. Se instala por separado; no está incluida en el paquete `microsoft.foundry` 1.0 de disponibilidad general:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Para consultar la configuración completa de la extensión, ve a [flujos de trabajo de evaluación y migración](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Desde la versión beta.22 de la extensión agents, no uses los comandos `azd ai agent eval`, que se eliminaron. Instalar la extensión de evaluaciones no convierte las pruebas de Python del ejemplo ni crea automáticamente una configuración de evaluación.

Para realizar un **ejercicio independiente con agentes hospedados de GA**, usa una carpeta vacía fuera del ejemplo de este taller y sigue el [recorrido de Foundry de local a la nube](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Requiere AZD 1.37.0 o posterior, el paquete `microsoft.foundry`, Python 3.13 o posterior y una versión actual de uv. Inspeccionarás `azure.yaml`, realizarás pruebas locales con Agent Inspector, implementarás el código fuente para una compilación remota de Foundry y generarás y revisarás un conjunto de datos y una rúbrica antes de configurar `azd ai eval init --name quality`. No reemplaces las pruebas de este ejemplo ni supongas que instalar el paquete cambia su modelo de hospedaje.

## 5.5 Pruebas de equipo rojo de IA y evaluación continua

El ejemplo actual proporciona [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Completa sus requisitos previos y revisa el objetivo previsto y los costos antes de ejecutarlo:

```bash
pytest tests/test_red_teaming.py -s
```

Usa una implementación de prueba autorizada y datos sintéticos. Revisa los ataques y resultados generados; este análisis no demuestra que una aplicación sea segura ni que cumpla las normativas.

La [guía de observabilidad](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) también describe la evaluación continua configurada al iniciar el contenedor. Evalúa interacciones reales de usuarios, no tráfico de pruebas generado, y la compatibilidad con evaluadores varía según la región. Si no hay interacciones, no habrá entradas de evaluación. Verifica la versión instalada del ejemplo y la configuración del evaluador en lugar de suponer que todas las implementaciones tienen los mismos valores predeterminados.

La autenticación es independiente de la evaluación. Sigue la configuración de identidad y acceso documentada para el ejemplo. No hay ningún «método alternativo de autenticación básica» documentado en el que puedas confiar para proteger un punto de conexión público.

## 5.6 Ejercicio de diseño: personalización para el sector minorista

> [!WARNING]
> **Ejercicio de diseño, no una implementación completada**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Redacta un plan breve que aborde lo siguiente:

| Área | Decisión y evidencia que se debe recopilar |
|------|----------------------------------|
| Responsabilidades de los agentes | Empieza con un agente o justifica la separación en agentes Shopper y Loyalty y la lógica de enrutamiento |
| Datos | Define un conjunto de datos sintético de catálogo y recompensas, así como quién se responsabiliza de las actualizaciones |
| Herramientas | Implementa primero controladores de solo lectura; especifica la autorización y la validación para cualquier escritura |
| Modelos | Elige combinaciones disponibles de modelo, versión y SKU, y verifica la cuota; evita aprovisionar modelos que no se usarán |
| Recuperación | Define la indexación, las dimensiones de incrustación, las citas y los controles de acceso a nivel de documento |
| Evaluación | Añade casos de respuestas esperadas, preguntas sin respaldo, uso de herramientas y seguridad, con umbrales explícitos |
| Operaciones | Define la telemetría, los presupuestos de latencia y errores, los límites de costos y quién se responsabiliza de la limpieza |

Guardar `custom-agents/shopper-agent-instructions.md` no hace que el ejemplo lo cargue. Busca el código de la aplicación que crea o actualiza el agente, conecta allí las instrucciones revisadas y verifica la versión resultante del agente antes de probarla. Las instrucciones no pueden conceder acceso a datos o herramientas que no hayas implementado.

Aplica un cambio a la vez, vuelve a implementar los componentes afectados y repite las preguntas de referencia y las evaluaciones. Conserva una revisión funcional para compararla. Para inspirarte en la arquitectura, consulta el [plano para el sector minorista](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), que tampoco es una aplicación minorista completa.

> [!NOTE]
> **AL FINAL DE ESTE LABORATORIO DEBERÍAS TENER**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Continúa a [Desmontar la infraestructura](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->