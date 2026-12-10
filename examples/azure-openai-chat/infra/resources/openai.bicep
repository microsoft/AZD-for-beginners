param location string
param environmentName string
param resourceToken string
param modelName string
param modelVersion string
param capacity int
param principalId string
param tags object

// Azure OpenAI Service
resource openAI 'Microsoft.CognitiveServices/accounts@2025-06-01' = {
  name: 'openai-${environmentName}-${resourceToken}'
  location: location
  tags: tags
  kind: 'AIServices'
  identity: {
    type: 'SystemAssigned'
  }
  sku: {
    name: 'S0'
  }
  properties: {
    allowProjectManagement: true
    disableLocalAuth: true
    customSubDomainName: 'openai-${environmentName}-${resourceToken}'
    publicNetworkAccess: 'Enabled'
    networkAcls: {
      defaultAction: 'Allow'
    }
  }
}

// Verify model/version availability and quota in the selected region before provisioning.
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2025-06-01' = {
  parent: openAI
  name: modelName
  sku: {
    name: 'GlobalStandard'
    capacity: capacity
  }
  properties: {
    model: {
      format: 'OpenAI'
      name: modelName
      version: modelVersion
    }
    versionUpgradeOption: 'OnceNewDefaultVersionAvailable'
    raiPolicyName: 'Microsoft.Default'
  }
}

resource project 'Microsoft.CognitiveServices/accounts/projects@2025-06-01' = {
  parent: openAI
  name: 'chat-learning'
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    displayName: 'Chat learning project'
    description: 'Dedicated passwordless chat sample project'
  }
}

var openAIUserRoleId = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')

resource inferenceAccess 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(openAI.id, principalId, openAIUserRoleId)
  scope: openAI
  properties: {
    principalId: principalId
    roleDefinitionId: openAIUserRoleId
  }
}

// Outputs
output openAIEndpoint string = openAI.properties.endpoint
output openAIName string = openAI.name
output openAIResourceId string = openAI.id
output projectId string = project.id
output projectEndpoint string = 'https://${openAI.name}.services.ai.azure.com/api/projects/${project.name}'
