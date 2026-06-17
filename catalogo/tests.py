from django.test import TestCase

from .models import Producto


class ProductoModelTest(TestCase):
    def test_disponibles_filtra_por_stock(self):
        Producto.objects.create(nombre='A', precio=10, stock=5)
        Producto.objects.create(nombre='B', precio=20, stock=0)
        self.assertEqual(Producto.objects.disponibles().count(), 1)

    def test_str(self):
        p = Producto.objects.create(nombre='Teclado', precio=99.90, stock=1)
        self.assertIn('Teclado', str(p))
