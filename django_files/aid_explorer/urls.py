from django.core.exceptions import ViewDoesNotExist
from django.urls import re_path
from django.views.generic import RedirectView

from explore import views as explore_views
from explore_debug import views as debug_views


def question_missing(request):
   # explore.views.question is commented out in explore/views.py. Django 1.4
   # resolved string view names lazily, so this URL has always returned a 500.
   # Kept that way to avoid changing behavior during the Python 3 upgrade.
   raise ViewDoesNotExist("explore.views.question")


urlpatterns = [
    re_path(r'^$', explore_views.home, name='home'),
    re_path(r'^explore/(?P<app_type>[a-z_]+)/(?P<entity_id>\d+)/$', explore_views.explore),
    re_path(r'^explore/static/(?P<app_type>[a-z_]+)/(?P<entity_id>\d+)/(?P<plot_type>[a-z_]+)/(?P<target_id>[A-za-z0-9]+)/$', explore_views.static),
    re_path(r'^explore/(?P<app_type>[a-z_]+)/(?P<entity_id>\d+)/(?P<data_type>[a-z_]+)/(?P<target_id>[A-za-z0-9]+)/$', explore_views.get_data),
    re_path(r'^about/$', RedirectView.as_view(url='/about/self/', permanent=True)),
    re_path(r'^about/(?P<about_type>[a-z_]+)/$', explore_views.about),
    re_path(r'^question/$', question_missing),

    re_path(r'^debug/$', debug_views.home, name='home'),
    re_path(r'^debug/explore/(?P<app_type>[a-z_]+)/(?P<entity_id>\d+)/$', debug_views.explore),
    re_path(r'^debug/explore/static/(?P<app_type>[a-z_]+)/(?P<entity_id>\d+)/(?P<plot_type>[a-z_]+)/(?P<target_id>[A-za-z0-9]+)/$', debug_views.static),
    re_path(r'^debug/explore/(?P<app_type>[a-z_]+)/(?P<entity_id>\d+)/(?P<data_type>[a-z_]+)/(?P<target_id>[A-za-z0-9]+)/$', debug_views.get_data),
    re_path(r'^debug/about/$', RedirectView.as_view(url='/debug/about/self/', permanent=True)),
    re_path(r'^debug/about/(?P<about_type>[a-z_]+)/$', debug_views.about),
    re_path(r'^debug/question/$', debug_views.question),
]
