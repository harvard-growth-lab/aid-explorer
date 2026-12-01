# Legacy app: Django 1.4 requires Python 2.7.
FROM python:2.7.18-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /srv/aidxp

COPY requirements-container.txt .
RUN pip install --no-cache-dir -r requirements-container.txt

# settings_local.py expects code under /srv/aidxp and resolves the
# relative SQLite path from the working directory.
COPY aidxp_db.sqlite3 ./
COPY html ./html
COPY media ./media
COPY django_files ./django_files

RUN useradd --system --no-create-home aidxp && chown -R aidxp /srv/aidxp
USER aidxp

EXPOSE 8000
CMD ["gunicorn", "--pythonpath", "/srv/aidxp/django_files", \
     "--bind", "0.0.0.0:8000", "--workers", "3", \
     "--access-logfile", "-", "--error-logfile", "-", \
     "aid_explorer.wsgi_container:application"]
