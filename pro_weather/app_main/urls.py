from django.urls import path
from app_main.views import *


urlpatterns = [
    path('', Index.as_view(), name='index'),
]