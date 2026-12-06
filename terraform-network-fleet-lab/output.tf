
output "vpc_id" {
  description = "ID of the VPC"
  value       = aws_vpc.main.id
}

output "subnet_ids" {
  description = "Subnet IDs mapped by subnet name"
  value = {
    for name, subnet in aws_subnet.subnets :
    name => subnet.id
  }
}

output "instance_ids" {
  description = "IDs of the EC2 fleet instances"
  value       = aws_instance.fleet[*].id
}

output "bastion_instance_ids" {
  description = "IDs of optional bastion instances"
  value       = aws_instance.bastion[*].id
}
