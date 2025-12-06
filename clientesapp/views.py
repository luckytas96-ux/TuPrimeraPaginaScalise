from django.shortcuts import render, redirect
from .models import Cliente
from .forms import ClienteForm, ProductoForm, PedidoForm

def inicio(request):
    return render(request, "clientesapp/inicio.html")

def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inicio")
    else:
        form = ClienteForm()
    return render(request, "clientesapp/clientes_forma.html", {"form": form})

def crear_producto(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inicio")
    else:
        form = ProductoForm()
    return render(request, "clientesapp/productos_forma.html", {"form": form})

def crear_pedido(request):
    if request.method == "POST":
        form = PedidoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("inicio")
    else:
        form = PedidoForm()
    return render(request, "clientesapp/pedidos_forma.html", {"form": form})

def buscar_cliente(request):
    return render(request, "clientesapp/busqueda.html")

def resultados_busqueda(request):
    nombre = request.GET.get("nombre", "")
    clientes = Cliente.objects.filter(nombre__icontains=nombre)
    return render(request, "clientesapp/resultados.html", {"clientes": clientes})