# Microservicios de dos servicios — Azure Container Apps

**Nivel:** Intermedio · **Tiempo:** 45–60 minutos incluyendo la configuración

Esta muestra de aprendizaje implementa un **API Gateway en Node.js** y un **Servicio de Producto
en Python de solo lectura**. Se incluyen el código fuente, Dockerfiles, Bicep y la configuración azd.
No es un sistema preparado para producción.

## Qué aprenderás

- Desplegar dos servicios de forma independiente.
- Usar un FQDN interno para el backend sobre HTTPS.
- Verificar respuestas de éxito, no encontrado y servicio no disponible.
- Entender la telemetría y los límites de escalado independientes.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

El catálogo de productos contiene cinco productos fijos en memoria. No hay **manejadores POST,
PUT, o DELETE**, base de datos, Service Bus, servicio de pedidos/usuarios/notificaciones,
código C# o Go. Esas son ideas para desarrollos futuros, no características incluidas.
El gateway no autentica usuarios; el ingreso interno no es un reemplazo
para la autorización de la aplicación.

## Requisitos previos

Completa la [única API de Flask](../../../../../examples/container-app/simple-flask-api) primero.
Instala una versión estable actual de azd (versión validada el 2026-12-10: 1.40.1), Azure CLI,
y Docker con el daemon en ejecución. Necesitas una suscripción de Azure y permisos sobre recursos
creación y asignación de roles, además de cuota regional de Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Usa la misma suscripción en ambas herramientas CLI. Los comandos a continuación usan Bash.

## Desplegar y verificar

Desde la raíz del repositorio:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Éxito:** health 200; lista 200 con **cinco** productos; producto 1 es una Laptop
con precio 999.99 y stock 50; producto desconocido devuelve 404.
Las descripciones están incluidas en las respuestas; las marcas de tiempo varían.

La provisión inicial usa imágenes públicas hello-world en el puerto 80 para que no intente
descargar imágenes inexistentes de un registro vacío. Los módulos Bicep específicos del servicio
y los archivos de parámetros las reemplazan con imágenes construidas y puertos/probes de la aplicación durante
`azd deploy`. Los parámetros principales mantienen los nombres de imagen publicados para la provisión posterior.

Para la integración, las entradas principales siguen siendo `environmentName`, `location`,
`apiGatewayImage`, y `productServiceImage`. Los valores de imagen se asignan a
`SERVICE_API_GATEWAY_IMAGE_NAME` y `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Los parámetros del servicio consumen `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, y `PRODUCT_SERVICE_HOST` salidas. El punto de conexión del registro
es `AZURE_CONTAINER_REGISTRY_ENDPOINT`; el punto de conexión público de verificación es
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` es una URL HTTPS interna.
No hay credenciales ni parámetros de aprovisionamiento nuevos proporcionados por el usuario.

## Servicios y red

| Servicio | Endpoints expuestos | Recursos predeterminados |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 réplicas |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 réplicas |

El ingreso del producto tiene `external: false` y `allowInsecure: false`. Bicep inyecta
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` en el gateway. HTTP haría
redireccionamiento; HTTPS coincide con el ingreso configurado. Un nombre DNS corto debe coincidir con el
**nombre real de la Container App**, no con la clave lógica del servicio `product-service`.
No intentes llamar directamente a la URL interna desde tu laptop.

Los ID de producto no encontrados
se propagan como 404; los fallos de transporte/otros fallos del backend devuelven 503. El gateway
`/health` solo comprueba el gateway, no la disponibilidad del backend.
Las respuestas no exponen las direcciones del backend ni los detalles de las excepciones. El JSON mal formado
devuelve 400, un cuerpo JSON demasiado grande devuelve 413 y las rutas desconocidas devuelven 404 en formato JSON.

## Archivos y configuración

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

La escala, CPU/memoria, puertos y probes se configuran en `infra/app/*.bicep`. Cambia esos
archivos y ejecuta `azd up` para aplicar la infraestructura y redeplegar. No hay
un parámetro `GATEWAY_MAX_REPLICAS` para variables de entorno en este ejemplo.

Para cambios solo de código:

```bash
azd deploy product-service
azd deploy api-gateway
```

La imagen de Node usa Node 26 LTS; la imagen de Python usa Python 3.15, que cumple el requisito de
Microsoft OpenTelemetry 1.6.0 `Python >=3.10` requisito.
`0.0.0.0`. Las sondas de Ingress usan el puerto 8080/sondas usan el puerto 8080 (puerta de enlace) y 8000 (producto), respectivamente.
Las extracciones privadas de imágenes usan identidades administradas independientes con ámbito del registro `AcrPull`,
no contraseñas de administrador del registro. La cuenta de administrador del registro está deshabilitada.

