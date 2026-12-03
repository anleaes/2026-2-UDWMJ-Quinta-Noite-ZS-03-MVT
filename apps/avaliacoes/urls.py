from django.urls import path
from avaliacoes import views

app_name = 'avaliacoes'

urlpatterns = [
    path('', views.listar_avaliacoes, name='listar_avaliacoes'),
    path('cadastrar/', views.criar_avaliacao, name='criar_avaliacao'),
    path('editar/<int:id>/', views.editar_avaliacao, name='editar_avaliacao'),
    path('excluir/<int:id>/', views.excluir_avaliacao, name='excluir_avaliacao'),
]