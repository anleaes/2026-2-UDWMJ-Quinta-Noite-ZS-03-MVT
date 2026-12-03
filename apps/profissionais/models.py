from decimal import Decimal
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from pessoas.models import Pessoa


class Profissional(models.Model):
    pessoa = models.OneToOneField(
        Pessoa,
        on_delete=models.CASCADE,
        related_name='profissional',
        verbose_name='Pessoa',
    )
    categoria = models.ForeignKey(
        'categorias.Categoria',
        on_delete=models.PROTECT,
        related_name='profissionais',
        verbose_name='Categoria',
        null=True,
        blank=True,
    )
    nome_artistico = models.CharField('Nome artístico', max_length=100, blank=True, null=True)
    cargo = models.CharField('Cargo', max_length=80, default='Profissional')
    percentual_comissao = models.DecimalField(
        'Percentual de comissão (%)',
        max_digits=5,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0')), MaxValueValidator(Decimal('100'))],
    )
    registro_profissional = models.CharField('Registro profissional', max_length=50, blank=True, null=True)
    data_admissao = models.DateField('Data de admissão', null=True, blank=True)
    ativo = models.BooleanField('Ativo', default=True)

    class Meta:
        verbose_name = 'Profissional'
        verbose_name_plural = 'Profissionais'
        ordering = ['pessoa__nome']

    def __str__(self):
        return self.nome_artistico or str(self.pessoa)

    def calcular_comissao(self, valor):
        return (Decimal(valor) * self.percentual_comissao / Decimal('100')).quantize(Decimal('0.01'))