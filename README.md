## Deployment Strategy

This project uses an automated **Blue-Green Deployment** strategy on AWS EC2, with Nginx acting as a reverse proxy.

Two application environments run simultaneously:

- **Blue:** Application runs on port `8002`.
- **Green:** Application runs on port `8003`.

During deployment, GitHub Actions:

1. Runs automated tests using `pytest`.
2. Builds a Docker image and pushes it to Amazon ECR.
3. Connects to the EC2 instance through SSH.
4. Identifies the inactive environment.
5. Pulls and starts the new application version in that environment.
6. Performs a health check before switching traffic.
7. Updates the Nginx upstream to route traffic to the new version.

The previous application environment remains running, allowing it to continue serving traffic during deployment and providing a fallback if the new version fails its health check.

This approach helps minimize downtime and makes deployments safer.
