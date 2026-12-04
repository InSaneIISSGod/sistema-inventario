"""Representación de un producto del Sistema de Inventario."""


class Producto:
    """Producto del inventario con su código, nombre, precio y existencia."""

    def __init__(self, codigo, nombre, precio, existencia):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.existencia = existencia

    def mostrar_informacion(self):
        """Muestra en pantalla los datos del producto y los regresa como texto."""
        informacion = (
            f"Código: {self.codigo}\n"
            f"Nombre: {self.nombre}\n"
            f"Precio: ${self.precio}\n"
            f"Existencia: {self.existencia}"
        )
        print(informacion)
        return informacion


if __name__ == "__main__":
    producto = Producto("P001", "Teclado", 350, 10)
    producto.mostrar_informacion()
    print("Producto agregado al inventario")
