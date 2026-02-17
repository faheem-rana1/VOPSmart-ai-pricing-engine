resource "random_string" "suffix" {
  length  = 6
  upper   = false
  special = false
}

locals {
  name_prefix = "${var.project_name}-${var.environment}-${random_string.suffix.result}"
}

resource "azurerm_resource_group" "rg" {
  name     = "${local.name_prefix}-rg"
  location = var.location
}

# App Service Plan
resource "azurerm_service_plan" "plan" {
  name                = "${local.name_prefix}-plan"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  os_type             = "Linux"
  sku_name            = var.app_sku
}

# Linux Web App for FastAPI (container optional; using python runtime here as baseline)
resource "azurerm_linux_web_app" "api" {
  name                = "${local.name_prefix}-api"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  service_plan_id     = azurerm_service_plan.plan.id

  site_config {
    application_stack {
      python_version = "3.11"
    }
  }

  app_settings = {
    "WEBSITES_PORT" = "8000"
  }
}

# Key Vault (secrets in production)
resource "azurerm_key_vault" "kv" {
  name                       = "${replace(local.name_prefix, "-", "")}kv"
  location                   = azurerm_resource_group.rg.location
  resource_group_name        = azurerm_resource_group.rg.name
  tenant_id                  = data.azurerm_client_config.current.tenant_id
  sku_name                   = "standard"
  purge_protection_enabled   = false
  soft_delete_retention_days = 7
}

data "azurerm_client_config" "current" {}

# Azure SQL
resource "azurerm_mssql_server" "sql" {
  name                         = "${local.name_prefix}-sql"
  resource_group_name          = azurerm_resource_group.rg.name
  location                     = azurerm_resource_group.rg.location
  version                      = "12.0"
  administrator_login          = var.sql_admin_login
  administrator_login_password = var.sql_admin_password
}

resource "azurerm_mssql_database" "db" {
  name           = "${local.name_prefix}-db"
  server_id      = azurerm_mssql_server.sql.id
  sku_name       = "Basic"
  zone_redundant = false
}

output "resource_group" {
  value = azurerm_resource_group.rg.name
}

output "api_url" {
  value = "https://${azurerm_linux_web_app.api.default_hostname}"
}

output "key_vault_name" {
  value = azurerm_key_vault.kv.name
}

output "sql_server_name" {
  value = azurerm_mssql_server.sql.name
}

output "sql_database_name" {
  value = azurerm_mssql_database.db.name
}
