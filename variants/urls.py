from django.urls import path
from . import views

urlpatterns = [
    path('variants/read-all', views.variant_list, name='variant-list'),
    path('variants/create/', views.variant_create, name='variant-create'),
    path('variants/read/<str:pk>/', views.variant_detail, name='variant-detail'),
    path('variants/update/<str:pk>/', views.variant_update, name='variant-update'),
    path('variants/delete/<str:pk>/', views.variant_delete, name='variant-delete'),
]