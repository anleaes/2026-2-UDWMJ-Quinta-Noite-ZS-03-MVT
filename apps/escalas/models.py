from django.core.exceptions import ValidationError
from django.db import models


class Escala(models.Model):
    DIAS_SEMANA = [
        (0, 'Segunda-feira'),
        (1, 'Terça-feira'),
        (2, 'Quarta-feira'),
        (3, 'Quinta-feira'),
        (4, 'Sexta-feira'),
        (5, 'Sábado'),
        (6, 'Domingo'),
    ]

    profissional = models.ForeignKey(
        'profissionais.Profissional',
        on_delete=models.CASCADE,
        related_name='escalas',
        verbose_name='Profissional',
    )
    dia_semana = models.IntegerField(
        choices=DIAS_SEMANA,
        verbose_name='Dia da Semana',
    )
    hora_inicio = models.TimeField(verbose_name='Horário de Início')
    hora_fim = models.TimeField(verbose_name='Horário de Término')
    ativo = models.BooleanField(default=True, verbose_name='Ativa')
    observacoes = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name='Observações',
    )

    class Meta:
        verbose_name = 'Escala'
        verbose_name_plural = 'Escalas'
        ordering = ['dia_semana', 'hora_inicio']

    def clean(self):
        super().clean()
        if self.hora_inicio and self.hora_fim and self.hora_fim <= self.hora_inicio:
            raise ValidationError(
                {'hora_fim': 'O horário de término deve ser maior que o horário de início.'}
            )

    def __str__(self):
        return f'{self.profissional} - {self.get_dia_semana_display()} ({self.hora_inicio:%H:%M} às {self.hora_fim:%H:%M})'