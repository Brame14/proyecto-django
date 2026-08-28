from django.urls import path
from . import views

urlpatterns =[
    path('inicio/',views.inicio, name='inicio_productos'),
    path('inventario/',views.inventario, name='inventario_productos'),
    path('api/',views.api_productos, name='api_productos' )
]