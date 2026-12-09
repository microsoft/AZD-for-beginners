# 6. Desmantelar la infraestructura

> [!TIP]
> **AL FINAL DE ESTE MÓDULO PODRÁS:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Ejercicios adicionales

Antes de desmantelar el proyecto, dedica unos minutos a explorar libremente.

> [!NOTE]
> **Prueba estas propuestas de exploración**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Desaprovisionar la infraestructura

> [!WARNING]
> **Si también completaste el ejercicio de agente hospedado de GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Desmantelar la infraestructura es tan sencillo como:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Confirma el entorno seleccionado y revisa los recursos que se eliminarán. Esto elimina recursos de Azure y puede destruir datos. Mantén la solicitud de confirmación en este flujo de aprendizaje. Cuando termine, verás un resultado similar a:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Verifica la eliminación en el portal y comprueba si hay recursos fuera del ámbito de la implementación. Los informes de costos y las actualizaciones de cuotas pueden retrasarse. La configuración local de `.azure` permanece a menos que la elimines explícitamente.

1. `azd down --purge` también solicita la eliminación permanente de los recursos compatibles que se hayan eliminado de forma temporal. Úsalo solo si no necesitas recuperarlos y comprendes las políticas de retención y protección contra la purga. No garantiza la liberación inmediata de la cuota.

1. No vuelvas a implementar solo para verificar la limpieza. Una acción posterior e intencional de `azd up` puede volver a crear recursos utilizando las entradas locales restantes, y volverá a generar cargos. Las actualizaciones del modelo normalmente utilizan cambios de aprovisionamiento compatibles, no el desmantelamiento.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->