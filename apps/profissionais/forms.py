from django import forms
from .models import Profissional


class ProfissionalForm(forms.ModelForm):
    class Meta:
        model = Profissional
        fields = [
            'pessoa',
            'nome_artistico',
            'cargo',
            'categoria',
            'percentual_comissao',
            'registro_profissional',
            'data_admissao',
            'ativo',
        ]
        widgets = {
            'pessoa': forms.Select(attrs={'class': 'form-select'}),
            'nome_artistico': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Como o profissional prefere ser chamado (opcional)',
            }),
            'cargo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: Cabeleireiro, Manicure, Esteticista...',
            }),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'percentual_comissao': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0',
                'max': '100',
            }),
            'registro_profissional': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: CRBM, COREN, registro técnico (opcional)',
            }),
            'data_admissao': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'class': 'form-control', 'type': 'date'},
            ),
            'ativo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }