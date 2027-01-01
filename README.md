# Python Flask CI/CD Pipeline with AWS and Blue-Green Deployment

## Project Overview

A DevOps project that automates the testing, containerization, and deployment of a Python Flask application using GitHub Actions, Docker, AWS ECR, and AWS EC2.

The project implements an automated CI/CD pipeline with Blue-Green Deployment and Nginx reverse proxy to minimize downtime and provide safer application releases.

## Architecture

```text
Developer
    |
    | Git Push
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    +---- Run Pytest
    |
    +---- Build Docker Image
    |
    +---- Push Image
    |        |
    |        v
    |     Amazon ECR
    |
    v
SSH Deployment to AWS EC2
    |
    v
Identify Inactive Environment
    |
    +-------------------+
    |                   |
    v                   v
 Blue Environment   Green Environment
 Port 8002          Port 8003
    |                   |
    +---------+---------+
              |
        Health Check
              |
              v
       Nginx Reverse Proxy
              |
              v
          Application
```

## Technologies Used

| Category | Technologies |
|---|---|
| Application | Python, Flask |
| Testing | Pytest |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Containerization | Docker |
| Container Registry | Amazon ECR |
| Cloud Infrastructure | AWS EC2 |
| Authentication | GitHub Actions OIDC, IAM Role |
| Reverse Proxy | Nginx |
| Deployment Strategy | Blue-Green Deployment |
| Operating System | Ubuntu |

## CI/CD Pipeline

The pipeline automates the following stages:

1. **Source Control:** Developer pushes code to the GitHub repository.
2. **Continuous Integration:** GitHub Actions installs dependencies and runs pytest.
3. **Docker Build:** Builds a Docker image after successful tests.
4. **Image Publishing:** Pushes the image to Amazon ECR using GitHub Actions OIDC authentication.
5. **Deployment:** Connects to AWS EC2 through SSH and pulls the latest image.
6. **Health Validation:** Checks the newly deployed application before switching traffic.
7. **Traffic Switching:** Updates the Nginx upstream to direct traffic to the new environment.

## Deployment Strategy

This project uses automated **Blue-Green Deployment** on AWS EC2, with Nginx acting as a reverse proxy.

Two application environments run simultaneously:

- **Blue:** Application runs on port `8002`.
- **Green:** Application runs on port `8003`.

During deployment, the inactive environment receives the new application version. After successful health validation, Nginx switches traffic to the new environment.

The previous application environment remains running as a fallback, helping minimize downtime and making deployments safer.

## Health Checks and Failure Handling

- Performs application health checks before switching traffic.
- Removes the newly deployed container if health validation fails.
- Keeps the previous active environment running.
- Preserves the existing Nginx routing when the new version fails health validation.
- Stops the deployment pipeline when health validation fails.

## AWS Infrastructure

- **EC2:** Hosts the Docker containers and Nginx reverse proxy.
- **ECR:** Stores versioned Docker images.
- **IAM:** Provides permissions for EC2 and GitHub Actions.
- **OIDC:** Allows GitHub Actions to authenticate with AWS without storing long-lived AWS access keys.

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application homepage |
| `/health` | Application health check |
| `/api/users` | Users API |
| `/api/status` | Application status |
| `/api/info` | Application and deployment information |

## Key Features

- Automated CI/CD pipeline.
- Automated Python testing.
- Docker image versioning using Git commit SHA.
- AWS ECR image management.
- Secure AWS authentication using OIDC.
- Automated EC2 deployment.
- Nginx reverse proxy.
- Blue-Green deployment with traffic switching.
- Health-check-based deployment protection.

## Project Outcomes

Successfully implemented and verified:

- Automated deployment from GitHub Actions to AWS EC2.
- Blue-to-Green and Green-to-Blue deployment switching.
- Application health validation.
- Failed-container cleanup simulation.
- Continued availability of the previous production environment during the simulated failure.

## Future Improvements

- Add monitoring with Prometheus and Grafana.
- Add centralized logging.
- Add HTTPS using an SSL certificate.
- Add automated deployment notifications.
- Test the complete GitHub Actions failure and rollback path.

## Author

Developed as a hands-on DevOps portfolio project to practice CI/CD automation, Docker, AWS, and deployment strategies.
