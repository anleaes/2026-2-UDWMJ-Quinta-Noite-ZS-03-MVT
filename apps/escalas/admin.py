from django.contrib import admin
from .models import Escala


@admin.register(Escala)
class EscalaAdmin(admin.ModelAdmin):
    list_display = ('profissional', 'dia_semana', 'hora_inicio', 'hora_fim', 'ativo')
    list_filter = ('dia_semana', 'ativo')
    search_fields = ('observacoes',)
    ordering = ('dia_semana', 'hora_inicio')