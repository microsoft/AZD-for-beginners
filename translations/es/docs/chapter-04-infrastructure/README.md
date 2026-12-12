# Capítulo 4: Infraestructura como código y despliegue

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱️ Duración**: 2-3 horas de lectura; reserva tiempo adicional para los ejercicios de despliegue | **⭐ Complejidad**: Intermedio

---

## Descripción general

Este capítulo aborda patrones de infraestructura como código (IaC) con plantillas Bicep, aprovisionamiento de recursos y estrategias de despliegue con Azure Developer CLI.

> **Alcance de la revisión:** Los comandos del capítulo se revisaron en función de `azd 1.37.2` en noviembre.
> Por separado, la [validación de la muestra de diciembre](../../examples/VALIDATION.md) usa
> `azd 1.40.2` e incluye comprobaciones seleccionadas en Azure en vivo, no todos los fragmentos de las lecciones.

## Objetivos de aprendizaje

Al completar este capítulo, podrás:
- Comprender la estructura y la sintaxis de las plantillas Bicep
- Aprovisionar recursos de Azure con `azd provision`
- Desplegar aplicaciones con `azd deploy`
- Implementar estrategias de despliegue blue-green y progresivo

---

## 📚 Lecciones

| # | Lección | Descripción | Tiempo |
|---|--------|-------------|------|
| 1 | [Aprovisionamiento de recursos](provisioning.md) | Administración de recursos de Azure con AZD | 45 min |
| 2 | [Guía de despliegue](deployment-guide.md) | Estrategias de despliegue de aplicaciones | 45 min |
| 3 | [Crear tu propia plantilla](custom-templates.md) | Crear y publicar plantillas azd reutilizables | 30 min |

---

## 🚀 Inicio rápido

Desde la raíz del repositorio, usa el ejemplo de Flask mantenido con Docker en ejecución.
Primero obtén una vista previa; luego aprovisiona e implementa solo en el entorno de aprendizaje que hayas elegido.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Como alternativa, `azd up` combina el aprovisionamiento y el despliegue; no lo ejecutes como
un paso adicional obligatorio. Después de verificarlo, revisa `azd down` y confirma
la eliminación de los recursos del entorno seleccionado.

---

## 📁 Estructura del proyecto AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Comandos esenciales

| Comando | Descripción |
|---------|-------------|
| `azd init` | Inicializar el proyecto |
| `azd provision` | Crear recursos de Azure |
| `azd deploy` | Desplegar el código de la aplicación |
| `azd up` | aprovisionar + desplegar |
| `azd down` | Revisar y eliminar los recursos administrados del entorno seleccionado |

---

## 🔗 Navegación

| Dirección | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 3: Configuración](../chapter-03-configuration/README.md) |
| **Siguiente** | [Capítulo 5: Soluciones multiagente](../chapter-05-multi-agent/README.md) |

---

## 📖 Recursos relacionados

- [Comprobaciones previas al despliegue](../chapter-06-pre-deployment/README.md)
- [Ejemplos de Container Apps](../../examples/container-app/README.md)
- [Ejemplo de aplicación de base de datos](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->