from django.urls import path
from . import views

app_name = 'escalas'

urlpatterns = [
    path('', views.list_escalas, name='list_escalas'),
    path('adicionar/', views.add_escala, name='add_escala'),
    path('editar/<int:pk>/', views.edit_escala, name='edit_escala'),
    path('excluir/<int:pk>/', views.delete_escala, name='delete_escala'),
]