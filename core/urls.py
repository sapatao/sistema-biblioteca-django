from django.urls import path
from . import views

urlpatterns = [
    path('', views.sistema_biblioteca, name='sistema_biblioteca'),
]