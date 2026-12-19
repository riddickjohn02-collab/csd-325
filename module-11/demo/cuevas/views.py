
# Name: Robert Cuevas
# Date: December 8, 2026
# Assignment: Module 11.2 - Django Basics
# Purpose: Display a personalized greeting in Django.

from django.http import HttpResponse


def home(request):
    return HttpResponse("Cuevas says Hello!")
