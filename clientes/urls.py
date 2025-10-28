from django.contrib import admin
from django.urls import path
from clientes import views

urlpatterns = [
    path('', views.lista_clientes, name='lista_clientes'),
    path('<int:id>/', views.detalhe_cliente, name='detalhe_cliente'),
]
