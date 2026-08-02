from django.urls import path

from . import views


urlpatterns = [
    path("", views.index, name="index"),
     path("clientes/", views.lista_clientes, name="lista_clientes"),
    path("cliente/criar/", views.criar_cliente, name="criar_cliente"),
    path(
        "clientes/atualizar/<int:cliente_id>/",
        views.atualizar_cliente,
        name="atualizar_cliente",
    ),
    path(
        "clientes/deletar/<int:cliente_id>/",
        views.deletar_cliente,
        name="deletar_cliente"),
    ]