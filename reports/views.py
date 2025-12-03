from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import PatientVariantReport
from .serializers import PatientVariantReportSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

@swagger_auto_schema(
    method='get',
    operation_description="Listar todos los reportes de variantes de pacientes",
    responses={200: PatientVariantReportSerializer(many=True)}
)
@api_view(['GET'])
def report_list(request):
    reports = PatientVariantReport.objects.all()
    serializer = PatientVariantReportSerializer(reports, many=True)
    return Response(serializer.data)

@swagger_auto_schema(
    method='post',
    operation_description="Crear un nuevo reporte de variante para un paciente",
    request_body=PatientVariantReportSerializer,
    responses={201: PatientVariantReportSerializer()}
)
@api_view(['POST'])
def report_create(request):
    serializer = PatientVariantReportSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method='get',
    operation_description="Obtener detalles de un reporte específico",
    responses={200: PatientVariantReportSerializer()}
)
@api_view(['GET'])
def report_detail(request, pk):
    report = get_object_or_404(PatientVariantReport, pk=pk)
    serializer = PatientVariantReportSerializer(report)
    return Response(serializer.data)

@swagger_auto_schema(
    method='get',
    operation_description="Obtener todos los reportes de un paciente específico",
    responses={200: PatientVariantReportSerializer(many=True)}
)
@api_view(['GET'])
def report_by_patient(request, patient_id):
    reports = PatientVariantReport.objects.filter(patient_id=patient_id)
    serializer = PatientVariantReportSerializer(reports, many=True)
    return Response(serializer.data)

@swagger_auto_schema(
    method='put',
    operation_description="Actualizar un reporte",
    request_body=PatientVariantReportSerializer,
    responses={200: PatientVariantReportSerializer()}
)
@api_view(['PUT'])
def report_update(request, pk):
    report = get_object_or_404(PatientVariantReport, pk=pk)
    serializer = PatientVariantReportSerializer(report, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method='delete',
    operation_description="Eliminar un reporte",
    responses={204: 'Reporte eliminado exitosamente'}
)
@api_view(['DELETE'])
def report_delete(request, pk):
    report = get_object_or_404(PatientVariantReport, pk=pk)
    report.delete()
    return Response({'message': 'Reporte eliminado exitosamente'}, status=status.HTTP_204_NO_CONTENT)

