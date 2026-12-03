from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import AssinaturaForm
from .models import Assinatura


def list_assinaturas(request):
    assinaturas = Assinatura.objects.select_related('cliente').all()
    return render(request, 'assinaturas/list_assinaturas.html', {'assinaturas': assinaturas})


def add_assinatura(request):
    if request.method == 'POST':
        form = AssinaturaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Assinatura cadastrada com sucesso.')
            return redirect('assinaturas:list_assinaturas')
    else:
        form = AssinaturaForm()
    return render(request, 'assinaturas/add_assinatura.html', {'form': form, 'titulo': 'Nova Assinatura'})


def edit_assinatura(request, pk):
    assinatura = get_object_or_404(Assinatura, pk=pk)
    if request.method == 'POST':
        form = AssinaturaForm(request.POST, instance=assinatura)
        if form.is_valid():
            form.save()
            messages.success(request, 'Assinatura atualizada com sucesso.')
            return redirect('assinaturas:list_assinaturas')
    else:
        form = AssinaturaForm(instance=assinatura)
    return render(request, 'assinaturas/add_assinatura.html', {'form': form, 'titulo': 'Editar Assinatura'})


def delete_assinatura(request, pk):
    assinatura = get_object_or_404(Assinatura, pk=pk)
    if request.method == 'POST':
        assinatura.delete()
        messages.success(request, 'Assinatura removida com sucesso.')
    return redirect('assinaturas:list_assinaturas')