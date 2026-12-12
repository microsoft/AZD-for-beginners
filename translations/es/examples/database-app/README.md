# Flask y Azure SQL en App Service

**Nivel:** Intermedio · **Tiempo:** 30–60 minutos después de los requisitos previos

Implementa una API de Flask de solo lectura con Azure Developer CLI (`azd`). Este ejemplo usa
tokens de Microsoft Entra en lugar de contraseñas de SQL. Una identidad administrada es una identidad de Azure
asignada a tu aplicación; Azure proporciona sus credenciales.

El **mismo Dockerfile se ejecuta localmente y en Linux App Service**. A diferencia del código fuente/ZIP
de implementación, esto instala el controlador del sistema ODBC de Microsoft SQL propiamente dicho, además de
los paquetes de Python. No se requieren contraseñas, claves de API ni credenciales de administrador del registro
.

## Qué aprenderás

Aprovisionará la infraestructura, inicializará la base de datos como el
administrador de implementación y luego ejecutará la API como una identidad independiente de solo lectura.

También distinguirás un producto inexistente (404) de una interrupción de la base de datos (503 en
el endpoint de disponibilidad), y ejecutarás pruebas locales sin una suscripción de Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Recursos: grupo de recursos dedicado, plan de App Service Linux B1, aplicación web en contenedor,
Azure Container Registry básico, identidad administrada asignada por el usuario, SQL solo para Entra
servidor, base de datos SQL básica de 2 GB, Application Insights y Log Analytics.

## Requisitos previos

Para el despliegue, instala las herramientas siguientes. Docker debe ejecutar contenedores Linux.
El Python del host ejecuta únicamente los hooks de despliegue de la biblioteca estándar; no necesita
Flask, pyodbc ni un controlador ODBC instalado localmente.

Utiliza la **misma cuenta de Azure, el mismo inquilino y la misma suscripción** para `az` y `azd`.
La plantilla predeterminada espera un usuario humano de implementación, no una entidad de servicio de CI.

• **Azure Developer CLI:** Estable `azd` **1.40.1 o posterior**, con compatibilidad con la implementación de contenedores de App Service.
• **Azure CLI:** Inicia sesión con una identidad que pueda convertirse en el administrador de SQL Entra.
• **Docker:** Compilar y ejecutar contenedores Linux `amd64` , incluso en máquinas de desarrollo ARM.
• **Python:** Python 3.10 o posterior en el host para los hooks; la imagen de la aplicación usa **3.15.3**, la versión estable más reciente verificada el 2026-12-10.
• **PowerShell 7:** Necesario para los hooks de azd en Windows. Los hooks POSIX usan `sh` y `python3`.
• **Permisos de Azure:** Creación de recursos, además de `Microsoft.Authorization/roleAssignments/write`, por ejemplo, Contributor y Role Based Access Control Administrator en el ámbito de implementación. El aprovisionamiento asigna AcrPull con ámbito de ACR a la aplicación y AcrPush al implementador.
• **Redes:** Conoce la dirección IPv4 pública de salida de tu máquina. Una VPN o un proxy corporativo pueden cambiar la dirección que ve SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Las dependencias de Python están fijadas en versiones estables verificadas el 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 y
microsoft-opentelemetry 1.6.0. La imagen utiliza Debian 13 (Trixie), compatible con
Microsoft ODBC Driver 18, e instala el paquete actual `msodbcsql18` del repositorio de
Microsoft para Debian 13. La compilación acepta el EULA de ese controlador.
La compilación de Docker utiliza por defecto el índice público de PyPI; `PYTHON_PACKAGE_INDEX` es un
argumento de compilación opcional para el espejo HTTPS de paquetes de confianza de una organización.
Nunca incluyas credenciales del espejo en los argumentos de compilación.

## Implementar e inicializar

Los siguientes comandos usan PowerShell desde la raíz del repositorio. Proporciona tu propia
dirección IPv4 pública de forma privada; no pegues información de cuenta ni tokens en
Git, incidencias o registros. `azd` almacena los valores del entorno dentro del `.azure`
directorio ignorado.

El aprovisionamiento modifica recursos de Azure y crea las asignaciones de roles documentadas.
Revisa la plantilla y las implicaciones de costos antes de ejecutarla.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Elige una región compatible cuando se te solicite. `AZURE_PRINCIPAL_ID`, proporcionado por azd,
se convierte en el administrador de SQL Entra. La autenticación con contraseña de SQL está deshabilitada.
El aprovisionamiento deja pendiente una referencia a la imagen del contenedor; el sitio empieza a servir
la aplicación solo después de que `azd deploy` compile, publique y seleccione su imagen.

El `postprovision` hook:

1. Compila una copia local de la imagen de la aplicación con una etiqueta única.
2. Obtiene un token de acceso con ámbito de SQL desde la sesión de Azure CLI, usando la
   suscripción aprovisionada.
3. Pasa ese token a un contenedor de corta duración a través de **stdin**, no como argumentos de comandos,
   un archivo de entorno, una capa de imagen ni las salidas de implementación.
