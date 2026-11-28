# AWS Local Lab

A Python-based Docker management utility for running AWS Emulator locally.

The purpose of this project is to provide a lightweight, repeatable environment for learning and experimenting with AWS services without creating actual AWS cloud resources.

## 1. Overview

AWS Local Lab automates the lifecycle of AWS Emulator using Python and Docker.

Instead of manually building images, starting containers, configuring AWS CLI, and stopping Docker processes, this project provides a simple command-line interface.

### Features

- Automated Docker image building.
- Container lifecycle management.
- Container status monitoring.
- Emulator health checks.
- AWS CLI environment configuration.
- Container logs inspection.
- Explicit container cleanup.
- Local-only network access.

### Architecture

```text
Developer
    |
    v
Python CLI
    |
    v
Docker Manager
    |
    v
Docker Engine
    |
    v
AWS Emulator Container
    |
    v
Local AWS API Endpoint
https://127.0.0.1:9297
    |
    v
AWS CLI / AWS SDK
    |
    v
S3 | DynamoDB | SQS
```

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Automation and orchestration |
| Docker | Containerization |
| AWS Emulator | Local AWS API emulation |
| AWS CLI | Interacting with AWS services |
| Amazon Linux 2023 | Container base image |

## 3. Project Structure

```text
aws-local-lab/
│
├── Dockerfile
├── README.md
├── .gitignore
│
├── aws_local/
│   ├── __init__.py
│   ├── config.py
│   ├── cli.py
│   ├── docker_manager.py
│   └── health_check.py
│
├── logs/
│   └── .gitkeep
│
└── .venv/
```

### Module Responsibilities

- `cli.py`: Provides the command-line interface.
- `docker_manager.py`: Handles Docker operations.
- `health_check.py`: Checks emulator readiness.
- `config.py`: Centralizes application configuration.

## 4. Prerequisites

Make sure the following tools are installed:

- macOS with an Intel processor.
- Python 3.
- Docker Desktop.
- AWS CLI.

Verify the installations:

```bash
python3 --version
docker --version
aws --version
```

Ensure Docker Desktop is running before executing the application.

## 5. Installation

Clone the repository or navigate to the project directory.

### Create a virtual environment

```bash
python3 -m venv .venv
```

### Activate the environment

```bash
source .venv/bin/activate
```

### Build the Docker image

```bash
python -m aws_local.cli build
```

This builds the AWS Emulator image using the Dockerfile.

## 6. Usage

All operations are managed through the Python CLI.

### Build

```bash
python -m aws_local.cli build
```

Builds the Docker image.

### Start

```bash
python -m aws_local.cli start
```

Starts the AWS Emulator container and waits for the health check.

### Check status

```bash
python -m aws_local.cli status
```

Displays the current container status.

### View logs

```bash
python -m aws_local.cli logs
```

Displays the latest container logs.

### Stop

```bash
python -m aws_local.cli stop
```

Stops the running container.

### Remove

```bash
python -m aws_local.cli remove
```

Removes the managed container.

### Configure AWS CLI

```bash
eval "$(python -m aws_local.cli env)"
```

Configures the current terminal session to communicate with AWS Emulator.

## 7. AWS CLI Configuration

AWS Emulator exposes a local HTTPS endpoint:

```text
https://127.0.0.1:9297
```

The emulator generates its own credentials and certificates.

The Python utility configures the following environment variables:

| Variable | Purpose |
|---|---|
| AWS_ENDPOINT_URL | Local AWS API endpoint |
| AWS_SHARED_CREDENTIALS_FILE | Emulator credentials |
| AWS_CONFIG_FILE | Emulator configuration |
| AWS_CA_BUNDLE | Emulator CA certificate |
| AWS_EC2_METADATA_DISABLED | Disables EC2 metadata lookup |
| AWS_DISABLE_HOST_PREFIX_INJECTION | Disables host prefix injection |
| AWS_REGION | Default AWS region |
| AWS_DEFAULT_REGION | Default AWS region |

### Verify the connection

```bash
aws sts get-caller-identity
```

Expected account ID:

```text
000000000000
```

Always verify the account ID before creating AWS resources.

## 8. Experimenting with AWS Services

Once the emulator is running and AWS CLI is configured, you can experiment with supported services.

### Amazon S3

Create a bucket:

```bash
aws s3api create-bucket \
  --bucket my-local-bucket
```

List buckets:

```bash
aws s3api list-buckets
```

Upload a file:

```bash
echo "Hello from AWS Emulator!" > hello.txt

aws s3 cp hello.txt s3://my-local-bucket/
```

### Amazon DynamoDB

Create a table:

```bash
aws dynamodb create-table \
  --table-name Users \
  --attribute-definitions AttributeName=userId,AttributeType=S \
  --key-schema AttributeName=userId,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST
```

List tables:

```bash
aws dynamodb list-tables
```

### Amazon SQS

Create a queue:

```bash
aws sqs create-queue \
  --queue-name orders-queue
```

List queues:

```bash
aws sqs list-queues
```

## 9. Lifecycle and Data Persistence

AWS Emulator stores its service resources in memory.

This means:

- S3 buckets and objects are temporary.
- DynamoDB tables and records are temporary.
- SQS queues and messages are temporary.
- Stopping the emulator loses the resources created during that session.

The local emulator configuration directory is:

```text
~/.aws/emulator/
```

This directory contains configuration files and certificates generated by the emulator.

The container lifecycle and emulator data lifecycle should be treated separately.

## 10. Security Considerations

- The emulator endpoint is bound to `127.0.0.1`.
- Docker runs the emulator as a non-root user.
- The container has a 2 GB memory limit.
- The emulator uses locally generated credentials and certificates.
- The AWS CLI must be configured explicitly before experimentation.
- Never assume a request is local without verifying its endpoint and account ID.
- Avoid running experiments with production AWS credentials.

## 11. Limitations

AWS Emulator is intended for development, learning, and testing.

It does not provide a complete implementation of every AWS service or guarantee identical behavior to the actual AWS cloud.

IAM behavior and certain service features may differ from real AWS.

Always validate important integrations against actual AWS before production deployment.

## 12. Future Improvements

Potential improvements for future versions:

- [ ] Automated unit tests using pytest.
- [ ] Automated S3 testing scenarios.
- [ ] Automated DynamoDB testing scenarios.
- [ ] Automated SQS testing scenarios.
- [ ] Python SDK integration using Boto3.
- [ ] Improved startup failure handling.
- [ ] Structured logging.
- [ ] Environment-based configuration.
- [ ] Docker health monitoring.
- [ ] Automated cleanup.
- [ ] CI/CD integration.

---

**Project Goal:** Build a reusable local AWS development environment that makes experimenting with AWS services simple, automated, and repeatable.

**Status:** Initial Docker image successfully built. Container lifecycle automation and AWS service experiments are the next milestones.