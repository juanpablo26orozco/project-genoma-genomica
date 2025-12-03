from django.db import models

class Gene(models.Model):
    symbol = models.CharField(
        max_length=20, 
        unique=True, 
        db_index=True,
        help_text="Símbolo único del gen (ej: BRCA1, TP53)"
    )
    full_name = models.CharField(
        max_length=255,
        help_text="Nombre completo del gen (ej: Breast Cancer Type 1 Susceptibility Protein)"
    )
    function_summary = models.TextField(
        null=True, 
        blank=True,
        help_text="Resumen de la función biológica del gen"
    )
    chromosome = models.CharField(
        max_length=10, 
        null=True, 
        blank=True,
        help_text="Cromosoma donde se localiza (ej: 17, X, Y)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'genes'
        ordering = ['symbol']

    def __str__(self):
        return f"{self.symbol} - {self.full_name}"