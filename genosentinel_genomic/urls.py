from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="GenoSentinel Genomic API",
        default_version='v1',
        description="Microservicio de Gestión Genómica - Genes, Variantes y Reportes",
        contact=openapi.Contact(email="contact@genosentinel.com"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('api/', include('genes.urls')),
    path('api/', include('variants.urls')),
    path('api/', include('reports.urls')),
]
