from rest_framework import serializers
from .models import Libro
from categorias.models import Categoria

class LibroSerializer(serializers.ModelSerializer):
    categoria =serializers.SerializerMethodField()


    class Meta:
        model =Libro
        fields = ['id', 'titulo', 'autor', 'isbn', 'fecha_publicacion', 'categorias']

        def get_categorias(self, obj):
            return [Categoria.nombre_categoria for categoria in obj.categorias.all()]