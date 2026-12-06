# Project Structure

This guide describes the main files and directories in AWS Local Lab.

```text
aws-local-lab/
├── README.md
├── README_STRUCTURE.md
├── .gitignore
├── hello.txt
├── aws_local/
│   ├── __init__.py
│   ├── cli.py
│   ├── config.py
│   ├── docker_manager.py
│   ├── health_check.py
│   └── terminal.py
├── floci/
│   └── data/
│       ├── compose.yaml
│       └── data/                 # Persistent Floci state
├── terraform-s3-lab/
│   ├── main.tf
│   ├── network.tf
│   ├── outputs.tf
│   ├── variables.tf
│   ├── .terraform.lock.hcl
│   └── terraform.tfstate*        # Local Terraform state and backup
├── logs/
│   └── .gitkeep
└── .venv/                        # Local Python virtual environment
```

## Python manager: `aws_local/`

- `cli.py` defines the `python -m aws_local.cli` commands: `start`, `stop`,
  `status`, `logs`, `remove`, and `env`.
- `config.py` holds the project paths, Floci Compose file, local endpoint, and
  health-check URL.
- `docker_manager.py` runs Docker Compose operations for the Floci service.
- `health_check.py` waits for Floci's HTTP health endpoint after startup.
- `terminal.py` provides optional colored terminal output.
- `__init__.py` marks `aws_local` as a Python package.

## Floci: `floci/`

- `data/compose.yaml` defines the Floci container, its localhost-only port
  mapping, and its persistent storage mount.
- `data/data/` is the host directory mounted into Floci for emulator state.
  Resource files created here are runtime data and are excluded from Git.

## Terraform lab: `terraform-s3-lab/`

- `main.tf` configures the AWS provider to use Floci and defines the S3 bucket.
- `network.tf` defines the learning VPC, subnets, gateways, route tables, and
  route associations.
- `outputs.tf` exposes IDs and CIDR values after an apply.
- `variables.tf` is the location for Terraform input-variable declarations.
- `.terraform.lock.hcl` records the selected provider version.
- `terraform.tfstate` and its backup record Terraform's local view of the lab.
  They are local runtime files; review a plan before applying if Floci's state
  has been reset or changed.

## Other files

- `README.md` contains setup, run, AWS CLI, and Terraform instructions.
- `.gitignore` excludes local state and generated files, including Floci's
  persisted emulator data.
- `hello.txt` is a small sample file for S3 upload exercises.
- `logs/.gitkeep` keeps the otherwise-empty logs directory in the project.
- `.venv/` is a local Python environment and should not be committed.

## Request flow

```text
Python CLI -> Docker Compose -> Floci -> http://127.0.0.1:4566
                                      ^          ^
                                      |          |
                             Persistent data   AWS CLI / SDK / Terraform
```
