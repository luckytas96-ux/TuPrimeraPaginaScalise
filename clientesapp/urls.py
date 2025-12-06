from django.urls import path
from .views import (
    inicio,
    crear_cliente,
    crear_producto,
    crear_pedido,
    buscar_cliente,
    resultados_busqueda,
)

urlpatterns = [
    path('', inicio, name="inicio"),
    path('nuevo-cliente/', crear_cliente, name="nuevo_cliente"),
    path('nuevo-producto/', crear_producto, name="nuevo_producto"),
    path('nuevo-pedido/', crear_pedido, name="nuevo_pedido"),
    path('buscar/', buscar_cliente, name="buscar"),
    path('resultados/', resultados_busqueda, name="resultados"),
]