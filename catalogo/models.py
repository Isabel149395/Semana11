"""Modelos de la app catalogo. Paso 5: ORM, migraciones, QuerySets."""
from django.db import models


class ProductoManager(models.Manager):
    """Manager personalizado: encapsula reglas de negocio (no en la vista)."""

    def disponibles(self):
        # QuerySet perezoso: no consulta la BD hasta que se evalúa
        return self.filter(stock__gt=0)


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    creado = models.DateTimeField(auto_now_add=True)

    objects = ProductoManager()

    class Meta:
        ordering = ['nombre']
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'

    def __str__(self):
        return f'{self.nombre} (S/ {self.precio})'
