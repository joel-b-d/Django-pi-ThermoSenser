from .views import *
from django.urls import path

urlpatterns = [
    path('data/',get_data),
    path('andon/',andon),
]