from django.db import models
from genes.models import Gene

class GeneticVariant(models.Model):
    id = models.CharField(max_length=36, primary_key=True, editable=False)
    gene = models.ForeignKey(Gene, on_delete=models.CASCADE, related_name='variants')
    chromosome = models.CharField(max_length=10)
    position = models.BigIntegerField()
    reference_base = models.CharField(max_length=500)
    alternate_base = models.CharField(max_length=500)
    variant_type = models.CharField(max_length=50, null=True, blank=True)
    impact = models.CharField(max_length=50, null=True, blank=True)
    clinical_significance = models.CharField(max_length=100, null=True, blank=True)
    dbsnp_id = models.CharField(max_length=20, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'genetic_variants'
        ordering = ['chromosome', 'position']

    def __str__(self):
        return f"{self.gene.symbol} - {self.chromosome}:{self.position}"

    def save(self, *args, **kwargs):
        if not self.id:
            import uuid
            self.id = str(uuid.uuid4())
        super().save(*args, **kwargs)