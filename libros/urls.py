from django.urls import path
from . import views

urlpatterns = [
    path('libros/', views.lista_crear_libros, name='lista_crear_libros'),
    path('libros/<int:pk>/', views.detalle_libro, name='detalle_libro'),
]