Para las pruebas de regresión del código fuente, usa Python 3.15 y Node.js 26.12.1 o una versión posterior de la serie 26.x en local:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Se espera que pasen seis pruebas del producto y ocho resultados de pruebas de Node. Las pruebas de la pasarela
ponen a prueba un backend local, incluidos los tiempos de espera agotados, las desconexiones, los errores 500 del backend,
los errores 404, los ID no válidos, el JSON malformado y las entradas demasiado grandes. No necesitan credenciales de Azure.
Las regresiones con la telemetría habilitada también prueban los SDK reales en procesos nuevos, capturando
spans localmente en lugar de enviarlos a Azure.
Consulta la [guía de versiones y pruebas HTTP](../README.md#versions-and-local-regression-checks)
para conocer las versiones estables exactas, las fuentes oficiales y los argumentos opcionales de compilación para el mirror de paquetes.

## Desarrollo local con Docker

Ejecuta desde este directorio de ejemplo. Usa una red definida por el usuario, **no `localhost`
desde un contenedor para alcanzar al otro**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Esperado: cinco productos. HTTP se usa solo para esta red local de Docker.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitoreo

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` abre una vista del portal; no transmite registros de terminal.
El SDK de Node debe iniciarse **antes de cargar Express y Axios**. Application
Insights 3.17.1 admite el entorno de ejecución probado de Node.js 26.15.0 (su rango de versiones del motor de Node 26
es `^26.12.1`). Las anulaciones de npm mantienen deliberadamente su exportador en
`1.0.0-beta.47`, en consonancia con la dependencia de Azure Monitor 1.21.0, y la API de OpenTelemetry
en `1.9.1`, dentro del rango de pares del SDK 2.x. El exportador `beta.48` introduce dependencias del SDK 3.x
; permitir ambas generaciones de API en este grafo provocó errores de registro
y un proveedor de trazas que no hacía nada. Mantén estas restricciones de compatibilidad hasta que
una actualización del SDK supere la prueba de regresión de telemetría habilitada.
La anulación de la instrumentación HTTP fija `@opentelemetry/instrumentation-http` a
`0.222.0` para corregir [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Esta versión redacta los parámetros de consulta sensibles conocidos, como las credenciales de URL firmadas, de los intervalos de solicitudes entrantes.
La prueba de regresión de telemetría comprueba esta
redacción y conserva los parámetros de consulta no sensibles.

El SDK de Node recopila las solicitudes de la puerta de enlace/y las dependencias. Python usa la distribución compatible
`microsoft-opentelemetry` la distribución, no OpenCensus, ya obsoleto. Antes de crear Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
configura la instrumentación automática de solicitudes de Flask, la instrumentación de dependencias compatibles
y los registros de la aplicación. Importa `Flask` **después** de esa llamada: el
instrumentador sustituye `flask.Flask`, por lo que una llamada anterior `from flask import Flask`
mantiene una clase sin instrumentar aunque funcionen el registro y las dependencias HTTP.
La distribución lee
`APPLICATIONINSIGHTS_CONNECTION_STRING` del entorno, inyectado como un
secreto de Container Apps mediante Bicep. No se inicia ningún exportador de telemetría cuando ese valor
está ausente, por lo que las pruebas locales funcionan sin conexión. La instrumentación de Node y Python debería
propagar el contexto de traza estándar; la ingesta en Azure y la correlación entre servicios
aún requieren verificación en la implementación.

Los spans HTTP SERVER entrantes deberían rellenar `requests`; los HTTP CLIENT salientes
los spans rellenan `dependencies`. Python `logger.info` los mensajes rellenan `traces`,
no `requests`, incluso cuando su texto dice “Request”. Gateway `console.log`
los mensajes siguen siendo registros de stdout; la telemetría de consola no está habilitada. El muestreo y
el retraso de ingesta hacen que estas tablas no necesariamente tengan el mismo número de filas.
Un entorno de ejecución no configurado `OTEL_SERVICE_NAME` genera un rol alternativo como
`unknown_service:python3.15`; esto por sí solo no significa que el rastreo de solicitudes esté fallando.
Esa variable del entorno de ejecución no se inyecta actualmente mediante Bicep ni se asigna desde azd env.

En Application Insights Logs, genera solicitudes e inspecciona:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Para mensajes de la aplicación Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Permite el retraso de ingestión y muestreo; no esperes un conteo exacto de solicitudes ni
una latencia garantizada. No se configuran alertas o paneles personalizados.

## Ejercicios Prácticos

### Ejercicio 1: Modificar el catálogo

**Punto de partida:** `src/product-service/main.py`.
**Meta:** verificar despliegue independiente del servicio.
Cambia en el stock de Laptop de 50 a 49 en la lista fija `products`, ejecuta
`azd deploy product-service`, luego solicita `${GATEWAY_URL}/api/products/1`.

**Criterios de éxito / solución:** HTTP 200 con `"stock":49`. Restaura 50 y redepliega.
**Problema común:** editar el gateway en lugar del servicio que posee el catálogo.
Esto cambia datos fuente, no una base de datos persistente de inventario.

### Ejercicio 2: Verificar configuración de réplicas

**Punto de partida:** `infra/app/product-service.bicep`.
**Meta:** observar un cambio en la infraestructura sin suposiciones sobre autoescalado.
Cambia `minReplicas: 1` a `minReplicas: 2`, ejecuta `azd up`, luego:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Criterios de éxito:** el mínimo configurado es 2 y el máximo sigue siendo 10.
Restaura el mínimo 1 y ejecuta `azd up`.
**Problema común:** `azd deploy` solo no aplica cambios a infraestructuras compartidas no relacionadas.
No configures `maxReplicas` a cero como simulación de fallo.
Esto verifica la configuración, no es una prueba de carga ni un conteo garantizado instantáneo de réplicas.

### Ejercicio 3: Probar manejo de servicio no disponible localmente

**Punto de partida:** ambos contenedores Docker locales arriba están en ejecución.
**Meta:** distinguir fallo de backend de producto faltante.
Detén solo el contenedor del producto:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Criterios de éxito:** mientras está detenido, el gateway devuelve 503 con
`"error":"Product service unavailable"`; después de reiniciar, la lista devuelve 200.
Reintentar tras breve retraso de inicio si es necesario.
**Problema común:** detener el gateway prueba un fallo distinto (sin respuesta HTTP).

## Costos y brechas en producción

Las réplicas mínimas predeterminadas mantienen la computación en marcha. También se generan
cargos por registro y monitoreo. No hay un total fijo validado de $50/mes: estima CPU/memoria regional,
horas de réplicas, solicitudes, registro y retención de logs en la
[calculadora de precios de Azure](https://azure.microsoft.com/pricing/calculator/).
Elimina recursos de aprendizaje de inmediato.

El trabajo de producción incluye autenticación/autorización, identidades administradas con alcance limitado,
datos persistentes, validación de entradas/y respuestas, verificación de la observabilidad,
de carga y/de fallos, CI/CD, alertas y procedimientos de recuperación. Añadir un servicio de pedidos,
una cola o una base de datos es una tarea de implementación independiente, no un ejercicio terminado
ni una función que ya esté disponible aquí.

## Solución de problemas y limpieza

- **Imagen no encontrada durante el primer aprovisionamiento:** el proceso de bootstrap debe usar la imagen pública;
  verifique los valores predeterminados del parámetro de imagen principal y las asignaciones del módulo de implementación.
- **Productos 503:** revise los registros del producto, la revisión de la imagen y la URL HTTPS interna inyectada.
- **Ruta inesperada 404:** la API del producto es de solo lectura; verifique la ruta, no un controlador CRUD inexistente.
- **Sin telemetría:** inspeccione las cadenas de conexión en tiempo de ejecución sin exponerlas y
  permita un retraso en la ingesta. Confirme que la variable de entorno de la cadena de conexión está
  presente antes del inicio; las ejecuciones locales dejan la telemetría deshabilitada intencionalmente.
  con
  con `npm ci`; las generaciones mixtas de la API de OpenTelemetry pueden deshabilitar silenciosamente el
  proveedor de Node. Los registros de trazas por sí solos no demuestran que esté instrumentado el manejo de solicitudes de Flask.

Desde este directorio ejemplo:

```bash
azd down
```

Revisa las solicitudes de eliminación y verifica que se elimine el grupo de recursos dedicado.

[Anterior: Flask API](../../../../../examples/container-app/simple-flask-api) · [Siguiente: aplicación de base de datos](../../../../../examples/database-app) ·
[Desarrollo AI](../../../docs/chapter-02-ai-development/README.md) ·
[Inicio del curso](../../../README.md) · [Reportar un problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->