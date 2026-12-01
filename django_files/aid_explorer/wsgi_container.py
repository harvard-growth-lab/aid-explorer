# WSGI entry point for the container image.
# Wraps the Django app with WhiteNoise so /media/ static assets are served
# without nginx (Django 1.4 does not serve static files when DEBUG=False).
from aid_explorer.wsgi import application as django_application
from django.conf import settings
from whitenoise import WhiteNoise

application = WhiteNoise(
    django_application,
    root=settings.PREFIX + '/media',
    prefix='media/',
    max_age=900,  # matches the old nginx "expires 15m" for /media/
)
