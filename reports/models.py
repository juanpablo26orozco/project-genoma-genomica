from django.db import models
from variants.models import GeneticVariant

class PatientVariantReport(models.Model):
    id = models.CharField(max_length=36, primary_key=True, editable=False)
    patient_id = models.CharField(max_length=36)  # FK virtual al microservicio de Clínica
    variant = models.ForeignKey(GeneticVariant, on_delete=models.CASCADE, related_name='patient_reports')
    detection_date = models.DateField()
    allele_frequency = models.DecimalField(max_digits=5, decimal_places=4)  # VAF (0.0000 - 1.0000)
    coverage = models.IntegerField(null=True, blank=True)
    sample_type = models.CharField(max_length=50, null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'patient_variant_reports'
        ordering = ['-detection_date']

    def __str__(self):
        return f"Report {self.id} - Patient {self.patient_id}"

    def save(self, *args, **kwargs):
        if not self.id:
            import uuid
            self.id = str(uuid.uuid4())
        super().save(*args, **kwargs)