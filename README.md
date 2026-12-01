# Aid Explorer

## by the Growth Lab at Harvard's Center for International Development 

This package is part of Harvard Growth Lab’s portfolio of software packages, digital products and interactive data visualizations. To browse our entire portfolio, please visit The Viz Hub at [growthlab.app](https://growthlab.app). To learn more about our research, please visit [Harvard Growth Lab’s home page](https://growthlab.cid.harvard.edu/).

# About

- Link: http://aidxp.cid-labs.com/
- The person who knows the most about the Aid Explorer code is Michele Coscia.
- The deployment code is in the old ansible deploy scripts: https://github.com/cid-harvard/atlas-playbooks/blob/master/roles/aidxp/tasks/main.yml
- It's hosted on EC2 - perhaps it could be moved to Elastic Beanstalk to make maintenance a bit more easy, and we can move the ansible script to be an .ebextensions one.

# Container / Amazon ECS Express Mode

The repo builds a single self-contained image (Python 2.7, Django 1.4.5, gunicorn). The SQLite database, templates, and static assets are copied into the image. The app only reads the database, so no volume or external DB is needed. Static files under `/media/` are served by WhiteNoise (see `django_files/aid_explorer/wsgi_container.py`).

Build and run locally:

```bash
docker build --platform linux/amd64 -t aid-explorer .
docker run --rm -p 8000:8000 aid-explorer
# open http://localhost:8000/
```

Settings to use when creating the ECS Express Mode service:

| Setting | Value |
| --- | --- |
| Container port | `8000` |
| Health check path | `/` |
| CPU / memory | `0.25 vCPU` / `0.5 GB` is enough |
| CPU architecture | x86_64 (build with `--platform linux/amd64`) |
| Environment variables / secrets | none required |

Known issue: `/question/` returns a 500 because the `question` view in `django_files/explore/views.py` is commented out inside a `"""` block. This is unrelated to the container setup.
