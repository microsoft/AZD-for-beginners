# Ejemplos de implementación de aplicaciones contenedor con AZD

Este directorio contiene dos ejemplos de aprendizaje con código fuente, Dockerfiles,
infraestructura Bicep y `azure.yaml`. Ninguno está preparado para producción.

## Elija un ejemplo

| Ejemplo | Qué se implementa | Prerrequisito |
|---|---|---|
| [API Flask simple](../../../../examples/container-app/simple-flask-api) | API CRUD de Python única, elementos en memoria, sondas de estado, escalado HTTP | Conocimientos básicos de CLI y HTTP |
| [Microservicios de dos servicios](../../../../examples/container-app/microservices) | Pasarela Node.js, servicio interno de productos Python de solo lectura, telemetría y escalado | Completar primero el ejemplo de un solo servicio |

Permita de 30 a 60 minutos, incluyendo configuración y verificación. Los tiempos de aprovisionamiento en Azure varían.

## Prerrequisitos

- [CLI de Azure Developer](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) para comandos de verificación
- Docker con su demonio activo para construir estas imágenes de contenedor
- Una suscripción de Azure con permisos para crear recursos y cuota regional suficiente
- Bash para los ejemplos de shell, o comandos equivalentes de PowerShell

```bash
azd version
az version
docker info
azd auth login
az login
```

Las dos herramientas tienen sesiones de inicio de sesión independientes. Usa una versión estable actual de azd; la versión actual
validada en el momento de la revisión (2026-12-10) es la 1.40.1. Las afirmaciones sobre versiones mínimas anteriores no son una
garantía de compatibilidad.

## Inicio rápido

Desde la raíz del repositorio:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Esperado: HTTP 200 con `"status": "healthy"`. Siga el README de ejemplo para crear,
leer, actualizar y eliminar un ítem, y para inspeccionar registros.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

La provisión inicial usa una imagen pública hello-world en el puerto 80. Los archivos de parámetros Bicep
específicos del servicio permiten que `azd deploy` la reemplace con la imagen de la aplicación construida
y el puerto/probes correctos de la app (8000 para Flask/product, 8080 para el gateway).
Mantenga estos archivos con sus `azure.yaml` `module` configuraciones.

## Configuración: qué cambia qué

`azure.yaml` selecciona directorios de origen, lenguajes, hosts y módulos de despliegue.
La CPU/memoria del contenedor, ingress, probes, conteo de réplicas y reglas de escala se definen
en **Bicep**, no en propiedades arbitrarias del servicio `resources`, `scale`, o `regions`.

