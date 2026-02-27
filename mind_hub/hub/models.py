from django.db import models


class ModelsBase(models.Model):
    id = models.BigAutoField(
        db_column='id',
        null=False,
        primary_key=True
    )
    created_at = models.DateTimeField(
        db_column='dt_created',
        auto_now_add=True,
        null=True
    )
    modified_at = models.DateTimeField(
        db_column='dt_modified',
        auto_now=True,
        null=True
    )
    active = models.BooleanField(
        db_column='cs_active',
        null=False,
        default=True
    )

    class Meta:
        abstract = True
        managed = True


class Psicologo(ModelsBase):
    name = models.CharField(db_column='tx_name', max_length=100, null=False, blank=False)
    crp = models.CharField(db_column='tx_crp', max_length=30, null=False, blank=False, unique=True)
    specialty = models.CharField(db_column='tx_specialty', max_length=100, null=False, blank=False)
    is_online = models.BooleanField(db_column='cs_online', default=True)
    is_presencial = models.BooleanField(db_column='cs_presencial', default=True)

    def __str__(self):
        return f"{self.id} - {self.name}"


class Disponibilidade(ModelsBase):
    psicologo = models.ForeignKey(
        Psicologo,
        db_column='id_psicologo',
        null=False,
        on_delete=models.DO_NOTHING
    )
    day_of_week = models.CharField(
        db_column='tx_day_of_week',
        max_length=20,
        null=False,
        blank=False
    )
    hour = models.TimeField(
        db_column='tm_hour',
        null=False
    )

    def __str__(self):
        return f"{self.psicologo.name} - {self.day_of_week} {self.hour}"


class Cliente(ModelsBase):
    name = models.CharField(
        db_column='tx_name',
        max_length=100,
        null=False,
        blank=False
    )
    phone = models.CharField(
        db_column='tx_phone',
        max_length=20,
        null=False,
        blank=False
    )
    cpf = models.CharField(
        db_column='tx_cpf',
        max_length=20,
        null=False,
        blank=False,
        unique=True
    )
    convenio = models.BooleanField(
        db_column='cs_convenio',
        default=False
    )
    email = models.EmailField(
        db_column='tx_email',
        max_length=100,
        null=False,
    )

    def __str__(self):
        return f"{self.id} - {self.name}"


class Agendamento(ModelsBase):
    psicologo = models.ForeignKey(
        Psicologo,
        db_column='id_psicologo',
        null=False,
        on_delete=models.DO_NOTHING
    )
    cliente = models.ForeignKey(
        Cliente,
        db_column='id_cliente',
        null=False,
        on_delete=models.DO_NOTHING
    )
    disponibilidade = models.ForeignKey(
        Disponibilidade,
        db_column='id_disponibilidade',
        null=False,
        on_delete=models.DO_NOTHING
    )
    tipo_consulta = models.CharField(
        db_column='tx_tipo_consulta',
        max_length=20,
        null=False,
        blank=False
    )
    confirmado = models.BooleanField(
        db_column='cs_confirmado',
        default=True
    )

    def __str__(self):
        return f"Agendamento {self.id} - {self.psicologo.name} - {self.cliente.name}"