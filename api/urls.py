from .views import *
from django.urls import path

urlpatterns = [
    path('temp_rec/',get_data),
]