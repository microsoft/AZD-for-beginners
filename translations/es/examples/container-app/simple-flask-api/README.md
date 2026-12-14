# API simple de Flask — Azure Container Apps

**Nivel:** Principiante · **Duración:** 30–45 minutos, incluida la configuración

Implementa una API CRUD de Python Flask con Azure Developer CLI (azd)&#46; Se incluyen el código fuente, Dockerfile,
Bicep y los parámetros de implementación&#46; Este es un **ejemplo de aprendizaje**, no
una API lista para producción&#46;

## Lo que aprenderás

- Crear y publicar un contenedor mediante azd&#46;
- Configurar la entrada y las sondas de actividad/y disponibilidad&#46;
- Verificar las respuestas CRUD e inspeccionar los registros de la aplicación&#46;
- Entender por qué los datos en memoria no son adecuados para aplicaciones duraderas&#46;

```mermaid
flowchart LR
    Client -->|HTTPS| API[Flask API — Container App]
    API --> Memory[Process-local item dictionary]
    API -->|stdout| Logs[Container Apps / Log Analytics]
```

**Importante:** los elementos se guardan en un solo proceso&#46; El valor predeterminado es **un único trabajador de Gunicorn,
0–1 réplicas**, para evitar intencionalmente datos incoherentes entre trabajadores/y réplicas&#46;
Los elementos se pierden al reiniciar, cambiar de revisión o escalar a cero&#46; Aumentar el número de réplicas
requiere almacenamiento persistente compartido&#46; La API no tiene autenticación ni autorización&#46;

## Requisitos previos