`azd env set SOME_VALUE ...` almacena un valor localmente. Solo cambia un recurso desplegado
cuando un parámetro, asignación de entorno, o hook consume explícitamente ese
valor. Estos ejemplos no consumen `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, o configuraciones canary personalizadas de valores del entorno azd.
Edite el Bicep relevante y ejecute `azd up` para reaprovisionar y desplegar.

No coloque el código fuente de la aplicación bajo `infra/`. `project` debe apuntar al directorio
fuente que contiene el Dockerfile y el manifiesto de dependencias.

## Monitorización y costos

- `azd monitor --logs` abre una vista del portal; no es un flujo de registros de terminal.
  Usa `az containerapp logs show --follow` con el nombre real del recurso.
- La API simple escribe los registros stdout recopilados mediante Container Apps/Log Analytics.
  El recurso de Application Insights aprovisionado no se instrumenta automáticamente.
- La puerta de enlace de microservicios usa el SDK de Application Insights para Node.js; el servicio de Python
  usa la distribución compatible de Microsoft OpenTelemetry para las solicitudes de Flask,
  las dependencias compatibles y los registros de la aplicación cuando se establece la cadena de conexión.
- El escalado a cero puede reducir los costos de cómputo, pero el registro y la ingesta de registros/y el almacenamiento
  pueden seguir generando costos. La configuración predeterminada de microservicios mantiene las réplicas en ejecución.
  Calcula una estimación según tu región y uso en la
  [calculadora de precios de Azure](https://azure.microsoft.com/pricing/calculator/).

## Patrones avanzados — implementaciones no incluidas

Estas son direcciones de diseño, no proyectos locales adicionales ni fragmentos para copiar y ejecutar:

- **Datos persistentes y autenticación:** reemplace los almacenes en memoria y agregue
  autenticación/autorización de Microsoft Entra ID antes de producción.
- **Blue-green/canary:** use el modo de múltiples revisiones de Container Apps, etiquetas de revisión,
  ponderaciones de tráfico, verificación de estado y procedimientos de reversión.
  No hay configuración `deploymentStrategy: canary` azd en estos ejemplos.
  Vea [gestión de revisiones](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multirregión:** cree entornos y aplicaciones separados en Bicep y diseñe
  enrutamiento global y coherencia de datos. Una lista de servicios `regions` no es un
  mecanismo de implementación azd.
- **Trabajadores en cola:** agregue código fuente de trabajador, dependencias, recursos de cola, una identidad
  administrada con roles de plano de datos y una regla de escalado autenticada. No copie
  una ruta `src/worker` vacía y espere un proyecto ejecutable.
- **Dapr:** aprovisione componentes, configure el sidecar, instale el SDK correspondiente
  e implemente el manejo de errores en estado/pub-sub.
- **Secretos:** use identidad administrada y asignaciones de roles cuando sea posible. Simplemente
  crear un Key Vault no concede acceso a las aplicaciones ni carga secretos.

## Versiones y comprobaciones de regresión locales

Las imágenes usan Node.js 26 LTS y Python 3.15. Microsoft OpenTelemetry 1.6.0
declara `Python >=3.10` sin un límite superior; sus clasificadores de PyPI actualmente
enumeran versiones hasta la 3.14, lo que no constituye una exclusión explícita de la 3.15.
Las dependencias están fijadas a versiones estables verificadas el 2026-12-10.

• **API de Python**: Flask 3.1.3, Werkzeug 3.1.9 y Gunicorn 27.0.1.
• **Pasarela**: Express 5.3.0, Axios 1.22.0 y Application Insights 3.17.1.
  `npm ci` usa el archivo de bloqueo incluido en el repositorio y con integridad verificada.
  Las anulaciones de compatibilidad conservan el exportador `1.0.0-beta.47` y la API de OpenTelemetry
  `1.9.1` para el árbol de dependencias de OpenTelemetry 2.x del SDK; el exportador `beta.48` incorpora una
  rama incompatible de la versión 3.x. La regresión real con el SDK habilitado protege este límite.
• **Telemetría de Python**: `microsoft-opentelemetry` 1.6.0 reemplaza al ya retirado
  `opencensus-ext-azure`. Su distribución estable incluye versiones preliminares upstream
  instrumentaciones de OpenTelemetry/exportadores; este es el conjunto de dependencias del paquete admitido
  y no una afirmación de que todos los paquetes transitivos sean GA.
• **Descargas de imágenes**: cada aplicación tiene su propia identidad administrada asignada por el usuario con
  ámbito restringido al registro `AcrPull`; las contraseñas de administrador del registro están deshabilitadas. El principal de implementación
  necesita permiso para crear asignaciones de roles, además de recursos.
  `LegacyRegistryPermissions` selecciona explícitamente el modo RBAC de ACR para `AcrPull`;
  cambiar a ABAC requiere roles de repositorio diferentes.

Sigue primero los comandos de prueba de origen de cada ejemplo. Después, desde la raíz del repositorio,
ejecuta las pruebas compartidas de humo HTTP contra **solo tus contenedores locales**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publica el puerto del producto 8000 como puerto del host 8001 para las comprobaciones directas del producto.
Las URL no definidas omiten esa prueba. Detén solo tu contenedor del producto y luego prueba el manejo de errores
con `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
y el mismo comando unittest (deja `PRODUCT_URL` sin definir). Reinícialo después.
Las pruebas cubren operaciones CRUD reales, productos de solo lectura, el reenvío de la puerta de enlace y errores 503 con datos sensibles depurados
No se requieren operaciones ni credenciales de Azure.

