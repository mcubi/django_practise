from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('status', views.get_server_status, name='server_status'),
    path('errors', views.get_errors, name='server_errors'), # access to errors
    path('error/<int:code>/', views.get_error_from_code, name='errors'), # access to an specific error
    path('create', views.create_error, name='create_error'), # publishing errors
    path('update/<int:code>/', views.object_update, name='update_error') # changing errors
]