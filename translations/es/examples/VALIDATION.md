# Registro de validación de muestra

Fecha de revisión: **10 de diciembre de 2026**. Este registro distingue las aplicaciones locales ejecutables
de los esqueletos de infraestructura, los fragmentos ilustrativos de lecciones y los
proyectos externos. Una compilación correcta o una prueba simulada no demuestra que se haya implementado.

## Plan y línea base de lanzamiento

1. Comprueba los metadatos de lanzamiento público y los ciclos de vida/compatibles del modelo de ejecución.
2. Actualiza las cuatro aplicaciones locales y la infraestructura de retail donde sea necesario.
3. Ejecuta pruebas específicas de las aplicaciones, compilaciones de contenedores, validación de infraestructura,
   comprobaciones de enlaces en inglés y la compilación estricta del taller.
4. Realiza pruebas aisladas de Azure cuando lo permitan la autenticación, la cuota regional y el acceso
   a la red; documenta explícitamente los bloqueos.
5. Revisa el diff para detectar credenciales antes de enviar la solicitud de incorporación de cambios.

La versión estable actual de azd es
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
El contenedor de desarrollo fija esta versión principal de la CLI; la `azd:0` etiqueta de características es una
versión independiente. La versión principal mínima del paquete Foundry **1.37.0**, sigue siendo
un mínimo, no una afirmación de que sea la versión más reciente.

La versión 1.40.2 conserva las comillas, las barras invertidas y los saltos de línea durante la sustitución de entorno de Bicep/y Terraform
Vuelve a ejecutar `azd pipeline config` para las canalizaciones existentes
y revisa el manejo de variables regenerado. La compatibilidad con el proveedor de extensiones en
`azd infra generate` está en **versión preliminar**, y no es un requisito para estos ejemplos.

