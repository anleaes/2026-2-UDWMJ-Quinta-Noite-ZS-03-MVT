from django.contrib import admin
from .models import Assinatura


@admin.register(Assinatura)
class AssinaturaAdmin(admin.ModelAdmin):
    list_display = ('nome_plano', 'cliente', 'valor', 'periodicidade', 'data_inicio', 'data_renovacao', 'status')
    list_filter = ('status', 'periodicidade')
    search_fields = ('nome_plano', 'beneficios')
    ordering = ('-data_inicio',)