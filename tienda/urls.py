"""URLs raíz del proyecto. Delega a la app 'catalogo' mediante include()."""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalogo.urls')),  # desacopla las rutas de la app
]
