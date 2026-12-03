from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import EscalaForm
from .models import Escala


def list_escalas(request):
    escalas = Escala.objects.select_related('profissional').all()
    return render(request, 'escalas/list_escalas.html', {'escalas': escalas})


def add_escala(request):
    if request.method == 'POST':
        form = EscalaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Escala cadastrada com sucesso.')
            return redirect('escalas:list_escalas')
    else:
        form = EscalaForm()
    return render(request, 'escalas/add_escala.html', {'form': form, 'titulo': 'Nova Escala'})


def edit_escala(request, pk):
    escala = get_object_or_404(Escala, pk=pk)
    if request.method == 'POST':
        form = EscalaForm(request.POST, instance=escala)
        if form.is_valid():
            form.save()
            messages.success(request, 'Escala atualizada com sucesso.')
            return redirect('escalas:list_escalas')
    else:
        form = EscalaForm(instance=escala)
    return render(request, 'escalas/add_escala.html', {'form': form, 'titulo': 'Editar Escala'})


def delete_escala(request, pk):
    escala = get_object_or_404(Escala, pk=pk)
    if request.method == 'POST':
        escala.delete()
        messages.success(request, 'Escala removida com sucesso.')
    return redirect('escalas:list_escalas')