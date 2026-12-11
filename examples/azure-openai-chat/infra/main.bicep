targetScope = 'subscription'

@minLength(1)
@maxLength(40)
@description('Name of the environment')
param environmentName string

@minLength(1)
@description('Primary location for all resources')
param location string

@description('OpenAI model deployment name')
param openAIModelName string = 'gpt-6.1-sol'

@description('OpenAI model version')
param openAIModelVersion string = '2026-09-29'

@description('OpenAI deployment capacity units; quota mapping depends on model and SKU')
@minValue(1)
param openAICapacity int = 10

@description('Id of the user or app to assign application roles')
@minLength(1)
param principalId string

// Generate unique resource names
var resourceToken = toLower(uniqueString(subscription().id, environmentName, location))
var tags = { 'azd-env-name': environmentName }

// Create resource group
resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

// Deploy Azure OpenAI
module openAI './resources/openai.bicep' = {
  name: 'openai'
  scope: rg
  params: {
    location: location
    environmentName: environmentName
    resourceToken: resourceToken
    modelName: openAIModelName
    modelVersion: openAIModelVersion
    capacity: openAICapacity
    principalId: principalId
    tags: tags
  }
}

// Outputs for azd
output AZURE_LOCATION string = location
output AZURE_RESOURCE_GROUP string = rg.name
output AZURE_OPENAI_ENDPOINT string = openAI.outputs.openAIEndpoint
output AZURE_OPENAI_NAME string = openAI.outputs.openAIName
output AZURE_OPENAI_MODEL string = openAIModelName
output AZURE_OPENAI_RESOURCE_ID string = openAI.outputs.openAIResourceId
output AZURE_AI_PROJECT_ENDPOINT string = openAI.outputs.projectEndpoint
output AZURE_AI_PROJECT_ID string = openAI.outputs.projectId
