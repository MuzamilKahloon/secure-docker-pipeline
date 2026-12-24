# Secure Docker Pipeline

## What it does
...

## Pipeline flow
Push → Gitleaks → Docker build → Health test → Trivy scan

## Run locally
docker build -t myapp:v1 .
docker run --rm -p 5000:5000 myapp:v1

## Problems I solved
- Trivy blocked the build (5 HIGH CVEs): ...
- Docker build failed on requirements.txt: ...
- Workflow failed with a YAML error: ...

## Screenshots
...
