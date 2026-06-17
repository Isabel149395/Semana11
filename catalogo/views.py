"""Vistas de la app catalogo. Paso 3: 1 FBV + 1 CBV."""
from django.shortcuts import render
from django.views.generic import ListView

from .models import Producto


def home(request):
    """FBV: vista basada en función. Ciclo request -> response con render()."""
    contexto = {
        'titulo': 'Bienvenido a la tienda',
        'total_productos': Producto.objects.count(),
    }
    return render(request, 'catalogo/home.html', contexto)


class ProductoListView(ListView):
    """CBV: vista basada en clase. ListView aporta el contexto automáticamente."""
    model = Producto
    template_name = 'catalogo/catalogo.html'
    context_object_name = 'productos'  # renombra 'object_list'

    def get_queryset(self):
        # Delega la regla de negocio al manager del modelo
        return Producto.objects.disponibles()

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = 'Catálogo de Productos'
        return ctx
