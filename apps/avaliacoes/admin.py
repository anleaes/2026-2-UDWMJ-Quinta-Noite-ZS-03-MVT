from django.contrib import admin
from avaliacoes.models import Avaliacao


@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'profissional', 'procedimento', 'nota', 'data_avaliacao')
    list_filter = ('nota', 'data_avaliacao')
    search_fields = ('cliente__pessoa__nome', 'profissional__nome_artistico', 'comentario')