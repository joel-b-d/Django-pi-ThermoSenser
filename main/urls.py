from .views import *
from django.urls import path

urlpatterns = [
    path('data/',recieve_get),
    path('',andon),
    path('sender/',send_post),
    path('history/',history_data),
]