4. Crea `dbo.products` y carga cinco filas solo cuando la tabla está vacía.
5. Crea un usuario de base de datos contenido para la identidad administrada de la aplicación y concede
   **SELECT en `dbo.products` únicamente**. La creación explícita basada en SID evita tener que solicitar
   permisos de lectura del directorio para la identidad del servidor SQL. Para `TYPE = E`
   las identidades administradas, este SID codifica el **ID de cliente**, y no su
   ID de objeto/ID principal. El hook lee `WEB_IDENTITY_CLIENT_ID`; la aplicación selecciona
   la misma identidad mediante `AZURE_CLIENT_ID`.
   Los ID principales siguen siendo correctos para las asignaciones de roles de Azure, pero no deben usarse para este SID de SQL.
6. Confirma la transacción de forma atómica o revierte los cambios si se produce un error y luego elimina su contenedor y
   la imagen etiquetada de forma única. Un bloqueo transaccional de aplicación serializa las ejecuciones de inicialización.
   La propiedad de la transacción permanece en ODBC (`autocommit=False` y
   `commit()`/`rollback()`); no se añade ninguna instrucción explícita de SQL `BEGIN TRANSACTION` adicionalmente.
   El éxito solo se registra después de que se completen la confirmación y el cierre de la conexión.

La aplicación nunca inicializa el esquema ni carga datos al arrancar y no tiene permisos de DDL/escritura
permisos. Gunicorn simplemente atiende las solicitudes. Bootstrap reintenta brevemente para la preparación de SQL
disponibilidad. Si falla, comprueba tu identidad de CLI, el administrador de SQL Entra y
la dirección del firewall, y vuelve a intentarlo:

```powershell
azd hooks run postprovision
azd deploy
```

Eliminar/reemplazar la identidad de la aplicación no reasigna silenciosamente un usuario de SQL existente
usuario de SQL: la inicialización falla para que un administrador pueda revisar primero ese usuario.
La migración desde una versión anterior de este ejemplo que usaba contraseñas debería utilizar un
**nuevo entorno de azd**; convertir la autenticación y los usuarios de un servidor existente
es una migración administrativa independiente.

## Verificar la API desplegada

Después del despliegue, llama a los endpoints de abajo. La API no tiene interfaz de navegador ni permite escribir mediante
rutas. Una tabla vacía es válida; en una base de datos intacta deberías ver cinco
productos.

`/health` comprueba que la aplicación pueda consultar la **tabla de productos real**, y no solo
abrir una conexión. Por lo tanto, detecta la falta de esquema y de permisos SELECT
además de los errores de conexión.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Esperado: home 200; health 200 con `status: healthy`; cinco productos; Laptop con un precio de
1299.99; ID inexistente 404. Un fallo de la base de datos devuelve health 503 y query 500,
con errores genéricos que no revelan detalles de la conexión de la/cuenta.

## Validación local sin Azure

Estos comandos compilan el entorno de ejecución real y ejecutan las pruebas unitarias de la biblioteca estándar.
Las pruebas simulan las conexiones SQL y las credenciales, **no** el enrutamiento de Flask ni la respuesta
serialización. No se requiere iniciar sesión en Azure, un servicio SQL, un secreto ni un destino de telemetría; nada de eso es
necesario.

La fixture HTTP siguiente usa explícitamente **SQL simulado**: verifica Gunicorn y el
contrato HTTP, no la autenticación de Azure SQL ni la sintaxis SQL. Los archivos de prueba se excluyen
de la imagen de la aplicación.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Para una prueba de humo de HTTP local en vivo, elige un nombre de contenedor único y un puerto sin usar:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

Espera un momento a que Gunicorn se inicie antes de realizar solicitudes. Para comprobar los fallos,
ejecuta la imagen con normalidad **sin configuración de SQL**: `/` sigue siendo 200 y `/health`
devuelve 503. Deliberadamente, no hay ningún conmutador en tiempo de ejecución que habilite una base de datos falsa.

Compilar la infraestructura sin aprovisionarla:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Desarrollo local con SQL real

Use una instalación de Python 3.15 y Microsoft ODBC Driver 18 para el desarrollo nativo.
La aplicación usa su identidad de Azure CLI cuando `AZURE_CLIENT_ID` no está establecida. Azure establece
esa variable en la identidad administrada asignada en el contenedor implementado.

