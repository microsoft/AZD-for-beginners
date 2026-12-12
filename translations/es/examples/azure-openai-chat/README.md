# Chat de Azure OpenAI sin contraseña

Esta muestra intermedia crea una **cuenta dedicada de Microsoft Foundry, un proyecto
y una implementación de modelo**, y luego ejecuta una CLI de chat de Python en tu máquina. Utiliza
el inicio de sesión de Microsoft Entra y la API **Responses v1**. No se necesita ninguna clave de API, contraseña,
secreto de Key Vault ni aplicación de chat alojada.

El valor predeterminado es `gpt-6.1-sol`, versión `2026-09-29`, `GlobalStandard`, capacidad 10.
El catálogo de modelos de Azure indicaba que esta versión estaba disponible `GenerallyAvailable` en East US 2
el 10 de diciembre de 2026. La disponibilidad y las cuotas dependen de tu suscripción. Consulta
el catálogo actual y [la guía del ciclo de vida del modelo](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
antes de la implementación; no selecciones versiones obsoletas ni retiradas.

## Qué aprenderás

- Aprovisionar un proyecto de Foundry aislado y un modelo con azd/y Bicep.
- Conceder a la identidad con la sesión iniciada `Cognitive Services OpenAI User` acceso.
- Usar la actualización automática de tokens sin guardar credenciales en la aplicación.
- Conservar el historial de conversación localmente e interpretar el uso sin inventar costos.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Requisitos previos

Usa una versión estable actual de [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(versión comprobada: **1.40.2**), Azure CLI y Python **3.11+**. La cuenta que realiza la
implementación debe tener permiso para crear recursos de Foundry, implementaciones de modelos y
asignaciones de roles. Para la inferencia se usa la identidad con la sesión iniciada, no solo los permisos de
administración de recursos.

```bash
azd auth login
az login
azd version
az version
```

Selecciona la suscripción deseada en cada herramienta. No copies tokens ni datos de la cuenta
en el código fuente, las capturas de pantalla, los informes de incidencias ni las descripciones de PR.

## Aprovisionar y ejecutar

Desde la raíz del repositorio, inicializa el entorno de la muestra:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Revisa los cambios en los recursos y las asignaciones de roles antes de aceptarlos. No hay
servicios de aplicación en `azure.yaml`; `azd provision` crea la infraestructura.
El proyecto se llama `chat-learning` dentro de la cuenta recién creada.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Se espera que aparezcan el nombre del modelo y el límite de tokens, seguido de `You:`. Pide un
saludo breve. Una respuesta correcta incluye texto y un recuento de tokens distinto de cero.
El SDK usa `DefaultAzureCredential` y actualiza los tokens automáticamente.
La autenticación local con claves está deshabilitada en la cuenta.

Comandos: `stats`, `clear`y `quit`/`exit`. `clear` elimina el historial de conversación
pero conserva los totales de uso de la sesión. Las solicitudes establecen `store=False`; la aplicación
conserva el historial solo en memoria. Esto no garantiza que no haya registros ni retención por parte del servicio:
consulta las políticas de gestión de datos de tu servicio.

## Configuración y costos

| Variable de ejecución | Significado |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Punto de conexión HTTPS obligatorio del recurso, sin una ruta de API |
| `AZURE_OPENAI_MODEL` | Nombre de la implementación; valor predeterminado `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Presupuesto de salida, incluido el razonamiento; valor predeterminado 4096, intervalo 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Tarifa opcional en USD por cada 1.000 tokens de entrada |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Tarifa opcional en USD por cada 1.000 tokens de salida |

Establece **ambos** precios o ninguno. Si no se configuran, la CLI informa `not configured`,
un valor estimado, no un engañoso costo de cero dólares. Las tarifas nunca se deducen del nombre de una
implementación. Las estimaciones configuradas no tienen en cuenta los descuentos por entradas almacenadas en caché, la región de la SKU,/las diferencias
entre regiones, los reintentos ni los impuestos; verifica los [precios actuales](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Para seleccionar otro modelo actual, cambia `openAIModelName`, `openAIModelVersion`,
y `openAICapacity` en `infra/main.bicep`, comprueba el ciclo de vida en el catálogo, la/SKU,/la cuota y
vuelve a aprovisionar. Una variable de modelo en tiempo de ejecución solo selecciona una implementación existente.
La muestra omite deliberadamente la temperatura, que no es compatible con todos los modelos de
razonamiento. Utiliza `max_output_tokens` en lugar de la API heredada `max_tokens`.

## Verificación y solución de problemas

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Estas son pruebas de regresión simuladas, no una prueba de inferencia en la nube. Verifica la inferencia real
ejecutando la CLI después del aprovisionamiento. Para probar el contexto, pídele que recuerde
`cedar`y luego pregúntale qué palabra le diste. La redacción exacta de la respuesta varía según el modelo.

- **403:** comprueba el inquilino con la sesión iniciada y el `Cognitive Services OpenAI User` rol;
  las nuevas asignaciones de roles pueden tardar varios minutos en propagarse.
- **404:** comprueba el punto de conexión, el nombre de la implementación, el estado del modelo y el entorno seleccionado.
- **429:** espera y verifica la cuota regional. Los turnos fallidos no se incluyen en el historial local.
- **Respuesta incompleta:** aumenta el presupuesto de tokens de salida o inspecciona los filtros de contenido.
- **Conversación larga:** usa `clear`; la muestra no recorta el contexto.

Los puntos de conexión públicos están habilitados para el aprendizaje. Añade autenticación de aplicaciones, controles
de red, evaluación, supervisión y persistencia antes de crear un servicio alojado.
Este proyecto no implementa agentes, conmutación por error automática ni medidas de seguridad para producción.

## Limpieza

Desde el directorio de esta muestra, revisa los recursos exactos antes de confirmar:

```bash
azd down
```

**Migración:** las revisiones anteriores creaban una cuenta de OpenAI basada en claves de API y un Key
Vault. Esta revisión crea una topología de cuenta/y proyecto distinta, sin contraseña.
Usa un **entorno nuevo**, y luego revisa y elimina por separado cualquier entorno antiguo;
una redistribución incremental no elimina automáticamente el almacén de claves antiguo ni sus/secretos.

[API v1 y autenticación](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Índice de ejemplos](../README.md) · [Página principal del curso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->