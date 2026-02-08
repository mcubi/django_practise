from django.urls import path
from . import views

app_name = 'memillos'

urlpatterns = [
    path('', views.serve_index, name='momazos'),
]