Inicie sesión como administrador de SQL Entra aprovisionado, o solicite a un administrador
que cree un usuario de desarrollo independiente con los permisos de base de datos adecuados. Asegúrese
de que la regla de firewall para desarrolladores coincida con su dirección de salida actual.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` es una referencia, **no se carga automáticamente**. La aplicación crea una
cadena de conexión cifrada a partir de la configuración independiente del nombre de host/configuración de la base de datos y proporciona
un token de acceso de Entra nuevo para cada conexión. La agrupación de conexiones ODBC está deshabilitada para que
las conexiones cerradas autenticadas mediante token no se reutilicen inesperadamente.

## Monitorización y solución de problemas

La aplicación usa **Microsoft OpenTelemetry Distro**, que ahora recomienda
Microsoft Learn para la nueva instrumentación de Python y las migraciones desde OpenCensus.
Se inicializa antes de Flask y selecciona únicamente el registrador denominado `database_app` registrador.
La configuración de Application Insights se proporciona mediante la infraestructura; no se guardan en el repositorio
cadenas de conexión ni se muestran en las salidas de implementación.

La telemetría automática de solicitudes de Flask y los registros de aplicación con nombre se habilitan cuando
`APPLICATIONINSIGHTS_CONNECTION_STRING` está presente. Esto **no** configura
la auditoría de SQL, los spans de dependencias de SQL, las alertas ni las redes privadas. Las pruebas locales
dejan la telemetría deshabilitada. No inicialice las distribuciones de Microsoft y Azure Monitor
en el mismo proceso ni habilite la instrumentación automática duplicada de App Service.

Después de las solicitudes, inspecciona los registros de Application Insights; ten en cuenta el retraso en la ingesta:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Falla la implementación de la imagen:** Compruebe la versión de azd, Docker, el resultado del endpoint de ACR y la propagación de la asignación del rol del registro. Vuelva a intentarlo `azd deploy` después de la propagación; no habilite las contraseñas de administrador del registro.
• **Errores de ODBC:** La imagen instala el controlador 18 y `libgssapi-krb5-2`. El desarrollo nativo necesita el mismo controlador compatible; instalar solo pyodbc no es suficiente.
• **Falla el proceso de bootstrap:** Confirme que la identidad de la CLI y la suscripción coincidan con las de azd, compruebe `SQL_CLIENT_IP`, y luego vuelva a ejecutar el hook. El hook suprime intencionadamente las excepciones sin procesar del controlador/del controlador.
  Los errores solo indican SQLSTATE y códigos de error SQL numéricos, nunca el mensaje del controlador. SQLSTATE
  SQLSTATE `42000` con el código SQL `40615` indica una denegación del firewall de SQL.
  Un servicio HTTPS de consulta de IP, al que se accede a través de un proxy, puede informar una IP pública distinta
  de la dirección de salida que utiliza la conexión/TDS de SQL. Verifique en privado la dirección de salida real del cliente
  SQL y permita solo esa dirección IPv4 exacta;
  nunca amplíe el firewall para permitir todas las direcciones de cliente durante la resolución de problemas.
• **Estado de salud 503:** Compruebe el esquema, el SID del usuario contenido, el permiso SELECT y el firewall de SQL. Nunca desactive la verificación de TLS para evitar un error de conexión.
  Los registros de ejecución solo contienen SQLSTATE y códigos SQL numéricos. Si se producen errores de inicio de sesión,
  verifique que el SID de SQL codifique el **ID de cliente**.
  del usuario de la identidad administrada seleccionada. El proceso de bootstrap rechaza deliberadamente un usuario existente con un SID distinto; un
  administrador debe revisar y volver a crear ese usuario de ejemplo en lugar de
  reasignarlo silenciosamente.
• **Cambios de esquema:** Actualice el bootstrap administrativo/migraciones y vuelva a ejecutar el hook. `azd deploy` por sí solo no puede cambiar el esquema de forma intencionada.

## Ejercicios, costos y limpieza

Prueba con un ID de producto inexistente y luego establece en cero el precio de un producto mediante SQL Query
Editor como administrador. `/products/1` debería devolver `0.0`, no `null`.
Restablece el precio original después. No hagas pruebas con datos de producción.

B1 App Service, Basic SQL y Basic ACR generan cargos recurrentes; Log Analytics
la ingesta y el almacenamiento pueden añadir costos. Detener la aplicación web no detiene los cargos de App Service
plan. Consulta la [calculadora de precios](https://azure.microsoft.com/pricing/calculator/).

**Atajos didácticos:** La conectividad pública de SQL está habilitada. `AllowAzureServices`
permite el tráfico originado en Azure desde las suscripciones de otros clientes, así como
esta aplicación, que sigue sujeta a la autorización de Entra. `DeveloperBootstrap` permite el acceso a tu
única IP proporcionada y persiste, de modo que volver a ejecutar bootstrap/el desarrollo local funcione.
Elimina esa regla cuando ya no la necesites, o elimina todo el ejemplo con azd.
En producción también se necesitan autenticación de API, redes privadas/con alcance limitado, migraciones formales
revisión de observabilidad, pruebas de copia de seguridad/y recuperación, y actualizaciones de dependencias.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Revise el mensaje de eliminación y quite únicamente los recursos dedicados de la muestra.
Elimine su propia imagen de prueba local con `docker image rm database-app:local`.

## Referencias oficiales

La implementación se revisó con respecto a estas fuentes el **2026-12-10**.
Implementación en la nube, autenticación de Entra/permisos y la ingesta de telemetría todavía
requieren una suscripción real para verificarlos; los mocks locales no los demuestran.

• [Versiones estables de Python](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: configuración de Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Código fuente de Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [Contenedores de App Service con azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Hooks de azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 en Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Tokens de acceso de Entra para ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER con SID y TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Configuración de Entra de Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Ejemplos de contenedores](../../../../examples/container-app) · [Página principal del curso](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->