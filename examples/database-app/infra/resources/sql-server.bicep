param name string
param location string
param tags object = {}
param administratorId string
param administratorType string
param tenantId string
param clientIp string

resource sqlServer 'Microsoft.Sql/servers@2023-08-01' = {
  name: name
  location: location
  tags: tags
  properties: {
    administrators: {
      administratorType: 'ActiveDirectory'
      principalType: administratorType
      login: 'database-app-deployer'
      sid: administratorId
      tenantId: tenantId
      azureADOnlyAuthentication: true
    }
    version: '12.0'
    minimalTlsVersion: '1.2'
    publicNetworkAccess: 'Enabled'
  }
}

// Teaching shortcut: permits Azure-originated traffic, not just this application.
resource azureFirewallRule 'Microsoft.Sql/servers/firewallRules@2023-08-01' = {
  parent: sqlServer
  name: 'AllowAzureServices'
  properties: {
    startIpAddress: '0.0.0.0'
    endIpAddress: '0.0.0.0'
  }
}

resource bootstrapFirewallRule 'Microsoft.Sql/servers/firewallRules@2023-08-01' = {
  parent: sqlServer
  name: 'DeveloperBootstrap'
  properties: {
    startIpAddress: clientIp
    endIpAddress: clientIp
  }
}

output name string = sqlServer.name
output fullyQualifiedDomainName string = sqlServer.properties.fullyQualifiedDomainName
