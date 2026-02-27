import django_filters
from .models import Psicologo


class PsicologoFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(
        field_name='name',
        lookup_expr='icontains'
    )
    specialty = django_filters.CharFilter(
        field_name='specialty',
        lookup_expr='icontains'
    )
    day_of_week = django_filters.CharFilter(
        field_name='disponibilidade_set__day_of_week',
        lookup_expr='iexact'
    )
    hour = django_filters.TimeFilter(
        field_name='disponibilidade_set__hour'
    )

    class Meta:
        model = Psicologo
        fields = ['name', 'specialty', 'day_of_week', 'hour']