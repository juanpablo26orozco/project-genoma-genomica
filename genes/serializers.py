from rest_framework import serializers
from .models import Gene

class GeneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gene
        fields = [
            'id', 
            'symbol',
            'full_name',
            'function_summary',
            'chromosome',
            'created_at',
            'updated_at'
        ]
        
        read_only_fields = [
            'id', 
            'created_at', 
            'updated_at'
        ]

    def validate_symbol(self, value):
        return value.upper()