from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Libro
from categorias.models import Categoria
from .serializers import LibroSerializer

# Lista y crea libros
@api_view(['GET', 'POST'])
def lista_crear_libros(request):
    if request.method == 'GET':
        libros = Libro.objects.all()
        serializer = LibroSerializer(libros, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        data = request.data
        categorias_nombres = data.pop('categorias', [])
        categorias = Categoria.objects.filter(nombre_categoria__in=categorias_nombres)
        serializer = LibroSerializer(data=data)
        if serializer.is_valid():
            libro = serializer.save()  # Crea el libro
            libro.categorias.set(categorias)  # Asigna categorías
            libro.save()
            return Response(LibroSerializer(libro).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Obtener, actualizar y borrar un libro
@api_view(['GET', 'PUT', 'DELETE'])
def detalle_libro(request, pk):
    try:
        libro = Libro.objects.get(pk=pk)
    except Libro.DoesNotExist:
        return Response({"error": "Libro no encontrado"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = LibroSerializer(libro)
        return Response(serializer.data)

    elif request.method == 'PUT':
        data = request.data
        categorias_nombres = data.pop('categorias', [])
        categorias = Categoria.objects.filter(nombre_categoria__in=categorias_nombres)
        serializer = LibroSerializer(libro, data=data)
        if serializer.is_valid():
            libro = serializer.save()
            libro.categorias.set(categorias)
            libro.save()
            return Response(LibroSerializer(libro).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        libro.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