- [Versión estable actual de azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (versión validada al momento de la revisión, 2026&#45;12&#45;10&#58; 1&#46;40&#46;1).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) para la verificación&#46;
- Docker con su daemon en ejecución; es necesario para la compilación local de imágenes predeterminada&#46;
- Suscripción de Azure, permisos para crear recursos y asignar roles, y cuota regional de Container Apps&#46;
- Bash para los comandos siguientes (o PowerShell equivalente).
- Python 3&#46;15 para el desarrollo local opcional&#46;

```bash
azd version
az version
docker info
azd auth login
az login
```

Las herramientas de CLI tienen sesiones de inicio de sesión independientes&#46; Usa la misma suscripción en ambas&#46;

## Inicio rápido

Desde la raíz del repositorio&#58;

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
API_NAME=$(azd env get-value API_NAME)
curl --fail-with-body "${API_URL}/health"
```

Resultado esperado&#58; HTTP 200 y JSON con `"status":"healthy"`,
`"service":"simple-flask-api"`, y una marca de tiempo UTC actual&#46;
El aprovisionamiento y la compilación de la imagen suelen tardar varios minutos; los tiempos varían&#46;

El aprovisionamiento inicial usa una imagen pública hello&#45;world que escucha en el puerto 80&#46;
`azure.yaml` selecciona `infra/app/api.bicep` y su archivo de parámetros correspondiente para
la implementación del servicio, que cambia la imagen, la entrada y las sondas al puerto 8000&#46;
No elimines esos parámetros de implementación&#46;

Para la integración, las entradas principales de Bicep siguen siendo `environmentName`, `location`,
y los opcionales `apiImage`. `main.parameters.json` los asignan a `AZURE_ENV_NAME`,
`AZURE_LOCATION`, y `SERVICE_API_IMAGE_NAME` (con el valor alternativo de inicialización).
La implementación del servicio consume las salidas principales `AZURE_CONTAINER_ENVIRONMENT_ID`,
`AZURE_CONTAINER_REGISTRY_NAME`, y `AZURE_CONTAINER_REGISTRY_ENDPOINT`.
Usa `API_NAME`, `API_ENDPOINT`, y `AZURE_RESOURCE_GROUP` para la verificación&#46;
No hay nuevas credenciales ni parámetros de aprovisionamiento proporcionados por el usuario&#46;

## Verificar CRUD

Ejecuta lo siguiente en secuencia mientras la misma réplica siga activa&#58;

```bash
# Create: HTTP 201; note the returned id (1 for a fresh process).
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Item","description":"My first item"}'

# Read list: HTTP 200, total 1 in a fresh process.
curl --fail-with-body "${API_URL}/api/items"

# Replace 1 if your create response returned another id.
curl --fail-with-body "${API_URL}/api/items/1"
curl -i -X PUT "${API_URL}/api/items/1" \
  -H "Content-Type: application/json" -d '{"name":"Updated Item"}'
curl -i -X DELETE "${API_URL}/api/items/1"
curl -i "${API_URL}/api/items/1"
```

Correcto&#58; POST 201, lecturas/PUT 200, DELETE 204 sin cuerpo y, a continuación, el elemento inexistente devuelve 404&#46;
Un/JSON que no sea un objeto, un/nombre que no sea una cadena o una descripción que no sea una cadena
devuelve 400&#46; Las solicitudes no válidas no crean ni modifican elementos&#46;
Si un elemento desaparece entre solicitudes, comprueba si hubo un reinicio o un escalado a cero;
esta es una limitación intencional de los datos en memoria, no un problema de persistencia&#46;

| Punto de conexión | Métodos |
|---|---|
| `/` | GET — información del servicio |
| `/health` | GET — actividad/disponibilidad |
| `/api/items` | GET, POST |
| `/api/items/{id}` | GET, PUT, DELETE |

## Registros y configuración

```bash
az containerapp logs show --name "$API_NAME" --resource-group "$RG_NAME" --follow
```

Resultado esperado&#58; inicio de Gunicorn, registros de acceso a las solicitudes y mensajes de la aplicación&#46;
`azd monitor --logs` abre una vista en el portal; no transmite los registros a la terminal&#46;
Application Insights está aprovisionado, pero **este código de Flask no está instrumentado**;
usa Container Apps/y Log Analytics para los registros de stdout&#46;

Edita `infra/app/api.bicep` para CPU/y memoria, los límites de réplicas o las reglas de escalado; luego
ejecuta `azd up`&#46; Los valores predeterminados son 0,5 vCPU, 1 GiB, mínimo de 0 / y máximo de 1 réplica, con un
umbral HTTP de 50 solicitudes simultáneas&#46; El escalado a cero puede añadir latencia de arranque en frío&#46;

Las contraseñas de administrador del registro están deshabilitadas&#46; La aplicación extrae imágenes privadas mediante su
propia identidad administrada y una asignación `AcrPull` con alcance al registro&#46; Conserva la identidad
y la asignación de roles junto con el módulo de la aplicación al adaptar este ejemplo&#46;
Los nombres de entorno tienen un límite de 25 caracteres para que el nombre generado de la aplicación se ajuste al límite de
32 caracteres de Container Apps&#46;

Los valores arbitrarios `azd env set MAX_REPLICAS`, `API_KEY`, `LOG_LEVEL`, o
`SCALE_TO_ZERO_TIMEOUT` no están conectados a esta plantilla ni a la aplicación **&#42;&#42;no&#42;&#42;**.
Establecer un valor no lo convierte automáticamente en una variable de entorno en tiempo de ejecución&#46;
La imagen se enlaza explícitamente al puerto 8000; si cambias el puerto, actualiza juntos Dockerfile, la entrada de Bicep y las sondas&#46;
al mismo tiempo si cambias el puerto&#46;

## Archivos

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/app/container-apps.bicep       # Environment, registry, monitoring
infra/app/api.bicep                  # App, ingress, probes, scale settings
infra/app/api.parameters.json        # Image and resource values for azd deploy
src/app.py
src/Dockerfile
src/requirements.txt
```

## Desarrollo local

Desde el directorio de este ejemplo&#58;

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/requirements.txt
python -m unittest discover -s src -p 'test_app.py' -v
python src/app.py
```

En otra terminal, prueba `http://localhost:8000/health` y los puntos de conexión CRUD&#46;
O crea y ejecuta la imagen real&#58;

```bash
docker build -t flask-api:local ./src
docker run --rm -p 8000:8000 flask-api:local
```

Resultado esperado de las pruebas de origen&#58; cinco pruebas superadas&#46; Cubren CRUD, JSON malformado,
entradas no válidas sin modificaciones, estado de salud y rutas inexistentes&#46; La imagen se ejecuta como usuario
sin privilegios con un único trabajador de Gunicorn; no aumentes el número de trabajadores sin reemplazar
el diccionario local del proceso&#46; Consulta la [guía de versiones y pruebas HTTP](../README.md#versions-and-local-regression-checks)
para versiones fijadas, referencias oficiales, configuración de espejos y pruebas en contenedores reales&#46;

Para cambios solo de código después de la primera implementación, ejecuta `azd deploy api`.
Para cambios en Bicep, ejecuta `azd up` para volver a aprovisionar e implementar&#46;

## Ejercicios prácticos

### 1&#46; Validar el rechazo de entradas

**Punto de partida:** API implementada, `API_URL` arriba&#46;
**Objetivo:** verificar que la API rechace estructuras JSON no válidas y nombres faltantes&#46;

```bash
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '[]'
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '{"name":""}'
```

**Criterios de éxito / solución:** ambos devuelven 400 con un error JSON, no 500&#46;
**Problema común:** omitir el encabezado de tipo de contenido JSON&#46;

### 2&#46; Añadir un punto de conexión de versión de solo lectura

**Punto de partida:** `src/app.py`. **Objetivo:** ampliar y volver a implementar la API&#46;
Añade esto antes del bloque `if __name__ == '__main__':` &#58;

```python
@app.route('/version', methods=['GET'])
def version():
    return jsonify({'version': '1.0.0'})
```

Ejecuta `azd deploy api`, luego `curl --fail-with-body "${API_URL}/version"`.
**Criterios de éxito:** HTTP 200 y `{"version":"1.0.0"}`.
**Problema común:** colocar la ruta después de la llamada bloqueante `app.run()` al
probar con `python src/app.py`.

### Evaluación de conocimientos

¿Por qué un único trabajador no basta para tener datos duraderos? Porque incluso un solo proceso pierde
su diccionario al reiniciarse&#46; Una versión de producción necesita almacenamiento persistente compartido,
autenticación, autorización, migraciones, pruebas y supervisión operativa&#46;

## Costos y solución de problemas

Esto no garantiza una implementación de $costo cero&#58; el registro Basic y la ingesta de almacenamiento de registros/de
pueden generar cargos incluso cuando los recursos de cómputo de la aplicación están en cero&#46; Usa la
[calculadora de precios](https://azure.microsoft.com/pricing/calculator/) para tu región&#46;

- **Error al compilar con Docker:** confirma `docker info`, el acceso a la red y las dependencias&#46;
- **Aplicación en mal estado:** inspecciona los registros de consola/y del sistema, y verifica que el puerto de la imagen, la entrada
  y las sondas coincidan&#46; No se debe sondear un marcador de posición en el puerto de Flask&#46;
- **403/permisos:** confirma los permisos de suscripción y creación de recursos&#46;
- **Los elementos desaparecen:** el estado en memoria se restablece al reiniciar/o escalar a cero; añade una base de datos
  para un comportamiento duradero&#46;

## Limpieza y próximos pasos

```bash
azd down
```

Revisa la solicitud de eliminación y verifica que se elimine el grupo de recursos dedicado&#46;
No realices una limpieza destructiva en un grupo de recursos que contenga datos ajenos a este ejemplo&#46;

[Siguiente&#58; Aplicación de base de datos](../../../../../examples/database-app) · [Microservicios](../../../../../examples/container-app/microservices) ·
[Información general sobre contenedores](../README.md) · [Página principal del curso](../../../README.md) ·
[Informar de un problema](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->