from rest_framework import serializers

from hub.models import Psicologo, Disponibilidade, Cliente, Agendamento


class PsicologoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Psicologo
        fields = ['id', 'name', 'crp', 'specialty', 'is_online', 'is_presencial']


class DisponibilidadeSerializer(serializers.ModelSerializer):
    psicologo = PsicologoSerializer(read_only=True)
    psicologo_id = serializers.PrimaryKeyRelatedField(
        queryset=Psicologo.objects.all(),
        source='psicologo',
        write_only=True
    )

    class Meta:
        model = Disponibilidade
        fields = ['id', 'day_of_week', 'hour', 'psicologo', 'psicologo_id']


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ['id', 'name', 'phone', 'cpf', 'email', 'convenio']


class AgendamentoSerializer(serializers.ModelSerializer):
    psicologo = PsicologoSerializer(read_only=True)
    psicologo_id = serializers.PrimaryKeyRelatedField(
        queryset=Psicologo.objects.all(),
        source='psicologo',
        write_only=True
    )

    cliente = ClienteSerializer(read_only=True)
    cliente_id = serializers.PrimaryKeyRelatedField(
        queryset=Cliente.objects.all(),
        source='cliente',
        write_only=True
    )

    disponibilidade = DisponibilidadeSerializer(read_only=True)
    disponibilidade_id = serializers.PrimaryKeyRelatedField(
        queryset=Disponibilidade.objects.all(),
        source='disponibilidade',
        write_only=True
    )

    class Meta:
        model = Agendamento
        fields = [
            'id',
            'psicologo',
            'psicologo_id',
            'cliente',
            'cliente_id',
            'disponibilidade',
            'disponibilidade_id',
            'tipo_consulta',
            'confirmado'
        ]