from django.db import models


class Agendamento(models.Model):
    cliente = models.ForeignKey(
        'clientes.Cliente',
        on_delete=models.CASCADE,
        verbose_name='Cliente'
    )
    profissional = models.ForeignKey(
        'profissionais.Profissional',
        on_delete=models.CASCADE,
        verbose_name='Profissional'
    )
    servicos_agendados = models.ManyToManyField(
        'procedimentos.Procedimento',
        through='atendimentos.ItemAgendamento',
        verbose_name='Serviços Agendados'
    )
    data_hora_inicio = models.DateTimeField('Data e Hora de Início')
    data_hora_fim = models.DateTimeField('Data e Hora de Término')

    STATUS_CHOICES = [
        ('AGENDADO', 'Agendado'),
        ('CONFIRMADO', 'Confirmado'),
        ('CONCLUIDO', 'Concluído'),
        ('CANCELADO', 'Cancelado'),
    ]

    status_agendamento = models.CharField(
        'Status do Agendamento',
        max_length=20,
        choices=STATUS_CHOICES,
        default='AGENDADO'
    )
    confirmado_whatsapp = models.BooleanField(
        'Confirmado pelo WhatsApp',
        default=False
    )
    observacoes_cliente = models.TextField(
        'Observações do Cliente',
        blank=True
    )
    criado_em = models.DateTimeField(
        'Criado em',
        auto_now_add=True
    )

    class Meta:
        verbose_name = 'Agendamento'
        verbose_name_plural = 'Agendamentos'
        ordering = ['data_hora_inicio']

    def __str__(self):
        return f"Agendamento {self.id} - {self.data_hora_inicio}"