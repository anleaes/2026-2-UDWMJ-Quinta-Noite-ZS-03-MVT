from django.db import models


class Avaliacao(models.Model):
    NOTA_CHOICES = [
        (1, '1 ★ - Muito ruim'),
        (2, '2 ★ - Ruim'),
        (3, '3 ★ - Regular'),
        (4, '4 ★ - Bom'),
        (5, '5 ★ - Excelente'),
    ]

    cliente = models.ForeignKey(
        'clientes.Cliente',
        on_delete=models.CASCADE,
        verbose_name='Cliente',
    )
    profissional = models.ForeignKey(
        'profissionais.Profissional',
        on_delete=models.CASCADE,
        verbose_name='Profissional',
    )
    procedimento = models.ForeignKey(
        'procedimentos.Procedimento',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Procedimento',
    )
    nota = models.PositiveSmallIntegerField(
        'Nota',
        choices=NOTA_CHOICES,
        default=5,
    )
    comentario = models.TextField(
        'Comentário',
        blank=True,
    )
    data_avaliacao = models.DateTimeField(
        'Data da Avaliação',
        auto_now_add=True,
    )

    class Meta:
        verbose_name = 'Avaliação'
        verbose_name_plural = 'Avaliações'
        ordering = ['-data_avaliacao']

    def __str__(self):
        return f'{self.cliente} - {self.nota}★ ({self.profissional})'