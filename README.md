# AWS Local Lab

A Python command-line wrapper for running [Floci](https://floci.io/aws/), a
local AWS emulator, with Docker Compose. AWS API requests use
`http://127.0.0.1:4566`; no AWS account or cloud resources are needed.

See [README_STRUCTURE.md](README_STRUCTURE.md) for a guide to the project files
and directories.

## Prerequisites

- Python 3
- Docker Desktop with Docker Compose
- AWS CLI (for AWS service experiments)
- Terraform (for the Terraform lab)

Make sure Docker Desktop is running before using the commands below.

## Start Floci

The Compose configuration is in `floci/data/compose.yaml`.

```bash
python -m aws_local.cli start
python -m aws_local.cli status
```

The start command launches Floci and waits for its health endpoint. The service
is bound to localhost only. Emulator state is stored in `floci/data/data` and
survives container restarts. The Compose service mounts the Docker socket for
container-backed services, so run only a trusted Floci image.

Other lifecycle commands:

```bash
python -m aws_local.cli logs
python -m aws_local.cli stop
python -m aws_local.cli start
python -m aws_local.cli remove
```

`remove` removes the container but keeps the persisted state. The Compose file
uses the official `floci/floci:latest` image.

## Configure the AWS CLI

Export the local endpoint and Floci's test credentials into the current shell:

```bash
eval "$(python -m aws_local.cli env)"
aws sts get-caller-identity
```

The expected account ID is `000000000000`. The environment command unsets
existing AWS profiles and credential-file overrides so requests use Floci.

Try S3:

```bash
aws s3 mb s3://my-local-bucket
aws s3 ls
aws s3 cp hello.txt s3://my-local-bucket/
```

## Terraform lab

From the project root, start Floci and load its environment in the same shell
before running Terraform. This clears stale AWS profile and CA bundle overrides
from the previous emulator:

```bash
python -m aws_local.cli start
eval "$(python -m aws_local.cli env)"
cd terraform-s3-lab
terraform init
terraform apply
```

The AWS provider is configured to send S3, STS, and EC2 requests to Floci on
port 4566.

## Direct Docker Compose usage

You can also manage Floci without the Python wrapper:

```bash
docker compose -f floci/data/compose.yaml up -d
docker compose -f floci/data/compose.yaml logs -f
docker compose -f floci/data/compose.yaml down
```

See the [Floci AWS quickstart](https://floci.io/aws/#quickstart) for service
coverage and additional usage.
