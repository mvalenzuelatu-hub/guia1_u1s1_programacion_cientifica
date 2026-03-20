# INVENTARIO 
def main():
    inventario = {
        'teclado': 15,
        'mouse': 8,
        'monitor': 12,
        'usb': 3,
        'laptop': 5
    }

    print(" INVENTARIO INICIAL")
    for producto, cantidad in inventario.items():
        print(producto, ':', cantidad)

    # STOCK MENOR A 10
    bajo_stock = [producto for producto, cantidad in inventario.items() if cantidad < 10]
    print("\nProductos con bajo stock (<10):", bajo_stock)

    # TOTAL
    total_unidades = sum(inventario.values())
    print("\nTotal de unidades:", total_unidades)

    # MAYOR STOCK
    producto_max = max(inventario, key=inventario.get)
    print("Producto con mayor stock:", producto_max)

    # AGREGAR NUEVOS PRODUCTOS
    inventario.update({
        'tablet': 7,
        'impresora': 2,
        'altavoces': 9,
        'router': 4,
        'smartphone': 11
    })

    print("INVENTARIO ACTUAL")
    for producto, cantidad in inventario.items():
        print(producto, ':', cantidad)

    # PROMEDIO Y PRODUCTOS MENORES A 5
    promedio, criticos = analizar_inventario(inventario)
    print("PROMEDIO DE STOCK:", promedio)
    print("PRODUCTOS CRITICOS:", criticos)


def analizar_inventario(inv):
    promedio = sum(inv.values()) / len(inv)
    criticos = [p for p, c in inv.items() if c < 5]
    return promedio, criticos


if __name__ == "__main__":
    main()