from rest_framework import viewsets, permissions
from django_filters.rest_framework import DjangoFilterBackend

from .models import Psicologo, Disponibilidade, Cliente, Agendamento
from .serializers import (
    PsicologoSerializer,
    DisponibilidadeSerializer,
    ClienteSerializer,
    AgendamentoSerializer
)
from .filters import PsicologoFilter


class PsicologoViewSet(viewsets.ModelViewSet):
    queryset = Psicologo.objects.all().distinct()
    serializer_class = PsicologoSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = PsicologoFilter


class DisponibilidadeViewSet(viewsets.ModelViewSet):
    queryset = Disponibilidade.objects.all()
    serializer_class = DisponibilidadeSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class AgendamentoViewSet(viewsets.ModelViewSet):
    queryset = Agendamento.objects.all()
    serializer_class = AgendamentoSerializer