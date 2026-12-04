# Historial de versiones

## v1.0.2 — 2026-12-04

- Corrección del error detectado durante las pruebas: el nombre del producto vuelve a mostrarse correctamente (en v1.0.1 se mostraba el código).
- El paquete de distribución ya no incluye archivos compilados temporales (`__pycache__`).
- Validación satisfactoria de la funcionalidad Producto: 7 de 7 pruebas.

## v1.0.1 — 2026-12-04 (no publicada)

- Versión de prueba con un error intencional en la visualización del nombre del producto.
- El workflow de liberación detectó el error al ejecutar las pruebas (CP03, CP06 y CP07 fallaron) y se detuvo sin publicar la versión.

## v1.0.0 — 2026-12-04

- Primera versión del Sistema de Inventario.
- Incorporación de la funcionalidad Producto: código, nombre, precio, existencia y visualización de sus datos.
- Búsqueda de productos por código y por nombre.
- Programa principal con menú para registrar, consultar y buscar productos.
- Implementación de pruebas automatizadas (CP01 – CP07) y workflows de construcción, pruebas y liberación.
