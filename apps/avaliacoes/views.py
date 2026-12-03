from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from avaliacoes.forms import AvaliacaoForm
from avaliacoes.models import Avaliacao


def listar_avaliacoes(request):
    avaliacoes = Avaliacao.objects.select_related(
        'cliente', 'profissional', 'procedimento'
    ).all()
    return render(
        request,
        'avaliacoes/listar_avaliacoes.html',
        {'avaliacoes': avaliacoes},
    )


def criar_avaliacao(request):
    if request.method == 'POST':
        form = AvaliacaoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Avaliação cadastrada com sucesso!')
            return redirect('avaliacoes:listar_avaliacoes')
    else:
        form = AvaliacaoForm()

    return render(
        request,
        'avaliacoes/form_avaliacao.html',
        {'form': form},
    )


def editar_avaliacao(request, id):
    avaliacao = get_object_or_404(Avaliacao, pk=id)

    if request.method == 'POST':
        form = AvaliacaoForm(request.POST, instance=avaliacao)
        if form.is_valid():
            form.save()
            messages.success(request, 'Avaliação atualizada com sucesso!')
            return redirect('avaliacoes:listar_avaliacoes')
    else:
        form = AvaliacaoForm(instance=avaliacao)

    return render(
        request,
        'avaliacoes/form_avaliacao.html',
        {'form': form, 'avaliacao': avaliacao},
    )


def excluir_avaliacao(request, id):
    avaliacao = get_object_or_404(Avaliacao, pk=id)

    if request.method == 'POST':
        avaliacao.delete()
        messages.success(request, 'Avaliação excluída com sucesso!')
        return redirect('avaliacoes:listar_avaliacoes')

    return render(
        request,
        'avaliacoes/confirmar_exclusao.html',
        {'avaliacao': avaliacao},
    )