# clientes/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.clientes_list, name='clientes_list'),
    path('nuevo/', views.cliente_create, name='cliente_create'),
    path('editar/<int:pk>/', views.cliente_update, name='cliente_update'),
    path('eliminar/<int:pk>/', views.cliente_delete, name='cliente_delete'),
]
