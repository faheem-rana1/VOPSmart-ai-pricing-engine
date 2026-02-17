variable "project_name" {
  type        = string
  description = "Short project name (letters/numbers)"
}

variable "environment" {
  type        = string
  description = "Environment name (dev/qa/prod)"
  default     = "dev"
}

variable "location" {
  type        = string
  description = "Azure region"
  default     = "eastus"
}

variable "app_sku" {
  type        = string
  description = "App Service Plan SKU"
  default     = "B1"
}

variable "sql_admin_login" {
  type        = string
  description = "SQL admin username"
  default     = "sqladminuser"
}

variable "sql_admin_password" {
  type        = string
  description = "SQL admin password"
  sensitive   = true
}
