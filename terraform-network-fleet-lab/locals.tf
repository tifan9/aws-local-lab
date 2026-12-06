locals {
  name_prefix = "${var.project_name}-${var.environment}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
  }

  subnet_keys = sort(keys(var.subnet_cidrs))

  bastion_subnet_key = contains(local.subnet_keys, "web") ? "web" : local.subnet_keys[0]
}