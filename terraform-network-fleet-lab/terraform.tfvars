
region       = "us-east-1"
project_name = "network-fleet-lab"
environment  = "dev"

instance_count = 2
create_bastion = false

vpc_cidr = "10.0.0.0/16"

subnet_cidrs = {
  web = "10.0.1.0/24"
  app = "10.0.2.0/24"
}

ingress_ports = [22, 80, 443]
