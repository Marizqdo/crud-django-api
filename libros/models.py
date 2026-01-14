from django.db import models
from categorias.models import Categoria

# Create your models here.

class Libro(models.Model):
    titulo = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)
    fecha_publicacion = models.DateField()
    categorias = models.ManyToManyField(Categoria)

    def __str__(self):
        return self.titulo
