from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def lista_pedidos(request):
    return HttpResponse("Lista de pedidos")

def detalhe_pedido(request, id):
    return HttpResponse(f"Detalhes do pedido {id}")