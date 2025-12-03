from django.urls import path
from . import views

urlpatterns = [
    path('genes/read-all', views.gene_list, name='gene-list'),
    path('genes/create/', views.gene_create, name='gene-create'),
    path('genes/read/<int:pk>', views.gene_detail, name='gene-detail'),
    path('genes/<int:pk>/update/', views.gene_update, name='gene-update'),
    path('genes/<int:pk>/delete/', views.gene_delete, name='gene-delete'),
]