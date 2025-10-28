from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def lista_clientes(request):
    return HttpResponse("Lista de clientes")

def detalhe_cliente(request, id):
    return HttpResponse(f"Detalhes do cliente {id}")
