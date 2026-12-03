from django import forms
from .models import Escala


class EscalaForm(forms.ModelForm):
    class Meta:
        model = Escala
        fields = ['profissional', 'dia_semana', 'hora_inicio', 'hora_fim', 'ativo', 'observacoes']
        widgets = {
            'profissional': forms.Select(attrs={'class': 'form-select'}),
            'dia_semana': forms.Select(attrs={'class': 'form-select'}),
            'hora_inicio': forms.TimeInput(
                format='%H:%M',
                attrs={'type': 'time', 'class': 'form-control'},
            ),
            'hora_fim': forms.TimeInput(
                format='%H:%M',
                attrs={'type': 'time', 'class': 'form-control'},
            ),
            'ativo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'observacoes': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Ex.: Intervalo das 12h às 13h'}
            ),
        }