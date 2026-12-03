from django import forms
from avaliacoes.models import Avaliacao


class AvaliacaoForm(forms.ModelForm):
    class Meta:
        model = Avaliacao
        fields = [
            'cliente',
            'profissional',
            'procedimento',
            'nota',
            'comentario',
        ]
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'profissional': forms.Select(attrs={'class': 'form-select'}),
            'procedimento': forms.Select(attrs={'class': 'form-select'}),
            'nota': forms.Select(attrs={'class': 'form-select'}),
            'comentario': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Descreva a experiência do atendimento...',
                }
            ),
        }