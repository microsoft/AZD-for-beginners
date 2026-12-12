# Andamiaje de Infraestructura Multi-Agente para Retail

**Ejemplo de arquitectura avanzada — no es una aplicación multi-agente funcional.**

[Inicio del curso](../../README.md) ·
[Capítulo 5](../../docs/chapter-05-multi-agent/README.md) ·
[Plano de arquitectura](../retail-scenario.md)

## Qué se despliega

Este directorio contiene una plantilla ARM, parámetros y un script de despliegue Bash.
No hay **fuente de `azure.yaml` o aplicación minorista**.

| Recurso | Estado real tras el aprovisionamiento |
|---|---|
| Cuenta principal de Azure OpenAI | `chat` implementación que usa `gpt-6.1-sol` versión `2026-09-29`, `GlobalStandard` |
| Cuenta secundaria de OpenAI (opcional) | `inventory` implementación, modelo `gpt-5.4-mini` versión `2026-03-17`, `GlobalStandard` |
| Cuenta de embeddings (opcional) | `embedding` implementación, `text-embedding-3-small` versión `1`, `GlobalStandard`; sin canalización de indexación |
| Cuenta de OpenAI para evaluación | `grader` implementación, modelo `gpt-6.1-sol` versión `2026-09-29`, `GlobalStandard`; sin evaluador |
| Azure AI Search | Servicio vacío; sin índice ni documentos |
| Almacenamiento | Vacío `documents` y `uploads` contenedores de blobs |
| Cosmos DB | Cuenta sin servidor, `chathistory` base de datos, `conversations` contenedor particionado por `/userId`, TTL de elementos de 30 días |
| Container Apps | El enrutador y el frontend se ejecutan `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` en el puerto 80 |
| Key Vault (opcional) | Almacén vacío con RBAC habilitado; **sin secretos ni asignaciones de roles** |
| Application Insights / Log Analytics (opcional) | Recursos y recopilación de registros del entorno; sin instrumentación de aplicaciones personalizada, alertas ni paneles |
| Document Intelligence | Cuenta S0; sin flujo de trabajo de procesamiento de documentos |

La búsqueda Legacy Bing Search v7 se retiró el 11 de agosto de 2025 y **no está provisionada**.
No se implementa ninguna integración de anclaje web de reemplazo.

**No incluido:** agentes de cliente/inventario, API del enrutador `/chat`, interfaz de chat frontend,
esquema de búsqueda o scripts de ingestión, Azure Container Registry, puntos finales privados,
identidades gestionadas, asignaciones RBAC, conmutación por error automática, Front Door, escáner de equipo rojo,
CLI de evaluación, autenticación o CI/CD.

Un mensaje de éxito de ARM solo confirma la provisión de recursos. No certifica
la funcionalidad de la aplicación, seguridad, disponibilidad ni preparación para producción.

## Prerrequisitos y costos

- Bash (Git Bash/WSL en Windows) y
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, disponible como `python3`, para la comprobación previa de solo lectura del ciclo de vida del modelo/SKU/cuota
  comprobación previa. Solo usa la biblioteca estándar de Python.
