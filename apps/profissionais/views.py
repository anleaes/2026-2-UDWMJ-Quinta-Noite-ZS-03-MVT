from django.shortcuts import render, redirect, get_object_or_404
from .models import Profissional
from .forms import ProfissionalForm


def list_profissionais(request):
    template_name = 'profissionais/list_profissionais.html'
    profissionais = Profissional.objects.select_related('pessoa').all()
    context = {
        'profissionais': profissionais,
    }
    return render(request, template_name, context)


def add_profissional(request):
    template_name = 'profissionais/add_profissional.html'
    if request.method == 'POST':
        form = ProfissionalForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('profissionais:list_profissionais')
    else:
        form = ProfissionalForm()

    context = {
        'form': form,
    }
    return render(request, template_name, context)


def edit_profissional(request, id_profissional):
    template_name = 'profissionais/add_profissional.html'
    profissional = get_object_or_404(Profissional, id=id_profissional)
    if request.method == 'POST':
        form = ProfissionalForm(request.POST, instance=profissional)
        if form.is_valid():
            form.save()
            return redirect('profissionais:list_profissionais')
    else:
        form = ProfissionalForm(instance=profissional)

    context = {
        'form': form,
        'profissional': profissional,
    }
    return render(request, template_name, context)


def delete_profissional(request, id_profissional):
    profissional = get_object_or_404(Profissional, id=id_profissional)
    profissional.delete()
    return redirect('profissionais:list_profissionais')