from django.core.exceptions import ValidationError
from django.db import models


class Assinatura(models.Model):
    PERIODICIDADE_CHOICES = [
        ('MENSAL', 'Mensal'),
        ('TRIMESTRAL', 'Trimestral'),
        ('SEMESTRAL', 'Semestral'),
        ('ANUAL', 'Anual'),
    ]

    STATUS_CHOICES = [
        ('ATIVA', 'Ativa'),
        ('PAUSADA', 'Pausada'),
        ('CANCELADA', 'Cancelada'),
        ('EXPIRADA', 'Expirada'),
    ]

    cliente = models.ForeignKey(
        'clientes.Cliente',
        on_delete=models.CASCADE,
        related_name='assinaturas',
        verbose_name='Cliente',
    )
    nome_plano = models.CharField(max_length=120, verbose_name='Nome do Plano')
    valor = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Valor (R$)')
    periodicidade = models.CharField(
        max_length=20,
        choices=PERIODICIDADE_CHOICES,
        default='MENSAL',
        verbose_name='Periodicidade',
    )
    data_inicio = models.DateField(verbose_name='Data de Início')
    data_renovacao = models.DateField(blank=True, null=True, verbose_name='Próxima Renovação')
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ATIVA',
        verbose_name='Status',
    )
    beneficios = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name='Benefícios / Observações',
    )

    class Meta:
        verbose_name = 'Assinatura'
        verbose_name_plural = 'Assinaturas'
        ordering = ['-data_inicio', 'nome_plano']

    def clean(self):
        super().clean()
        if self.valor is not None and self.valor <= 0:
            raise ValidationError({'valor': 'O valor da assinatura deve ser maior que zero.'})
        if self.data_inicio and self.data_renovacao and self.data_renovacao < self.data_inicio:
            raise ValidationError(
                {'data_renovacao': 'A data de renovação não pode ser anterior à data de início.'}
            )

    def __str__(self):
        return f'{self.nome_plano} - {self.cliente} ({self.get_status_display()})'