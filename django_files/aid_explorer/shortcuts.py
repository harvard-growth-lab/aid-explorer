from django.http import HttpResponse
from django.template.loader import render_to_string


def render_to_response(template_name, context=None):
   """Same behavior as Django 1.4's render_to_response (removed in Django 3.0):
   renders without a request, so no context processors run."""
   return HttpResponse(render_to_string(template_name, context))
