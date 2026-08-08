from django.shortcuts import render, redirect, get_object_or_404
from .formys import ClienteForm
from .models import cliente
    
def index(request):
    return render (request, "index.html") 

# READ — listar clientes
def lista_clientes(request):
    clientes = cliente.objects.all()

    return render(request, "lista_clientes.html", {
        "clientes": clientes
    })


# CREATE — criar cliente
def criar_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("lista_clientes")
    else:
        form = ClienteForm()

    return render(request, "clientes.html", {
        "form": form
    })


# UPDATE — atualizar cliente
def atualizar_cliente(request, cliente_id):
    clientes = get_object_or_404(cliente, id=cliente_id)

    if request.method == "POST":
        form = ClienteForm(request.POST, instance=cliente)

        if form.is_valid():
            form.save()
            return redirect("lista_clientes")
    else:
        form = ClienteForm(instance=cliente)

    return render(request, "atualizar_cliente.html", {
        "form": form,
        "clientes": clientes
    })


# DELETE — deletar cliente
def deletar_cliente(request, cliente_id):
    clientes = get_object_or_404(cliente, id=cliente_id)

    if request.method == "POST":
        clientes.delete()
        return redirect("lista_clientes")

    return render(request, "confirmar_exclusao.html", {
        "clientes": clientes
    })

def index(request):
    total_clientes = cliente.objects.count()

    return render(request, "index.html", {
        "total_clientes": total_clientes,
    })