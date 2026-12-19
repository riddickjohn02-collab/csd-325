
# URL configuration for the Cuevas application.

from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
]
