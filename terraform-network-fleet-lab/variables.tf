variable "region" {
  description = "AWS region for the lab"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Name of the project"
  type        = string
  default     = "network-fleet-lab"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"

  validation {
    condition = contains(
      ["dev", "staging", "prod"],
      var.environment
    )
    error_message = "Environment must be one of: dev, staging, prod"
  }
}

variable "instance_count" {
  description = "Number of EC2 fleet instances to create"
  type        = number
  default     = 2
  validation {
    condition     = var.instance_count >= 1
    error_message = "Instance count must be greater than 0"
  }
}

variable "create_bastion" {
  description = "Whether to create a bastion host"
  type        = bool
  default     = true
}

variable "vpc_cidr" {
  description = "CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "subnet_cidrs" {
  description = "Map of subnet names to CIDR blocks"
  type        = map(string)
  default = {
    web = "10.0.1.0/24"
    app = "10.0.2.0/24"
  }

  validation {
    condition     = length(var.subnet_cidrs) > 0
    error_message = "At least one subnet must be defined in subnet_cidrs"
  }
}

variable "ingress_ports" {
  description = "List of TCP ports allowed by the security group"
  type        = list(number)
  default     = [22, 80, 443]
}