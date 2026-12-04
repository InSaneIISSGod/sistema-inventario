"""Pruebas de la funcionalidad Producto (fase TEST).

Cada prueba corresponde a un caso de la matriz CP01 - CP07.
Ejecutar desde la raíz del proyecto con:
    python -m unittest discover -s tests -v
"""
import io
import os
import sys
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from producto import Producto  # noqa: E402


class TestProducto(unittest.TestCase):

    def setUp(self):
        self.producto = Producto("P001", "Teclado", 350, 10)

    def mostrar(self, producto):
        """Ejecuta mostrar_informacion() y regresa el texto y lo que se imprimió en pantalla."""
        pantalla = io.StringIO()
        with redirect_stdout(pantalla):
            texto = producto.mostrar_informacion()
        return texto, pantalla.getvalue()

    def test_cp01_crear_producto(self):
        """CP01 - Crear producto"""
        self.assertIsInstance(self.producto, Producto)
        self.assertEqual(self.producto.codigo, "P001")
        self.assertEqual(self.producto.nombre, "Teclado")
        self.assertEqual(self.producto.precio, 350)
        self.assertEqual(self.producto.existencia, 10)

    def test_cp02_mostrar_codigo(self):
        """CP02 - Mostrar código"""
        texto, _ = self.mostrar(self.producto)
        self.assertIn("Código: P001", texto)

    def test_cp03_mostrar_nombre(self):
        """CP03 - Mostrar nombre"""
        texto, _ = self.mostrar(self.producto)
        self.assertIn("Nombre: Teclado", texto)

    def test_cp04_mostrar_precio(self):
        """CP04 - Mostrar precio"""
        texto, _ = self.mostrar(self.producto)
        self.assertIn("Precio: $350", texto)

    def test_cp05_mostrar_existencia(self):
        """CP05 - Mostrar existencia"""
        texto, _ = self.mostrar(self.producto)
        self.assertIn("Existencia: 10", texto)

    def test_cp06_mostrar_informacion_completa(self):
        """CP06 - Mostrar información completa"""
        texto, pantalla = self.mostrar(self.producto)
        for dato in ("Código: P001", "Nombre: Teclado", "Precio: $350", "Existencia: 10"):
            self.assertIn(dato, pantalla)
        self.assertEqual(pantalla.strip(), texto.strip())

    def test_cp07_crear_segundo_producto(self):
        """CP07 - Crear segundo producto"""
        mouse = Producto("P002", "Mouse", 180, 5)
        texto, _ = self.mostrar(mouse)
        self.assertIn("Código: P002", texto)
        self.assertIn("Nombre: Mouse", texto)
        self.assertIn("Precio: $180", texto)
        self.assertIn("Existencia: 5", texto)
        self.assertNotIn("Teclado", texto)
        self.assertEqual(self.producto.nombre, "Teclado")


if __name__ == "__main__":
    unittest.main(verbosity=2)
