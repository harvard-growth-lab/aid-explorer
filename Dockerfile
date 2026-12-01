FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /srv/aidxp

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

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
     "--access-logfile", "-", "--error-logfile", "-", "--no-control-socket", \
     "aid_explorer.wsgi_container:application"]
