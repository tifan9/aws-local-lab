
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "= 6.22.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"

  # Use Floci's single local HTTP endpoint.
  endpoints {
    s3  = "http://127.0.0.1:4566"
    sts = "http://127.0.0.1:4566"
    ec2 = "http://127.0.0.1:4566"
  }

  s3_use_path_style = true
}

resource "aws_s3_bucket" "learning_bucket" {
  bucket = "terraform-local-lab-002"
}

output "bucket_name" {
  value = aws_s3_bucket.learning_bucket.bucket
}
