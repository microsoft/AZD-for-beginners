targetScope = 'subscription'

@minLength(1)
@maxLength(64)
@description('Name of the environment which is used to generate a short unique hash used in all resources.')
param environmentName string

@minLength(1)
@description('Primary location for all resources')
param location string

@description('Object ID of the signed-in deployer, used as the SQL Entra administrator.')
param principalId string

@allowed(['User', 'ServicePrincipal'])
param principalType string = 'User'

@description('Your public IPv4 address, for administrative bootstrap only. Never use 0.0.0.0.')
@minLength(7)
param sqlClientIp string

var abbrs = loadJsonContent('./abbreviations.json')
var resourceToken = toLower(uniqueString(subscription().id, environmentName, location))
var tags = { 'azd-env-name': environmentName }

// Organize resources in a resource group
resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: '${abbrs.resourcesResourceGroups}${environmentName}'
  location: location
  tags: tags
}

// SQL Server
module sqlServer './resources/sql-server.bicep' = {
  name: 'sql-server'
  scope: rg
  params: {
    name: '${abbrs.sqlServers}${resourceToken}'
    location: location
    tags: tags
    administratorId: principalId
    administratorType: principalType
    tenantId: tenant().tenantId
    clientIp: sqlClientIp
  }
}

// SQL Database
module sqlDatabase './resources/sql-database.bicep' = {
  name: 'sql-database'
  scope: rg
  params: {
    name: '${abbrs.sqlServersDatabases}${resourceToken}'
    location: location
    tags: tags
    sqlServerName: sqlServer.outputs.name
  }
}

// App Service Plan
module appServicePlan './resources/app-service-plan.bicep' = {
  name: 'app-service-plan'
  scope: rg
  params: {
    name: '${abbrs.webServerFarms}${resourceToken}'
    location: location
    tags: tags
    sku: {
      name: 'B1'
      tier: 'Basic'
      size: 'B1'
      family: 'B'
      capacity: 1
    }
  }
}

// Application Insights
module appInsights './resources/app-insights.bicep' = {
  name: 'app-insights'
  scope: rg
  params: {
    name: '${abbrs.insightsComponents}${resourceToken}'
    location: location
    tags: tags
  }
}

module identityRegistry './resources/identity-registry.bicep' = {
  name: 'identity-registry'
  scope: rg
  params: {
    name: resourceToken
    location: location
    tags: tags
    principalId: principalId
    principalType: principalType
  }
}

// Web App
module webApp './resources/web-app.bicep' = {
  name: 'web-app'
  scope: rg
  params: {
    name: '${abbrs.webSitesAppService}${resourceToken}'
    location: location
    tags: tags
    appServicePlanId: appServicePlan.outputs.id
    appInsightsConnectionString: appInsights.outputs.connectionString
    sqlServer: sqlServer.outputs.fullyQualifiedDomainName
    sqlDatabase: sqlDatabase.outputs.name
    identityId: identityRegistry.outputs.identityId
    identityClientId: identityRegistry.outputs.clientId
    registryEndpoint: identityRegistry.outputs.registryEndpoint
  }
}

// Outputs
output AZURE_LOCATION string = location
output AZURE_RESOURCE_GROUP string = rg.name
output WEB_APP_NAME string = webApp.outputs.name
output WEB_APP_URI string = webApp.outputs.uri
output SQL_SERVER_NAME string = sqlServer.outputs.name
output SQL_DATABASE_NAME string = sqlDatabase.outputs.name
output SQL_SERVER string = sqlServer.outputs.fullyQualifiedDomainName
output SQL_DATABASE string = sqlDatabase.outputs.name
output WEB_IDENTITY_PRINCIPAL_ID string = identityRegistry.outputs.identityPrincipalId
output WEB_IDENTITY_CLIENT_ID string = identityRegistry.outputs.clientId
output AZURE_CONTAINER_REGISTRY_ENDPOINT string = identityRegistry.outputs.registryEndpoint
