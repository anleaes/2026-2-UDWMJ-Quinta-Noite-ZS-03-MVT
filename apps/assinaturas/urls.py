from django.urls import path
from . import views

app_name = 'assinaturas'

urlpatterns = [
    path('', views.list_assinaturas, name='list_assinaturas'),
    path('adicionar/', views.add_assinatura, name='add_assinatura'),
    path('editar/<int:pk>/', views.edit_assinatura, name='edit_assinatura'),
    path('excluir/<int:pk>/', views.delete_assinatura, name='delete_assinatura'),
]