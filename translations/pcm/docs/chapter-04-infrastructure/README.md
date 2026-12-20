# Chapter 4: Infrastructure as Code & Deployment

**📚 Kọ́ọ̀sì**: [AZD For Beginners](../../README.md) | **⏱️ Àkókò**: Wákàtí 2-3 fún kíkà; fi àkókò míì sílẹ̀ fún àwọn eré deployment | **⭐ Ìpele ìṣòro**: Àárín

---

## Àkótán

Dis chapter cover Infrastructure as Code (IaC) patterns wey Bicep templates, resource provisioning, and deployment strategies wey use Azure Developer CLI.

> **Ohun wey dis review cover:** Dem review Chapter commands against `azd 1.37.2` fún November.
> Diẹ̀tọ̀ [sample validation wey December](../../examples/VALIDATION.md) na use
> `azd 1.40.2` and e include some live Azure checks wey dem select, no be every lesson fragment.

## Àfojúsùn Ẹ̀kọ́

When you complete dis chapter, you go fit:
- Understand Bicep template structure and syntax
- Provision Azure resources with `azd provision`
- Deploy applications with `azd deploy`
- Use blue-green and rolling deployment strategies

---

## 📚 Àwọn Ẹ̀kọ́

| # | Ẹ̀kọ́ | Àlàyé | Àkókò |
|---|--------|-------------|------|
| 1 | [Provisioning Resources](provisioning.md) | Azure resource management with AZD | Ìṣẹ́jú 45 |
| 2 | [Deployment Guide](deployment-guide.md) | Application deployment strategies | Ìṣẹ́jú 45 |
| 3 | [Authoring Your Own Template](custom-templates.md) | Build and publish reusable azd templates | Ìṣẹ́jú 30 |

---

## 🚀 Bẹ̀rẹ̀ Ní Kíákíá

Láti repository root, lo Flask sample wey dem dey maintain, make Docker dey run.
Kọ́kọ́ ṣe preview, lẹ́yìn náà provision and deploy nínú learning environment wey o yàn nìkan.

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

Tàbí `azd up` na combine provisioning and deployment; má ṣe run am gẹ́gẹ́ bí step míì wey o gbọ́dọ̀ ṣe. Lẹ́yìn verification, ṣàyẹ̀wò
gẹ́gẹ́ bí step míì wey o gbọ́dọ̀ ṣe. Lẹ́yìn verification, ṣàyẹ̀wò `azd down` and confirm
pé a ti yọ resources tó wà nínú environment wey o yàn kúrò.

---

## 📁 AZD Project Structure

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

## 🔧 Àwọn Command Pàtàkì

| Command | Àlàyé |
|---------|-------------|
| `azd init` | Initialize project |
| `azd provision` | Ṣẹ̀dá Azure resources |
| `azd deploy` | Deploy application code |
| `azd up` | provision + deploy |
| `azd down` | Ṣàyẹ̀wò kí o sì pa managed resources ti environment wey o yàn rẹ́ |

---

## 🔗 Lilọ kiri

| Ìtọ́sọ́nà | Chapter |
|-----------|---------|
| **Tẹ́lẹ̀** | [Chapter 3: Configuration](../chapter-03-configuration/README.md) |
| **Tókàn** | [Chapter 5: Multi-Agent Solutions](../chapter-05-multi-agent/README.md) |

---

## 📖 Àwọn Ohun Èlò Tó Jọmọ́

- [Àwọn Checks Ṣáájú Deployment](../chapter-06-pre-deployment/README.md)
- [Àwọn Àpẹẹrẹ Container App](../../examples/container-app/README.md)
- [Àpẹẹrẹ Database App](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->