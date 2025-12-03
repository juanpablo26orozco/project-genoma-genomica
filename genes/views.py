from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Gene
from .serializers import GeneSerializer

@swagger_auto_schema(
    method='get',
    operation_description="Listar todos los genes",
    responses={200: GeneSerializer(many=True)}
)
@api_view(['GET'])
def gene_list(request):
    genes = Gene.objects.all()
    serializer = GeneSerializer(genes, many=True)
    return Response(serializer.data)

@swagger_auto_schema(
    method='post',
    operation_description="Crear nuevo gen",
    request_body=GeneSerializer,
    responses={201: GeneSerializer(), 400: 'Bad Request'}
)
@api_view(['POST'])
def gene_create(request):
    serializer = GeneSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method='get',
    operation_description="Obtener gen por ID",
    responses={200: GeneSerializer(), 404: 'Not Found'}
)
@api_view(['GET'])
def gene_detail(request, pk):
    gene = get_object_or_404(Gene, pk=pk)
    serializer = GeneSerializer(gene)
    return Response(serializer.data)

@swagger_auto_schema(
    method='patch',
    operation_description="Actualizar gen",
    request_body=GeneSerializer,
    responses={200: GeneSerializer(), 404: 'Not Found'}
)
@api_view(['PATCH'])
def gene_update(request, pk):
    gene = get_object_or_404(Gene, pk=pk)
    serializer = GeneSerializer(gene, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method='delete',
    operation_description="Eliminar gen",
    responses={204: 'No Content', 404: 'Not Found'}
)
@api_view(['DELETE'])
def gene_delete(request, pk):
    gene = get_object_or_404(Gene, pk=pk)
    gene.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)