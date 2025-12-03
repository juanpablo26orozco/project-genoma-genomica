from rest_framework import serializers
from .models import PatientVariantReport

class PatientVariantReportSerializer(serializers.ModelSerializer):
    variant_details = serializers.SerializerMethodField()
    
    class Meta:
        model = PatientVariantReport
        fields = [
            'id',
            'patient_id',
            'variant',
            'variant_details',
            'detection_date',
            'allele_frequency',
            'coverage',
            'sample_type',
            'notes',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_variant_details(self, obj):
        return {
            'gene_symbol': obj.variant.gene.symbol,
            'chromosome': obj.variant.chromosome,
            'position': obj.variant.position,
            'impact': obj.variant.impact,
            'clinical_significance': obj.variant.clinical_significance
        }

    def validate_allele_frequency(self, value):
        if not (0 <= value <= 1):
            raise serializers.ValidationError("La frecuencia alélica debe estar entre 0 y 1")
        return value