Referencias oficiales: [ciclo de vida de Python](https://devguide.python.org/versions/),
[versiones de Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Compatibilidad con la API y el tiempo de ejecución de Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[historial de versiones upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
y [recomendación de incorporación de Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Las compilaciones de Docker usan de forma predeterminada PyPI público/npm. Si tu entorno utiliza un
mirror anónimo aprobado, pasa `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` o
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Nunca incluyas credenciales en los argumentos de compilación
archivos de bloqueo, `.env` archivos, ni código fuente confirmado. Regenera el archivo de bloqueo de npm
con `npm install --package-lock-only --omit-lockfile-registry-resolved` para que
el feed específico del entorno/las URL de cuenta no se registren; los hashes de integridad se mantienen.

Las plantillas de Bicep usan API estables:
[Container Apps/entornos 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
y [grupos de recursos 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
La compilación local no demuestra que la implementación se haya realizado correctamente; los paquetes de tipos de Bicep más antiguos pueden
advertir que el esquema más reciente de Registry no está disponible.

### Instantánea de validación — 2026-12-10

La imagen de la puerta de enlace se compiló correctamente en el motor Docker ARM64 local
(Node.js 26.15.0). Ambas imágenes de Python se recompilaron y probaron con
`--platform linux/amd64`, ejecutando Python 3.15.3. Todas las imágenes se ejecutan con UID 1000. Se utilizó un espejo de paquetes anónimo aprobado
porque los protocolos de enlace TLS de la CDN de paquetes pública fallaron en el
entorno de prueba; no se deshabilitó ninguna comprobación de certificados ni se degradó ninguna versión.
`azd` establece AMD64 como arquitectura predeterminada para las compilaciones de imágenes de Container Apps; las pruebas de imágenes locales no son un
sustituto de la validación de la implementación y la ingesta de telemetría en Azure.

• **Pruebas de código fuente**: Flask 5/5, producto 6/6, gateway 8/8 aprobadas, incluido un
  tiempo de espera real de cinco segundos en cada ruta de producto del gateway. Ambas imágenes de Python superaron
  `python -m pip check`; el gateway `npm ls --omit=dev` no informó de problemas.
• **Pruebas rápidas de HTTP**: las tres suites se aprobaron contra los contenedores compilados en
  puertos de loopback asignados dinámicamente. Detener únicamente el contenedor de producto
  produjo respuestas 503 saneadas del gateway; al reiniciarlo, se restablecieron las respuestas 200.
  Las pruebas con el contenedor detenido y/reiniciado omitieron intencionalmente las dos suites no relacionadas.
  Estas comprobaciones de pila completa utilizaron inicialmente Python 3.14; tras actualizar a 3.15.3,
  ambas imágenes de Python superaron sus pruebas de código fuente, comprobaciones de dependencias y pruebas reales de
  CRUD HTTP de Gunicorn/solo lectura de nuevo en AMD64.
• **Inicio de la telemetría**: el exportador de consola de la distribución de Microsoft instalada
  emitió un intervalo real de solicitud de Flask sin conexión. No se probaron la exportación ni la ingesta de Azure.
  Las regresiones de telemetría habilitada de seguimiento reprodujeron la ausencia de
  intervalos SERVER antes de corregir el orden de importación del framework. Node también requirió un grafo de dependencias de OpenTelemetry limpio y
  compatible: sus versiones mixtas anteriores de la API
  dejaban un proveedor no-op pese a superar las pruebas solo HTTP. El archivo de bloqueo corregido
  se genera sin las advertencias anteriores de resolución de pares, y el SDK real
  ahora exporta solicitudes capturadas localmente/y spans de dependencias con un ID de traza compartido.
• **Infraestructura**: estos comandos ejecutados solo localmente compilaron ambas plantillas principales
  y sus módulos de servicio con Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

El compilador advirtió `BCP081` para Registry API 2026-11-01 (tipos aún no presentes en
ese paquete del compilador local) y anunció una versión más reciente de Bicep; no hubo herramientas globales
actualizadas. `git diff --check -- examples/container-app` se ejecutó correctamente. El repositorio
comprobador de enlaces sin conexión validó los tres README editados: 15 enlaces locales, cero
fallos (ejecutado en un contenedor desechable porque el host no tenía Markdown).
No hubo
operaciones de recursos de Azure, implementación en la nube, publicación de imágenes o verificación de telemetría en vivo
para estos ejemplos. Aprovisionamiento/despliegue y propagación de Azure RBAC
siguen siendo comprobaciones de integración independientes.

## Limpieza

Desde el directorio del ejemplo:

```bash
azd down
```

Revise los mensajes de eliminación y confirme que el grupo de recursos dedicado sea removido.
No use estos ejemplos como una base para producción sin diseño y pruebas adicionales.

[Índice de ejemplos](../README.md) · [Inicio del curso](../../README.md) ·
[Documentación de Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Reportar un problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->