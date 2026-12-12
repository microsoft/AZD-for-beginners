# Capítulo 6: Planificación y validación previas a la implementación

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱️ Duración**: De 2 a 4 horas de lectura; tiempo adicional para los laboratorios adaptados | **⭐ Complejidad**: Intermedio-avanzado

---

## Descripción general

Este capítulo abarca los pasos esenciales de planificación y validación que deben realizarse antes de implementar la aplicación. Aprende a evitar errores costosos mediante una planificación adecuada de la capacidad, la selección de SKU y las comprobaciones previas.

> **Alcance de la revisión:** La guía de comandos del capítulo se revisó comparándola con `azd 1.37.2`
> en noviembre. Por separado, la [validación de muestra de diciembre](../../examples/VALIDATION.md)
> usa `azd 1.40.2` y demuestra que las vistas previas y las cuotas no son reservas de capacidad
> Los fragmentos de lecciones más extensos no son proyectos de implementación completos.

## Objetivos de aprendizaje

Al completar este capítulo, podrás:
- Ejecutar comprobaciones previas antes de la implementación
- Planificar la capacidad y calcular los requisitos de recursos
- Seleccionar los SKU adecuados para optimizar los costos
- Configurar Application Insights para la supervisión
- Comprender los patrones de coordinación multiagente y sus requisitos de implementación

---

## 📚 Lecciones

| # | Lección | Descripción | Duración |
|---|--------|-------------|------|
| 1 | [Comprobaciones previas](preflight-checks.md) | Validar la configuración antes de la implementación | 15 min |
| 2 | [Planificación de capacidad](capacity-planning.md) | Calcular los requisitos de recursos | 20 min |
| 3 | [Selección de SKU](sku-selection.md) | Elegir los niveles de precios adecuados | 15 min |
| 4 | [Application Insights](application-insights.md) | Configurar la supervisión | 20 min |
| 5 | [Patrones de coordinación](coordination-patterns.md) | Diseño avanzado de orquestación multiagente | 60-75 min |

---

## 🚀 Inicio rápido

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Lista de comprobación previa a la implementación

### Antes de `azd provision`

- [ ] Verificar la cuota de la región
- [ ] Seleccionar los SKU adecuados
- [ ] Revisar la estimación de costos
- [ ] Mantener una convención de nomenclatura coherente
- [ ] Seguridad/RBAC configurado

### Antes de `azd deploy`

- [ ] Configurar las variables de entorno
- [ ] Guardar los secretos en Key Vault
- [ ] Verificar las cadenas de conexión
- [ ] Configurar las comprobaciones de estado

---

## 💰 Guía de selección de SKU

| Carga de trabajo | Desarrollo | Producción |
|----------|-------------|------------|
| Container Apps | Consumo | Consumo o perfil de carga de trabajo dedicado, según la carga medida |
| App Service | B1/B2 | P1v3 o superior |
| Modelos de Azure OpenAI | Tipo de implementación de pago por uso compatible | Pago por uso o rendimiento aprovisionado; el modelo/depende de la región |
| AI Search | Gratis/Básico dentro de los límites | Nivel Básico o Estándar dimensionado según el índice, las réplicas y la carga de consultas |

---

## 🔗 Navegación

| Dirección | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 5: Multiagente](../chapter-05-multi-agent/README.md) |
| **Siguiente** | [Capítulo 7: Solución de problemas](../chapter-07-troubleshooting/README.md) |

---

## 📖 Recursos relacionados

- [Guía de configuración](../chapter-03-configuration/configuration.md)
- [Guía de implementación](../chapter-04-infrastructure/deployment-guide.md)
- [Problemas comunes](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->