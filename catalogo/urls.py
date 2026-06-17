"""URLs de la app catalogo. Paso 2: routing con name para reversibilidad."""
from django.urls import path

from . import views

app_name = 'catalogo'

urlpatterns = [
    path('', views.home, name='home'),                                   # FBV
    path('productos/', views.ProductoListView.as_view(), name='lista'),  # CBV
]
