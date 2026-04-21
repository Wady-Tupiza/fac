# clientes/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente
from .forms import ClienteForm


def clientes_list(request):
    clientes = Cliente.objects.all().order_by('-creado')
    return render(request, 'clientes/list.html', {'clientes': clientes})


def cliente_create(request):
    form = ClienteForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('clientes_list')

    return render(request, 'clientes/form.html', {'form': form})


def cliente_update(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    form = ClienteForm(request.POST or None, instance=cliente)

    if form.is_valid():
        form.save()
        return redirect('clientes_list')

    return render(request, 'clientes/form.html', {'form': form})


def cliente_delete(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    cliente.delete()
    return redirect('clientes_list')