| Dependencia | Versión actual comprobada | Fuente original |
|---|---|---|
| Python | 3.15.3 en las imágenes de aplicaciones probadas | [Descargas de Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Versiones de Node.js](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Distribución de Microsoft OpenTelemetry | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Los metadatos del registro no demuestran que la instalación se haya realizado. La primera instalación de dependencias utilizó
un índice al que le faltaban versiones recientes de OpenAI. PyPI público incluía la versión 3.66.0, pero su archivo wheel
falló al descargar los metadatos/debido a un error de negociación TLS desde el host de validación.
La misma etiqueta de lanzamiento oficial de GitHub **3.66.0** se instaló correctamente y superó las pruebas de
`pip check`, seis regresiones simuladas y la inferencia en vivo. No se desactivó ninguna comprobación de certificados
. La ruta de instalación estándar de PyPI sigue dependiendo del acceso de tu red
a la CDN de paquetes.

## Matriz de aplicaciones e infraestructura

| Ejemplo | Alcance | Estado de validación |
|---|---|---|
| [API de Flask](../../../examples/container-app/simple-flask-api) | Aplicación CRUD en memoria | Imagen Python 3.15 AMD64, regresiones CRUD específicas, CRUD HTTP local y desplegado real, coherencia de dependencias, Bicep, vista previa de azd y despliegue completo en Azure superados |
| [Microservicios](../../../examples/container-app/microservices) | Puerta de enlace y API de productos de solo lectura | Imágenes/Node 26 y Python 3.15, regresiones específicas, HTTP real/recuperación ante fallos, vistas previas de Bicep y Azure/despliegues, ingestión real de solicitudes del servidor y tres operaciones correlacionadas entre servicios superados |
| [Base de datos](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 regresiones de contenedor, ODBC 18 nativo, Gunicorn sin privilegios, esquema de Bicep/y vistas previas de Azure; despliegue en West US 3 superado. Dos ejecuciones de inicialización, verificación mediante nueva conexión de cinco productos persistidos y de la identidad SQL correcta, y lecturas HTTP reales con identidad administrada superadas |
| [Chat](../../../examples/azure-openai-chat) | CLI local, proyecto de Foundry sin contraseña/de modelo | Seis regresiones, coherencia de dependencias, Bicep, validación de plantilla de Azure y vista previa de azd 1.40.2/aprovisionamiento del paquete/inferencia en vivo e historial de conversación superados |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infraestructura y marcadores de posición de hello-world | Estándar/despliegue de una sola región en West US 3 y ambas comprobaciones HTTP de marcadores de posición superados. Seguimiento: 11 regresiones de privacidad de respuestas del modelo/y/inferencia real de embeddings de inventario/superadas; el aprovisionamiento completo en varias regiones sigue bloqueado, como se detalla a continuación |

El modelo predeterminado de chat `gpt-6.1-sol` (`2026-09-29`) y el modelo predeterminado de inventario de retail
`gpt-5.4-mini` (`2026-03-17`) figuraban como `GenerallyAvailable` en el catálogo de East US 2. Los embeddings de retail utilizan la versión
del modelo `text-embedding-3-small` versión `1`, no el modelo de embeddings Ada heredado
. Es una observación fechada, no una promesa de disponibilidad en todas las regiones o suscripciones. Comprueba cada región por separado y excluye
las versiones en desuso
y/retiradas antes del aprovisionamiento.

La nueva cuenta dedicada de Foundry y su/proyecto y/modelo se aprovisionaron correctamente. La inferencia v1 real
sin contraseña devolvió la palabra solicitada con 31 tokens informados; una segunda solicitud utilizó correctamente el contexto de la conversación anterior. La cuenta informa
de
`disableLocalAuth: true`. No se recuperó ni guardó ninguna clave de API.

La prueba de retail demuestra por qué una validación correcta de ARM y una cuota de modelo no son
reservas de capacidad: Search de East US 2 devolvió `InsufficientResourcesAvailable`.
Se inspeccionó la operación fallida. Con aprobación explícita del usuario, se aprovisionó después una prueba independiente estándar de una sola región en
West US 3/. Se comprobaron los puntos de conexión de marcador de posición de ambas pruebas, y el recurso de Search del reintento completo
informó del aprovisionamiento correcto del nivel estándar. Esas pruebas iniciales no
validaron el aprovisionamiento en varias regiones, la inferencia de embeddings de inventario
ni una aplicación de agente funcional. El seguimiento que se describe a continuación añade llamadas reales de inventario y embeddings,/pero no afirma que haya una aplicación de agente funcional.
El seguimiento añade llamadas reales de inventario y embeddings
pero no afirma que haya una aplicación de agente funcional.

La comprobación completa de los modelos predeterminados también detectó defectos reales de configuración: el modelo actual de inventario no estaba disponible en West US 2, y el SKU de embeddings regional seleccionado
no estaba disponible en France Central. Los valores predeterminados ahora usan West US 3 para inventario y
para embeddings. Las comprobaciones de los cuatro modelos predeterminados
`GlobalStandard` del modelo/versión/SKU y cuota agregada
se superan en las tres regiones configuradas. El procesamiento global no implica residencia en la región de la cuenta.
El procesamiento global no implica residencia en la región de la cuenta.

La actualización de telemetría cambia el comportamiento, no es solo una actualización de dependencias: los SDK deben iniciarse
antes de importar sus marcos web. El grafo transitivo de OpenTelemetry de Node
también necesitó las sustituciones de exportador de API compatibles documentadas/; mezclar generaciones de proveedores a ciegas
producía trazas no operativas. Ahora hay regresiones reales del SDK de spans que cubren
este comportamiento, y las imágenes de Azure recompiladas emitieron spans del servidor de ambos servicios con ID de operación compartidos.
El ejemplo sencillo de Flask sigue enviando datos solo a stdout; un recurso de Insights
no instrumenta automáticamente esa aplicación.

La prueba en la nube de SQL detectó dos defectos que las lecturas simuladas no revelaron. El usuario de la
base de datos debe asignarse al **ID de cliente**, de la identidad administrada, y la conexión
ODBC debe gestionar una sola transacción con una confirmación explícita. Una transacción anidada
`BEGIN TRANSACTION` registraba anteriormente el éxito sin persistir el esquema,
las filas iniciales ni el usuario. Ahora hay regresiones con estado que cubren la confirmación y la reversión.
La imagen recompilada completó la inicialización dos veces; después, una nueva conexión de administrador
verificó exactamente cinco filas persistidas y el usuario SQL con el ID de cliente. La
identidad administrada de la aplicación desplegada devolvió la respuesta de estado esperada, cinco
productos con los campos y precios JSON exactos, los detalles del producto correspondientes y un
404 correcto para el producto inexistente. La autenticación SQL solo con Entra está habilitada y
la autenticación de administrador del registro está deshabilitada.

La primera región SQL devolvió `ProvisioningDisabled`; el reintento en West US 3, aprobado explícitamente,
se completó correctamente. La dirección del proxy HTTPS del host de validación también
difería de la dirección de conexión SQL. Para la inicialización solo se permitió la dirección exacta del cliente
observada por SQL; no se publicó ningún token, dirección ni error de conexión sin procesar.
No se publicó ningún token, dirección ni error de conexión sin procesar.

Los recursos dedicados de Foundry se conservan a petición del usuario y pueden
seguir generando cargos. Se autorizó y solicitó la limpieza de los otros seis grupos de recursos de prueba. Ahora se confirma que los seis grupos temporales originales
ya no existen, incluido el grupo de microservicios que seguía pendiente. Los recursos de retail del seguimiento
se conservaron inicialmente para su revisión; la limpieza aprobada por separado
ya se completó y se verificó la ausencia del grupo. También se confirma que el grupo de reserva
sin usar ya no existe. Los recursos dedicados de Foundry para chat
siguen conservándose. No se modificó ningún grupo de recursos ajeno a estas pruebas.
No se modificó ningún grupo de recursos ajeno a estas pruebas.

## Cobertura de seguimiento y planes de despliegue seguros

El seguimiento utiliza texto de prueba generado y fuentes públicas limpias, no datos
privados de aplicaciones. La evidencia pública incluye versiones de paquetes, ID de confirmaciones públicas,
comprobaciones y resultados; excluye credenciales, puntos de conexión privados, identificadores de cuenta y
recursos, volcados sin filtrar del entorno, texto de modelos y valores de vectores.

Las compilaciones y las pruebas locales son independientes del despliegue en la nube. Los cinco planes
de despliegue externos siguientes **no se ejecutaron ni se aprobaron para el aprovisionamiento**; y cada uno
requiere nuevas comprobaciones de disponibilidad del servicio, cuota, permisos y privacidad.

### Llamadas reales de inventario de retail y embeddings

Un intento aislado en varias regiones creó un despliegue de inventario en West US 3
y un despliegue de embeddings en France Central. El modelo de inventario respondió correctamente
a una pregunta inventada sobre el SKU de un producto/con una respuesta completa y un uso positivo de
tokens. El modelo de embeddings devolvió dos vectores finitos, distintos, no nulos y con índices únicos, de
un tamaño de **1.536 dimensiones**, y uso positivo. Ambas llamadas utilizaron
tokens Entra de corta duración en la memoria del proceso; no se recuperó ninguna clave de API.

El esqueleto estándar de East US 2 siguió encontrando un fallo de capacidad de Search después de
una validación de ARM correcta y una vista previa de solo creación. A continuación, una alternativa en
West US 3, aprobada explícitamente, quedó bloqueada por una restricción de aprovisionamiento del servicio;
no creó ningún grupo alternativo. Se detuvieron los intentos de aprovisionamiento adicionales. El soporte de Azure
debe resolver esa restricción; cambiar de identidad, región o API
no es una solución alternativa.

A petición del usuario, se cancelaron ambas orquestaciones ARM originales y se confirmó
la cancelación `Canceled`. Los recursos de seguimiento completados se conservaron inicialmente
para su revisión. Posteriormente, el usuario aprobó eliminar solo el grupo de validación de retail restante
y mantener explícitamente el grupo dedicado de Foundry para chat.
La eliminación de retail se completó y una comprobación explícita posterior confirma
que el grupo ya no existe. El grupo de Foundry conservado sigue presente; también se comprobó que los seis grupos temporales originales
y el grupo alternativo sin usar ya no existen.
La comprobación final fue de solo lectura: no se volvió a solicitar ninguna eliminación, no se purgaron elementos eliminados temporalmente
ni se intentó ningún aprovisionamiento adicional. Los recursos de Foundry conservados
aún pueden generar cargos; los registros de facturación de los recursos eliminados pueden tardar en actualizarse.

La creación de una nueva cuenta principal de/evaluación y un esqueleto completo en varias regiones siguen
**sin certificar**. No se actuó sobre el despliegue de Foundry para chat que se conserva.

El comprobador reutilizable de [pruebas sintéticas](../../../examples/retail-multiagent-arm-template/verify_inference.py)
requiere los cuatro despliegues y falla si falta alguno. Sus comprobaciones de respuesta,
forma de embeddings, destino HTTPS, rechazo de redirecciones y ocultamiento de errores
están cubiertas por el conjunto de pruebas de retail. Una respuesta HTTP correcta sin el texto esperado completo,
uso positivo o la forma de vector requerida no cuenta como aprobado.

### Compilación completa de la imagen del contenedor de desarrollo

La imagen completa de características se compila correctamente en **Python 3.15 Bookworm**. El intento con
Trixie reveló dos defectos de configuración: la característica de Docker requería la selección
de Docker CE (`moby: false`), y el paquete de Azure CLI de la distribución tenía
importaciones `monitor` defectuosas. Bookworm instala la Azure CLI de Microsoft `rdbms` con su propio entorno de Python; la CLI y la aplicación no necesitan usar la misma versión
del intérprete. También se ajustó la instalación opcional de paquetes de Node
para evitar una ruta innecesaria y fallida al registro de npm.
También se ajustó la instalación opcional de paquetes de Node para evitar una ruta innecesaria y fallida al registro de npm.

La imagen completada
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
informa de Python para la aplicación **3.15.2**, Azure CLI **2.94.1**, y del Python
incluido con la CLI **3.14.10**. La versión de parche de Python de la imagen del contenedor de desarrollo difiere de la de
las imágenes de aplicaciones 3.15.3 probadas por separado; que la etiqueta coincida en la versión menor
no implica que la versión de parche sea idéntica.

El comando predeterminado **posterior a la creación sigue fallando por el error de negociación TLS del host de archivos público de PyPI en esta red de validación
Con un espejo público seleccionado explícitamente y con certificados verificados,**. la ejecución posterior a la creación y la compilación estricta del taller
se completan correctamente. En esa ejecución,
la ayuda de MySQL y la compilación real de Bicep `az monitor --help`también se completan correctamente. El uso del espejo es opcional y no está integrado en la configuración predeterminada; consulta
la
guía del contenedor de desarrollo [No se desactivó la verificación de certificados.](../docs/chapter-01-foundation/dev-containers.md).
No se desactivó la verificación de certificados.

Las compilaciones utilizaron una copia pública exportada, sin Git ni/estado en la nube, perfiles de usuario,
agentes SSH, autenticación del registro, archivos privados del entorno ni un
socket de Docker del host montado. No se ejecutó ningún contenedor con privilegios. Se cubrieron la instalación de características de Docker
y las herramientas cliente; el comportamiento del daemon privilegiado de Docker-in-Docker y el inicio interactivo de
VS Code/Codespaces no están **certificados** por estas comprobaciones.

### Pins de fuentes externas y alcance de la validación

El seguimiento externo utiliza estas confirmaciones públicas exactas, no una rama que cambie.
El denominador es **20 unidades de aplicación implementables**: declaradas por separado
servicios cuentan por separado, mientras que una imagen combinada de API/y frontend cuenta una sola vez.
La compilación del código fuente, la creación de imágenes de contenedor, las pruebas HTTP locales y la
implementación en Azure son niveles distintos de evidencia; ninguno sustituye al siguiente.

| Repositorio externo | Archivado | Unidades | Commit público fijado |
|---|---|---:|---|
| todo-nodejs-mongo | Sí | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Sí | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Sí | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Sí | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | No | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | No | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | No | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | No | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Sí | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | No | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Los códigos fuente archivados siguen siendo referencias históricas, independientemente de si la compilación
se completa correctamente. Los cinco planes siguientes se aplican solo a las referencias mantenidas y no
autorizan la ejecución en la nube ni cambios en su código fuente original.

**Se completaron once de 20 comprobaciones a nivel de unidad:** cuatro imágenes de contenedor, dos API de C# API
compilaciones de versiones y cinco compilaciones de módulos Java/pruebas (siete pruebas aprobadas).
Solo la imagen de Go usó la ruta de paquete predeterminada; las otras tres imágenes correctas
usaron un espejo público explícito de Python. Ambas API de C# requirieron el
endpoint alternativo oficial de NuGet v2. No se trata de once comprobaciones completas de aplicaciones
ni de implementaciones en Azure aprobadas. El resultado de Search corresponde a su imagen de backend, no
al empaquetado del frontend ni a los hooks de implementación.

Las otras **nueve unidades no se completaron**. Las descargas predeterminadas de Python fallaron debido a
errores de TLS del certificado de archivos públicos; npm siguió produciendo errores internos de instalación o falló con la verificación de certificados habilitada y TLS 1.2 seleccionado. Un código de salida de npm
igual a cero no se aceptó como éxito cuando faltaban herramientas de compilación necesarias.
El código fuente archivado de la API Python de todo también tiene un defecto independiente en sus dependencias de prueba:
sus requisitos declarados omiten
, por lo que la recopilación de pruebas falló antes de realizar cualquier `httpx`prueba o acción en la base de datos.
Evidencia de compilación externa a nivel de unidad

### Las rutas del código fuente que aparecen a continuación son relativas a los repositorios públicos fijados. Los comandos

de los lenguajes se ejecutaron dentro de contenedores Linux desechables, en los directorios indicados;
los comandos de Java se ejecutaron desde la raíz del repositorio. Las filas de imágenes hacen referencia a
desde el contexto público indicado, usando una configuración de cliente Docker sin autenticación y sin montar su socket en un
`docker build -f Dockerfile .` contenedor. No se modificó el código de aplicación original. Las copias de Dockerfile de Python usaron
solo un ajuste en el transporte de paquetes.
Se probaron las versiones declaradas por los SDK
base
y los entornos de ejecución de las fuentes externas; no se modernizaron ni certificaron según la versión local actual de este curso./Unidad/Ruta del código fuente
Comando y resultado

| Web de tareas pendientes en Node | : salida 0 con error interno de npm en el controlador de salida; | : salida 127, falta |
|---|---|---|
| API de tareas pendientes en Node | `src/web` | `npm ci --include=dev`Mismo resultado de instalación; `npm run build`: salida 127, falta la compilación previa `tsc` |
| C | `src/api` | API de SQL `npm run build`y `eslint` |
| : ambas con salida 0, dos advertencias de valores NULL# Web de SQL en C | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` API de SQL `dotnet build Todo.Api.csproj -c Release --no-restore`: salida 0 con error interno; |
| : salida 127, falta# API de Function en C | `src/web` | `npm ci --include=dev`La misma restauración con configuración explícita: salida 0; `npm run build`: salida 0, incluida la restauración de WorkerExtensions generado `tsc` |
| Web de Function en C# : salida 0 con error interno; | `src/api` | : salida 127, falta `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`API de tareas pendientes en Python |
| Compilación Docker predeterminada: error de TLS de PyPI. La versión respaldada por espejo de# : salida 0; | `src/web` | `npm ci --include=dev`: salida 4 durante la importación, falta `npm run build`. No se logró una compilación correcta de la imagen respaldada por espejo `tsc` |
| Web de tareas pendientes en Python | `src/api` | : salida 0 con error interno; `pip install -r requirements.txt -r requirements-test.txt`: salida 127, falta `pytest -s -q tests`Store en Node `httpx`Compilación de Dockerfile: salida 1 en |
| ; no se creó ninguna imagen | `src/web` | `npm ci --include=dev`Store en Python `npm run build`Compilación de copia de Dockerfile respaldada por espejo: salida 0 `tsc` |
| Store en Go | `node-service` | Compilación de Dockerfile predeterminada: salida 0; respuesta local aislada de la red `npm install`devolvió la respuesta de stock esperada |
| Imagen combinada de AI Chat | `python-service` | Copia de Dockerfile respaldada por espejo: salida 1 en la configuración APT de NodeSource |
| después de las dependencias de Python. El arranque separado de pnpm falló por TLS estricto; no se llegó a la compilación del frontend | `go-service` | Imagen combinada de AI Agents `GET /inventory?id=smoke` Mismos fallos en la fase de compilación de la imagen y el arranque de pnpm; no se llegó a la compilación del frontend |
| Imagen del backend de Search | `src` | Compilación de copia de Dockerfile respaldada por espejo: salida 0; no se ejecutaron el frontend, las pruebas, los hooks ni las pruebas en la nube/Imagen de la API de Contoso Chat |
| Compilación de copia de Dockerfile respaldada por espejo: salida 0; no se realizó ninguna inferencia | `src` | evaluación |
| Gateway de API de Java | `app/backend` | : salida 0, cuatro pruebas |
| Clientes de Java | `src/api` | Mismo comando de Maven con/: salida 0, una prueba |
| Veterinarios en Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`Mismo comando de Maven con |
| : salida 0, una prueba | `src/spring-petclinic-customers-service` | Visitas en Java `-pl spring-petclinic-customers-service`Mismo comando de Maven con |
| : salida 0, una prueba | `src/spring-petclinic-vets-service` | Agente de chat en Java `-pl spring-petclinic-vets-service`Mismo comando de Maven con |
| : salida 0; no se informó de pruebas ni se invocó ningún modelo | `src/spring-petclinic-visits-service` | Los cinco frontends de tareas pendientes `-pl spring-petclinic-visits-service`y las API que no lograron compilar con npm usaron |
| con | `src/spring-petclinic-chat-agent` | SSL estricto aún `-pl spring-petclinic-chat-agent`habilitado. El intento compartido |

para los dos inicios rápidos de IA terminó con salida 1 debido a una alerta de negociación TLS. Las comprobaciones de sintaxis y las instalaciones de dependencias completadas no se cuentan como compilaciones correctas de aplicaciones./La fuente alternativa de Python fue
`npm ci --include=dev` , seleccionada explícitamente con `NODE_OPTIONS=--tls-max-v1.2` en espacios de compilación limpios; nunca se estableció como configuración permanente del host.
La verificación de certificados permaneció habilitada. Un espejo público implica una decisión independiente sobre la confianza en el suministro de paquetes, no una forma de enviar dependencias privadas ni `npm install -g pnpm@10.6.0` datos de la aplicación; para tu propio trabajo, usa una fuente aprobada por tu organización.
Ambas compilaciones de C
usaron contenedores del SDK de .NET 8 y un

efímero
`https://pypi.tuna.tsinghua.edu.cn/simple`cuya lista de fuentes de paquetes solo contenía
`--index-url` La compilación de Function también pasó esa fuente explícitamente para la restauración generada de
WorkerExtensions. Estas configuraciones temporales no se confirmaron en el repositorio original.
La compilación correcta de código fuente archivado no implica respaldo para su ejecución.
No se ejecutaron hooks externos de AZD, implementaciones en la nube, llamadas a modelos, modificaciones de bases de datos compartidas

ni pruebas de ejecución con privilegios. La compilación de Java# y sus pruebas no certifican sus imágenes de `/workspace/NuGet.Config`
contenedor ni servicios. La prueba HTTP de Go es la única prueba de ejecución de un servicio externo `https://www.nuget.org/api/v2/`.
realizada aquí; las demás comprobaciones correctas son compilaciones
y pruebas únicamente.
Plan de implementación externa: API de Store en Container Apps

Usa un grupo nuevo y dedicado en una región aprobada por separado. La configuración de referencia requiere
un registro privado, un entorno de Container Apps, tres servicios, Log Analytics,/Application Insights, Cosmos DB, un contenedor de base de datos de pedidos
y estado de Dapr.
El contenedor de Cosmos tiene un máximo de escalado automático de 4.000 RU/. Desactiva la API opcional de

### Management en la primera prueba, en lugar de aceptar su valor predeterminado de Bicep.

Antes de aprovisionar, resuelve los parámetros de nombre de usuario
y contraseña del registro original
y el componente de estado basado en claves de Cosmos. Prefiere extracciones del registro con identidad administrada de alcance limitado y acceso al estado de Dapr compatible con Entra. No escribas credenciales en un archivo de parámetros ni modifiques silenciosamente la plantilla externa para luego afirmar que está validada./Este plan requiere una configuración sin contraseña revisada por separado antes de su aprobación.
Después, compila/y envía las tres imágenes, valida la plantilla revisada y la vista previa,
implementa y prueba

, además de escrituras sintéticas de pedidos/aprobadas explícitamente
y lecturas. Conserva todos los recursos hasta que el usuario los revise; elimina únicamente el grupo dedicado exacto tras una aprobación de limpieza independiente.
Plan de implementación externa: inicio rápido de AI Chat
Usa un grupo y un proyecto de IA nuevos, no el proyecto del curso que se conserva. La
configuración de referencia original incluye una cuenta de IA
y un proyecto con implementación de chat, Storage, registro,/supervisión, entorno de Container Apps
y aplicación, identidad de carga de trabajo y asignaciones de roles. `/`, `/inventory?id=smoke`Search es opcional y está desactivado de forma predeterminada. Comprueba la versión del modelo original
y su capacidad/en el catálogo regional actual, en lugar de asumir que sus valores predeterminados siguen siendo adecuados.
Revisa los scripts de

### validación del entorno y

antes de ejecutarlos
. Confirma la región, la cuota del modelo, los permisos para asignar roles y el acceso sin claves de la carga de trabajo; deja desactivado el registro del contenido de GenAI. Después de validar la plantilla/y la vista previa, y obtener aprobación explícita para la implementación, prueba la raíz de la interfaz y una
solicitud sintética/con la salida completa. Conserva los recursos nuevos hasta la revisión; la limpieza requiere aprobación para el grupo exacto, incluido el comportamiento de eliminación temporal.
Plan de implementación externa: inicio rápido de AI Agents/Usa otro grupo y/proyecto nuevos en una región permitida por el Bicep fijado
, o
, sujeto a la disponibilidad actual de modelos de

agentes. La configuración de referencia incluye una cuenta de IA `preup` y un proyecto, modelo, `postdeploy` Storage, registro, supervisión, un entorno de Container Apps
`azd up`y una aplicación, identidad de carga de trabajo
y asignaciones de roles. Search opcional e incorporaciones están desactivados de forma predeterminada.
La configuración de modelos de reserva en el archivo de parámetros y en Bicep difiere; resuélvelas explícitamente./Revisa todos los hooks de AZD, desactiva el seguimiento del contenido de mensajes, valida el
modelo `/chat` seleccionado, su versión, SKU
y capacidad, y prepara una vista previa que solo cree recursos antes de la aprobación.

### Luego aprovisiona

e implementa con el flujo/revisado, prueba
(`eastus`, `eastus2`, `swedencentral`, `westus`, y ejercita el endpoint `westus3`)de ejemplo con entradas sintéticas. La evaluación de agentes o los flujos de trabajo de
red team son operaciones independientes con costo, no pruebas automáticas/de humo. Conserva los recursos y cualquier estado de prueba sintético hasta la revisión; la limpieza/requiere autorización independiente para el grupo exacto.
Plan de implementación externa: demostración de Search + OpenAI/Primero elige el destino de hospedaje: Bicep, tal como está fijado, usa App Service de forma predeterminada con un plan
B1, pese a que el README menciona Container Apps. El plan inicial incluye un plan B1
y una Web App, Search Básico, implementaciones de chat y de

incrustaciones de OpenAI, Storage y
supervisión. Mantén desactivados Speech, el historial de Cosmos, la evaluación y la ingesta en la nube, todos opcionales./Selecciona explícitamente los nombres y versiones actuales de los modelos, los nombres de implementación, los SKU y las/capacidades; las sustituciones de entorno no son valores predeterminados de implementación validados./Revisa los hooks de AZD y el comportamiento de indexación, usa solo documentos generados y confirma
los roles de Entra para el acceso de la aplicación a Search,/OpenAI y `azd up` Storage. Tras las comprobaciones regionales, `/`la validación, la vista previa y la aprobación de implementación, ejecuta el flujo
revisado, verifica `/agent` y comprueba una respuesta sintética
con las citas esperadas. Nunca coloques
documentos privados en el directorio de datos semilla. Search puede generar cargos incluso
después de una implementación interrumpida. Conserva el grupo dedicado para su revisión y

### solicita más adelante la aprobación de limpieza con el alcance exacto.

Plan de implementación externa: Java en Container Apps
Usa un grupo nuevo y dedicado en una región permitida por el proyecto original. La configuración de referencia incluye un
registro, identidades, una subred de VNet,/un entorno de Container Apps, tres componentes Java administrados, cinco servicios de aplicación, una base de datos/de MySQL Flexible Server, supervisión y
OpenAI. Los valores predeterminados de la base de datos son Burstable B1ms, 20 GB, copia de seguridad de siete días y sin alta disponibilidad.
Revisa el valor predeterminado heredado para las incrustaciones y las imágenes con fecha frente a su ciclo de vida y el soporte de imágenes actuales
antes de elegir una configuración de implementación.

Resuelve primero otra discrepancia: los parámetros seleccionan imágenes MCR precompiladas con fecha, mientras que
describe compilaciones desde el código fuente y su flujo de trabajo personalizado/solo aprovisiona. Elige explícitamente entre imágenes precompiladas y compiladas desde el código fuente; ninguna de las dos opciones está certificada por una compilación de Maven. Resuelve también el arranque con contraseña de administrador/y la regla amplia del firewall de la base de datos para los servicios de Azure antes de aprobar.
El denominador es/20 unidades de aplicación implementables `azd up`declaradas por separado
`/`servicios cuentan por separado, mientras que una imagen combinada de API `/chat` y frontend cuenta una sola vez.
La compilación del código fuente, la creación de imágenes de contenedor, las pruebas HTTP locales y la
implementación en Azure son niveles distintos de evidencia; ninguno sustituye al siguiente.
Repositorio externo

### Archivado

Unidades
Commit público fijado/todo-nodejs-mongo
Sí/16695b06631a
e75277cfae02
1819829b1ca8
693242134bb8

ac6a0a4f8ba9
c7db5d671c90 `azure.yaml` abf8f3dabb2c `up` 6ea003962ea1
028921fe3209
1d28e490dab3
Aprobación requerida
Prefiera el acceso de inicialización a la base de datos sin contraseña/cuando sea compatible; este plan no autoriza ningún archivo de contraseña ni ningún argumento de línea de comandos que contenga secretos. Tras esas
decisiones, revise los hooks, valide
la vista previa, implemente la ruta de imagen seleccionada y/pruebe la puerta de enlace y las rutas de Petclinic de solo lectura. Una llamada sintética al agente de chat es
una comprobación independiente del modelo. Conserve todo para su revisión; la limpieza posterior debe limitarse
al grupo específicamente autorizado, no a recursos externos reutilizados.
a recursos externos reutilizados.

## Límites de la documentación y de la cobertura

El conjunto de pruebas unitarias del comprobador de enlaces existente pasa, y la compilación estricta del taller de MkDocs
pasa tras restaurar `requirements-dev.txt` en un entorno aislado.
La comprobación final sin conexión del inglés informa de **67 archivos, 725 enlaces locales y cero fallos**;
; sus 272 URL externas se inventarían, pero no se consultan.

Los capítulos en inglés contienen fragmentos parciales de Bicep/YAML/e integración de Python, comandos
manuales y plantillas externas mantenidas de forma independiente. No son **todas
aplicaciones independientes ejecutables**. No ejecute todos los bloques delimitados como si fueran scripts
ni describa los proyectos externos como verificados por estas pruebas locales. Las revisiones existentes, fechadas en
noviembre, siguen siendo evidencia histórica, no pruebas ejecutadas de nuevo en diciembre.

El inventario inicial de bloques delimitados de la auditoría, que abarcó el README raíz, los capítulos en inglés,
los recursos y el taller, encontró **42 bloques de Python**, todos analizables sintácticamente mediante Python 3.13
`ast.parse`. Esto comprueba
solo la sintaxis, no las importaciones, la compatibilidad con los servicios, la ausencia del código de aplicación circundante,
las credenciales ni el comportamiento en tiempo de ejecución. El mismo inventario incluye 105
fragmentos de Bicep, 59 bloques YAML y 474 bloques de Bash sin formato; no se ejecutaron en masa.
Los scripts de configuración de Bash para/retail y el script de configuración de PowerShell superan las comprobaciones sintácticas.
La auditoría inicial no compiló la imagen del contenedor de desarrollo ni sus/características de principio a fin;
los resultados de seguimiento distinguen entre compilar una imagen y tener herramientas funcionales y una ejecución
posterior a la creación.

Los archivos generados `translations/` y `translated_images/` no se editan.
En este registro de validación no deben incluirse credenciales activas, volcados del entorno, identificadores de cuentas ni cadenas de conexión.
En este registro de validación no deben incluirse credenciales activas, volcados del entorno, identificadores de cuentas ni cadenas de conexión.

Los diez repositorios externos enlazados en el índice de ejemplos están disponibles. Cinco están
archivados: los cuatro `todo-*` enlaces y `contoso-chat`Ya se identifican explícitamente como
referencias históricas; la guía de inicio rápido raíz utiliza la API local de Flask mantenida.
La evidencia de compilación fijada más arriba no demuestra que las cinco aplicaciones externas mantenidas
se implementen o se ejecuten de principio a fin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->