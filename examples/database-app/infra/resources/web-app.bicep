param name string
param location string
param tags object = {}
param appServicePlanId string
@secure()
param appInsightsConnectionString string
param sqlServer string
param sqlDatabase string
param identityId string
param identityClientId string
param registryEndpoint string

resource webApp 'Microsoft.Web/sites@2022-03-01' = {
  name: name
  location: location
  tags: union(tags, { 'azd-service-name': 'web' })
  kind: 'app,linux,container'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${identityId}': {}
    }
  }
  properties: {
    serverFarmId: appServicePlanId
    httpsOnly: true
    siteConfig: {
      // azd deploy replaces this placeholder with the image it builds and pushes.
      linuxFxVersion: 'DOCKER|${registryEndpoint}/database-app:pending'
      acrUseManagedIdentityCreds: true
      acrUserManagedIdentityID: identityClientId
      alwaysOn: true
      healthCheckPath: '/health'
      ftpsState: 'Disabled'
      minTlsVersion: '1.2'
      appSettings: [
        {
          name: 'APPLICATIONINSIGHTS_CONNECTION_STRING'
          value: appInsightsConnectionString
        }
        {
          name: 'SQL_SERVER'
          value: sqlServer
        }
        {
          name: 'SQL_DATABASE'
          value: sqlDatabase
        }
        {
          name: 'AZURE_CLIENT_ID'
          value: identityClientId
        }
        {
          name: 'DOCKER_REGISTRY_SERVER_URL'
          value: 'https://${registryEndpoint}'
        }
        {
          name: 'WEBSITES_PORT'
          value: '8000'
        }
        {
          name: 'WEBSITES_ENABLE_APP_SERVICE_STORAGE'
          value: 'false'
        }
        {
          name: 'OTEL_SERVICE_NAME'
          value: 'database-app-web'
        }
      ]
    }
  }
}

output id string = webApp.id
output name string = webApp.name
output uri string = 'https://${webApp.properties.defaultHostName}'
