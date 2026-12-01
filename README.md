# Aid Explorer

## by the Growth Lab at Harvard's Center for International Development 

This package is part of Harvard Growth Lab’s portfolio of software packages, digital products and interactive data visualizations. To browse our entire portfolio, please visit The Viz Hub at [growthlab.app](https://growthlab.app). To learn more about our research, please visit [Harvard Growth Lab’s home page](https://growthlab.hks.harvard.edu/).

# About

- Link: https://aidxp.growthlab-dev.com/ (ECS Fargate). Previously http://aidxp.cid-labs.com/ on EC2.
- The person who knows the most about the Aid Explorer code is Michele Coscia.
- It runs as a container on Amazon ECS Fargate (see below). The previous EC2 deployment used the ansible role in the archived atlas-playbooks repo (`roles/aidxp`); everything it configured is now handled by the container image or ECS.

# Container / Amazon ECS

The repo builds a single self-contained image (Python 3.14, Django 5.2 LTS, gunicorn). The app was originally written for Python 2.7 / Django 1.4.5 and was upgraded without functional changes; the old ansible/EC2 deploy above targets the Python 2 version and no longer applies. The SQLite database, templates, and static assets are copied into the image. The app only reads the database, so no volume or external DB is needed. Static files under `/media/` are served by WhiteNoise (see `django_files/aid_explorer/wsgi_container.py`).

Build and run locally:

```bash
docker build --platform linux/amd64 -t aid-explorer .
docker run --rm -p 8000:8000 aid-explorer
# open http://localhost:8000/
```

## Deploying

Runs as an ECS Fargate service (cluster `aid-explorer`) behind the shared `growth-lab-prod` Application Load Balancer, routed by host header `aidxp.growthlab-dev.com`. Everything is defined in [deploy/ecs-service.yaml](deploy/ecs-service.yaml) (CloudFormation): task definition, service, target group, listener rule, task security group, log group, and the Route 53 record. Container port `8000`, health check `/`, 0.25 vCPU / 0.5 GB, x86_64.

```bash
aws login --profile <admin-profile> && export AWS_PROFILE=<admin-profile> AWS_REGION=us-east-1
REPO_URI=175502771271.dkr.ecr.us-east-1.amazonaws.com/growth_lab/aid_explorer
TAG=$(git rev-parse --short HEAD)   # commit first

aws ecr get-login-password | docker login --username AWS --password-stdin ${REPO_URI%%/*}
docker buildx build --platform linux/amd64 -t $REPO_URI:$TAG --push .

aws cloudformation deploy --stack-name aid-explorer \
  --template-file deploy/ecs-service.yaml \
  --parameter-overrides ImageTag=$TAG
```

Later deploys repeat the same three steps with the new commit; the circuit breaker rolls back if new tasks fail health checks.

Share links and API examples in the app are hard-coded to `https://aidxp.growthlab-dev.com` (`html/about_data.html`, `html/debug/about_data.html`, `media/aidxp/js/profile.js`, `media/aidxp/js_debug/profile.js`). Update them if the domain changes. `ALLOWED_HOSTS` stays `['*']` because load balancer health checks use the task IP as the host.

Known issues (all present before the Python 3 upgrade):

- `/question/` returns a 500 because the `question` view in `django_files/explore/views.py` is commented out inside a `"""` block. The home page calls this URL.
- Network data (`/explore/network/<n>/network/<type>/`) is cached under a key that omits `<type>`, so concurrent requests for different types can return each other's cached nodes.
