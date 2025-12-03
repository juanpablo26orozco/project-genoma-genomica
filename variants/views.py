from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import GeneticVariant
from .serializers import GeneticVariantSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

@swagger_auto_schema(
    method='get',
    operation_description="Listar todas las variantes genéticas",
    responses={200: GeneticVariantSerializer(many=True)}
)
@api_view(['GET'])
def variant_list(request):
    variants = GeneticVariant.objects.all()
    serializer = GeneticVariantSerializer(variants, many=True)
    return Response(serializer.data)

@swagger_auto_schema(
    method='post',
    operation_description="Crear una nueva variante genética",
    request_body=GeneticVariantSerializer,
    responses={201: GeneticVariantSerializer()}
)
@api_view(['POST'])
def variant_create(request):
    serializer = GeneticVariantSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method='get',
    operation_description="Obtener detalles de una variante genética",
    responses={200: GeneticVariantSerializer()}
)
@api_view(['GET'])
def variant_detail(request, pk):
    variant = get_object_or_404(GeneticVariant, pk=pk)
    serializer = GeneticVariantSerializer(variant)
    return Response(serializer.data)

@swagger_auto_schema(
    method='put',
    operation_description="Actualizar una variante genética",
    request_body=GeneticVariantSerializer,
    responses={200: GeneticVariantSerializer()}
)
@api_view(['PUT'])
def variant_update(request, pk):
    variant = get_object_or_404(GeneticVariant, pk=pk)
    serializer = GeneticVariantSerializer(variant, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method='delete',
    operation_description="Eliminar una variante genética",
    responses={204: 'Variante eliminada exitosamente'}
)
@api_view(['DELETE'])
def variant_delete(request, pk):
    variant = get_object_or_404(GeneticVariant, pk=pk)
    variant.delete()
    return Response({'message': 'Variante eliminada exitosamente'}, status=status.HTTP_204_NO_CONTENT)