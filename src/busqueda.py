"""Búsqueda de productos del Sistema de Inventario."""

from producto import Producto


def buscar_por_codigo(productos, codigo):
    """Regresa el producto con el código indicado, o None si no existe."""
    for producto in productos:
        if producto.codigo.lower() == codigo.lower():
            return producto
    return None


def buscar_por_nombre(productos, texto):
    """Regresa la lista de productos cuyo nombre contiene el texto buscado."""
    texto = texto.lower()
    return [producto for producto in productos if texto in producto.nombre.lower()]


if __name__ == "__main__":
    inventario = [
        Producto("P001", "Teclado", 350, 10),
        Producto("P002", "Mouse", 180, 5),
        Producto("P003", "Teclado inalámbrico", 520, 3),
    ]

    print("Buscar por código P002:")
    encontrado = buscar_por_codigo(inventario, "P002")
    if encontrado:
        encontrado.mostrar_informacion()

    print("\nBuscar por nombre 'teclado':")
    for producto in buscar_por_nombre(inventario, "teclado"):
        producto.mostrar_informacion()
        print("-" * 20)
