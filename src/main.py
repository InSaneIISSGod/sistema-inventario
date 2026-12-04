"""Programa principal del Sistema de Inventario (consola).

Uso:
    python src/main.py          Menú interactivo para registrar y consultar productos.
    python src/main.py --demo   Verificación rápida: registra productos de ejemplo y los muestra.
"""
import sys

from busqueda import buscar_por_codigo, buscar_por_nombre
from producto import Producto


def registrar(inventario, codigo, nombre, precio, existencia):
    """Agrega un producto nuevo al inventario y lo regresa."""
    if buscar_por_codigo(inventario, codigo):
        raise ValueError(f"Ya existe un producto con el código {codigo}.")
    precio = float(precio)
    if precio.is_integer():
        precio = int(precio)
    producto = Producto(codigo, nombre, precio, int(existencia))
    inventario.append(producto)
    return producto


def actualizar_existencia(inventario, codigo, cantidad):
    """Suma (o resta, si es negativa) la cantidad indicada a la existencia de un producto."""
    producto = buscar_por_codigo(inventario, codigo)
    if producto is None:
        raise ValueError(f"No existe un producto con el código {codigo}.")
    producto.existencia = producto.existencias + int(cantidad)
    return producto


def consultar(inventario):
    """Muestra todos los productos registrados."""
    if not inventario:
        print("No hay productos registrados.")
        return
    for producto in inventario:
        producto.mostrar_informacion()
        print("-" * 25)


def menu():
    inventario = []
    while True:
        print("\n=== Sistema de Inventario ===")
        print("1. Registrar producto")
        print("2. Consultar productos")
        print("3. Buscar producto por nombre")
        print("4. Actualizar existencia")
        print("5. Salir")
        try:
            opcion = input("Opción: ").strip()
            if opcion == "1":
                registrar(inventario, input("Código: "), input("Nombre: "),
                          input("Precio: "), input("Existencia: "))
                print("Producto registrado correctamente.")
            elif opcion == "2":
                consultar(inventario)
            elif opcion == "3":
                encontrados = buscar_por_nombre(inventario, input("Nombre a buscar: "))
                consultar(encontrados)
            elif opcion == "4":
                producto = actualizar_existencia(inventario, input("Código: "),
                                                 input("Cantidad a sumar (negativa para restar): "))
                print(f"Nueva existencia de {producto.nombre}: {producto.existencia}")
            elif opcion == "5":
                print("Hasta luego.")
                break
            else:
                print("Opción no válida.")
        except ValueError as error:
            print(f"Error: {error}")
        except EOFError:
            break


def demo():
    """Verificación no interactiva, útil después de un despliegue."""
    inventario = []
    registrar(inventario, "P001", "Teclado", 350, 10)
    registrar(inventario, "P002", "Mouse", 180, 5)
    print("Sistema de Inventario - verificación")
    print(f"Productos registrados: {len(inventario)}")
    actualizar_existencia(inventario, "P001", 5)
    consultar(inventario)
    encontrados = buscar_por_nombre(inventario, "mouse")
    print(f"Búsqueda 'mouse': {[p.nombre for p in encontrados]}")
    print("Verificación correcta.")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        menu()