- Una suscripción con permisos para crear todos los recursos enumerados.
- Comprueba la disponibilidad de **cada modelo/versión/SKU en cada región seleccionada** y
  la cuota de tu suscripción. Los valores predeterminados son ejemplos, no garantías.
  Consulta [la disponibilidad de modelos](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Elige un grupo de recursos dedicado que puedas eliminar después de las pruebas.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Ubicaciones predeterminadas: principal `eastus2`, secundaria `westus3`, incrustaciones `francecentral`;
el evaluador usa la región principal de forma predeterminada, a menos que `graderLocation` se proporcione.
`--no-multi-region` omite las cuentas secundaria y de incrustaciones; no omite la
cuenta del evaluador.

La búsqueda se cobra mientras está aprovisionada incluso cuando está vacía. Réplicas mínimas del contenedor,
redundancia de almacenamiento, solicitudes/almacenamiento de Cosmos DB, tokens del modelo, llamadas de Document Intelligence
e ingestión/almacenamiento de registros pueden generar cargos. No existe un
total mensual fijo ni validado. Estime los SKUs exactos en la
[calculadora de precios de Azure](https://azure.microsoft.com/pricing/calculator/) y
configure un presupuesto antes de implementar.

### Modos de despliegue

Estos ajustes son tamaños de recursos, **no certificaciones de producción o SLA**:

| Modo | Unidades de capacidad para chat / mini / embedding / grader | Réplicas de router | Réplicas de frontend | Nivel de búsqueda | Almacenamiento |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | básico, 1 réplica | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | estándar, 1 réplica | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 réplicas | Standard_GRS |

Las unidades de capacidad del modelo son específicas para cada modelo/SKU; no las sumes como una garantía universal de TPM.
Premium no habilita aplicaciones de contenedores con redundancia zonal: eso requiere
un diseño de red adicional. La búsqueda básica soporta búsqueda vectorial, sujeta a
límites de servicio; no es inherentemente incompatible con vectores.

`GlobalStandard` el procesamiento no se limita a la región de la cuenta. Si tiene
requisitos de residencia de datos, seleccione una opción regional compatible/SKU de zona de datos y actualice
tanto la implementación como sus comprobaciones previas correspondientes antes de usarlo.

## 🚀 Despliegue rápido

Revisa primero `azuredeploy.json` y `azuredeploy.parameters.json`. Los comandos
a continuación **crean recursos facturables de Azure**; no son verificaciones offline.

Desde la raíz del repositorio:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

El script usa rutas relativas a su propio directorio, comprueba el inicio de sesión/herramientas/argumentos,
rechaza los modelos que no figuran como generalmente disponibles en su región/SKU, comprueba
la capacidad agregada del modelo frente a la cuota disponible, crea el grupo de recursos si
no existe, valida la implementación, aprovisiona y
muestra resultados no secretos. No `jq`, ni la carga de datos, ni la recuperación de secretos ni
la configuración de la aplicación posterior a la implementación se requiere o se realiza.

Usa `--subscription "$SUBSCRIPTION_ID"` para seleccionar una suscripción sin cambiar
los valores predeterminados compartidos de Azure CLI. Para una comprobación de modelo de solo lectura, ejecuta
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Ejecuta sus pruebas de regresión sin conexión con
`python3 -m unittest discover -s . -p "test_*.py"`.

Los valores predeterminados del script en la línea de comandos anulan los valores correspondientes en el
archivo de parámetros. Edite el archivo de parámetros para configuraciones como regiones secundarias/terciarias;
use el despliegue directo por CLI si necesita anulaciones arbitrarias de parámetros:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

La provisión puede tardar entre 15 y 45 minutos o más, y puede fallar por cuotas regionales o
restricciones en el ciclo de vida del modelo. No reintente ciegamente: primero lea la operación fallida.

## Opciones de configuración

| Parámetro | Valor predeterminado en la plantilla | Significado |
|---|---|---|
| `projectName` | Obligatorio (`retail` en el archivo de parámetros) | de 3 a 10 letras minúsculas/dígitos |
| `location` | Ubicación del grupo de recursos | Región principal (`eastus2` en el archivo de parámetros) |
| `secondaryLocation` | `westus3` | Región de la cuenta de modelo Mini |
| `tertiaryLocation` | `francecentral` | Región de la cuenta de embeddings |
| `graderLocation` | Región principal | Región de la cuenta del evaluador independiente |
| `environmentName` | `dev` | `dev`, `staging`, o `prod`; solo el nombre, no es una opción de refuerzo de seguridad |
| `deploymentMode` | `standard` | SKU/selección de capacidad |
| `enableMultiRegion` | `true` | Agregar cuentas secundarias y de embeddings |
| `enableMonitoring` | `true` | Agregar Insights/registro del espacio de trabajo y del entorno |
| `enableSecurity` | `true` | Crear solo un almacén vacío con RBAC habilitado |

Se eliminó el parámetro engañoso `openAiApiVersion`: una versión de API de plano de datos
no controla las versiones de recursos ARM ni las versiones de modelos. Los pares de nombre/versión de modelo
están en `variables.modelDeployments`; verifíquelos junto con el SKU de implementación.

## Verificar la provisión

Use el nombre de implementación de la salida del script o `az deployment group list`.
Para la implementación directa anterior:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Esperado: estado de implementación `Succeeded`. En caso de fallo, inspeccione los detalles del error de operación.
La salida de la lista de recursos por sí sola no es una verificación fiable del estado de provisión.

Pruebe el marcador de posición **root**, no un endpoint de agente inexistente:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Esperado: página HTTP 200 de hola mundo, **no una respuesta de chat**. Un error HTTP
no cuenta como verificación exitosa.

Para probar las cuatro implementaciones de modelos con **solo entradas sintéticas** (facturable),
usa el comprobador de humo sin contraseña. La identidad con la que hayas iniciado sesión necesita un rol de inferencia
como **Cognitive Services OpenAI User**, con ámbito limitado a las nuevas cuentas o
a su grupo dedicado. El permiso del plano de administración por sí solo no concede inferencia de modelos
La plantilla no asigna ese rol por ti.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Ejecuta esto desde este directorio de ejemplo después de una **multirregional** implementación. La
guía de inicio rápido de una sola región omite intencionalmente el inventario y los embeddings, así que no
puede superar esta comprobación de cuatro implementaciones. Configura `SUBSCRIPTION_ID` y `RG` de forma privada;
no confirmes sus valores ni la salida de la implementación.

Esperado: chat completado/inventario/comprobaciones del evaluador con uso positivo de tokens y
dos vectores de embedding finitos, distintos de cero y de 1,536 dimensiones. La comprobación del inventario usa
un producto ficticio y verifica su SKU. El verificador usa tokens de Entra de corta duración
en memoria, nunca recupera claves de API, rechaza las redirecciones y no
imprime endpoints, identificadores de recursos, texto del modelo ni valores de embedding.

Las solicitudes de Responses establecen `store: false`; esto no desactiva las políticas aplicables de Azure
Azure recibe las solicitudes de prueba sintéticas
solicitudes, y `GlobalStandard` el procesamiento puede realizarse fuera de la región de la cuenta.
Los tokens de razonamiento cuentan para el límite de salida; una respuesta incompleta es una
comprobación fallida, no una prueba satisfactoria que solo verifique HTTP. Estas son pruebas de humo de implementación,
no pruebas de la implementación de un agente, de la integración de inventario, de una canalización de recuperación
ni de la conmutación por error entre regiones.

## 🔧 Posdespliegue: Próximos pasos

Esto es una **lista de tareas de desarrollo**, no un ejercicio terminado:

1. Implementar agentes autenticados de cliente/inventario y el contrato del enrutador.
2. Implementar el frontend y validar su configuración.
3. Crear y poblar un índice de búsqueda con una dimensión/perfil que coincida con su
   modelo de incrustación, y gestionar los fallos y actualizaciones de documentos.
4. Crear un registro y configurar la identidad/permisos para la extracción de imágenes.
5. Construir y enviar imágenes reales. Cambiar los puertos de entrada y sondas de Container App
   para que coincidan con esas imágenes antes de probar; el puerto 80 aquí pertenece a los marcadores de posición.
6. Configurar secretos o identidades administradas y roles de plano de datos con alcance. No
   haga referencia a nombres de secretos imaginarios: esta plantilla no crea secretos de aplicación.
7. Instrumentar aplicaciones, configurar alertas, probar fallo/recuperación y evaluar
   resultados con verdad representativa y revisión humana.

Consulte el [plano de arquitectura](../retail-scenario.md) para los límites de diseño.

## Solución de problemas y límites de seguridad

- **Modelo no disponible:** actualizar el modelo/versión/SKU y región conjuntamente. El script
  se detiene antes de crear recursos si no se pueden confirmar el ciclo de vida, el SKU o la cuota.
  Los comandos directos `az deployment` omiten la comprobación previa del modelo del script.
- **Capacidad regional de Search:** `InsufficientResourcesAvailable` puede producirse incluso
  después de que la validación de ARM se complete correctamente. Examine la operación de implementación fallida; las comprobaciones del modelo
  y de cuota no reservan capacidad de Search. Use una región aprobada y compatible
  o vuelva a intentarlo solo después de que cambie la capacidad, y elimine los recursos de prueba parciales.
- **Supervisión deshabilitada:** el destino de registros del entorno es `none`, no una
  configuración de Log Analytics vacía no válida.
- **Solo marcadores de posición:** `/chat`, la evaluación del agente y la ingesta de archivos no existen.
- **Red/identidad:** los puntos de conexión públicos y la autenticación local están habilitados.
  El mero hecho de habilitar RBAC de Key Vault no crea asignaciones de roles ni identidades.
- **Producción:** añada autenticación, identidades con ámbito limitado y administración de secretos,
  red privada cuando corresponda, diseño de disponibilidad y pruebas operativas.
  Las cuentas de modelo multirregión por sí solas no proporcionan conmutación por error.

## Limpieza

No hay un proyecto AZD aquí; `azd down` no es el comando de limpieza.
Después de verificar que el grupo solo contiene sus recursos de aprendizaje:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Esperado después de que termine la eliminación: `false`. Los recursos eliminados suavemente de Key Vault y Cognitive Services
pueden conservar nombres; la purga requiere permisos adecuados.
Verifique Cost Management para cargos de uso retrasados.

[Reportar un problema](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->