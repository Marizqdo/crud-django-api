from django.urls import path
from . import views


urlpatterns = [
    path('categorias/', views.lista_crear_categorias, name='lista_crear_categorias'),
    path('categorias/<int:pk>/', views.detalle_categoria, name='detalle_categoria'),
]