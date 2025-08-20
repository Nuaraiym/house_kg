from django_filters.rest_framework import FilterSet
from .models import Property

class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'region' : ['exact'],
            'city' : ['exact'],
            'property_type': ['exact'],
            'rooms': ['exact'],
            'floor': ['exact'],
            'documents': ['exact'],
            'price': ['gt', 'lt'],
            'area': ['gt','lt']
        }