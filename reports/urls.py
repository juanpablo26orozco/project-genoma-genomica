from django.urls import path
from . import views

urlpatterns = [
    path('reports/read-all', views.report_list, name='report-list'),
    path('reports/create/', views.report_create, name='report-create'),
    path('reports/read/<str:pk>/', views.report_detail, name='report-detail'),
    path('reports/patient/<str:patient_id>/', views.report_by_patient, name='report-by-patient'),
    path('reports/update/<str:pk>/', views.report_update, name='report-update'),
    path('reports/delete/<str:pk>/', views.report_delete, name='report-delete'),
]