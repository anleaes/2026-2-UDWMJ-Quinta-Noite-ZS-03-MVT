from django.contrib import admin
from .models import Profissional


@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = ('id', 'pessoa', 'nome_artistico', 'cargo', 'categoria', 'percentual_comissao', 'ativo')
    list_filter = ('categoria', 'ativo')
    search_fields = ('pessoa__nome', 'nome_artistico', 'cargo', 'registro_profissional')