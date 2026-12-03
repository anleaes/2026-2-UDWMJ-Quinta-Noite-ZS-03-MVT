from django import forms
from .models import Assinatura


class AssinaturaForm(forms.ModelForm):
    class Meta:
        model = Assinatura
        fields = [
            'cliente',
            'nome_plano',
            'valor',
            'periodicidade',
            'data_inicio',
            'data_renovacao',
            'status',
            'beneficios',
        ]
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'nome_plano': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Ex.: Clube Corte Ilimitado'}
            ),
            'valor': forms.NumberInput(
                attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}
            ),
            'periodicidade': forms.Select(attrs={'class': 'form-select'}),
            'data_inicio': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date', 'class': 'form-control'},
            ),
            'data_renovacao': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date', 'class': 'form-control'},
            ),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'beneficios': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Ex.: 2 cortes + 1 hidratação por mês'}
            ),
        }