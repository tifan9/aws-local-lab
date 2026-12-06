data "aws_ami" "amazon_linux" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-2.0.20230404.0-x86_64-gp2"]
  }
}

resource "aws_vpc" "main" {
  cidr_block = var.vpc_cidr

  tags = merge(
    local.common_tags,
    {
      Name = "${local.name_prefix}-vpc"
    }
  )
}



resource "aws_subnet" "subnets" {
  for_each = var.subnet_cidrs

  vpc_id     = aws_vpc.main.id
  cidr_block = each.value

  tags = merge(
    local.common_tags,
    {
      Name = "${local.name_prefix}-${each.key}-subnet"
    }
  )
}

resource "aws_security_group" "main" {
  name        = "${local.name_prefix}-sg"
  description = "Security group for the server fleet"
  vpc_id      = aws_vpc.main.id

  dynamic "ingress" {
    for_each = var.ingress_ports

    content {
      from_port   = ingress.value
      to_port     = ingress.value
      protocol    = "tcp"
      cidr_blocks = ["127.0.0.1/32"]
    }
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = merge(
    local.common_tags,
    {
      Name = "${local.name_prefix}-sg"
    }
  )

  lifecycle {
    create_before_destroy = true
  }
}



resource "aws_instance" "fleet" {
  count = var.instance_count

  ami           = data.aws_ami.amazon_linux.id
  instance_type = "t2.micro"

  subnet_id = aws_subnet.subnets[
    local.subnet_keys[count.index % length(local.subnet_keys)]
  ].id

  vpc_security_group_ids = [
    aws_security_group.main.id
  ]

  tags = merge(
    local.common_tags,
    {
      Name = "${local.name_prefix}-server-${count.index + 1}"
    }
  )
}

resource "aws_instance" "bastion" {
  count = var.create_bastion ? 1 : 0

  ami           = data.aws_ami.amazon_linux.id
  instance_type = "t2.micro"

  subnet_id = aws_subnet.subnets[
    local.bastion_subnet_key
  ].id

  vpc_security_group_ids = [
    aws_security_group.main.id
  ]

  tags = merge(
    local.common_tags,
    {
      Name = "${local.name_prefix}-bastion"
    }
  )
}

