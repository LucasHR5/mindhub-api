from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .viewsets import (
    PsicologoViewSet,
    DisponibilidadeViewSet,
    ClienteViewSet,
    AgendamentoViewSet
)

router = DefaultRouter()
router.register(r'psicologos', PsicologoViewSet)
router.register(r'disponibilidades', DisponibilidadeViewSet)
router.register(r'clientes', ClienteViewSet)
router.register(r'agendamentos', AgendamentoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]