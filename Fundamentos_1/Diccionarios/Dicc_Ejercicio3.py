# ___SISTEMA DE INVENTARIO DE PRODUCTOS

# --Cada producto tendrá-- Nombre, precio, stock
# --Operaciones: Agregar, Actualizar, Eliminar, Buscar, filtrar productos sin stock,
# --calcular valor total del inventario, disminuir el stock automáticamente,
# --guardar datos en archivo de texto, salir

inventario = {}


def agregar_producto():
    producto = input("Ingresa el nombre del Producto: ").strip()
    if not producto:
        print("El nombre no puede estar vacío")
        return

    if producto in inventario:
        print("Producto ya existe")
        return

    try:
        precio = float(input("Ingresa el precio del producto: "))
        stock = int(input("Ingresa el stock del producto: "))
    except ValueError:
        print("Precio y stock deben ser valores numéricos")
        return

    if precio < 0 or stock < 0:
        print("Precio y stock no pueden ser negativos")
        return

    inventario[producto] = {"precio": precio, "stock": stock}
    print(f"Producto {producto} agregado exitosamente")


def actualizar_producto():
    producto = input("Ingresa el nombre del Producto: ").strip()
    if producto not in inventario:
        print("Producto no se encuentra en el Inventario")
        return

    try:
        new_precio = float(input("Ingresa un nuevo precio del producto: "))
        new_stock = int(input("Ingresa un nuevo stock del producto: "))
    except ValueError:
        print("Precio y stock deben ser valores numéricos")
        return

    if new_precio < 0 or new_stock < 0:
        print("Precio y stock no pueden ser negativos")
        return

    inventario[producto]["precio"] = new_precio
    inventario[producto]["stock"] = new_stock
    print(f"Producto {producto} actualizado correctamente")


def eliminar_producto():
    nombre = input("Ingrese el producto a eliminar: ").strip()
    if nombre in inventario:
        inventario.pop(nombre)
        print(f"Producto {nombre} eliminado correctamente")
    else:
        print("El producto no existe")


def buscar_producto():
    producto = input("Ingresa el producto a buscar: ").strip().lower()
    for nombre, datos in inventario.items():
        if nombre.lower() == producto:
            print(f"Producto encontrado: {nombre}: Precio ${datos['precio']}, Stock: {datos['stock']}")
            return
    print("Producto no encontrado")


def filtrar_stock():
    min_stock = int(input("Ingresa el minimo de stock: "))
    productos_sinstock = {k: v for k, v in inventario.items() if v["stock"] <= min_stock}

    if productos_sinstock:
        print("Productos con bajo stock")
        print(productos_sinstock)
    else:
        print("No se encontraron productos con min stock")


def calcular_stock():
    valor_stock = 0
    for _, datos in inventario.items():
        valor_stock += datos["precio"] * datos["stock"]

    if inventario:
        print(f"El valor total del inventario es: ${valor_stock}")
    else:
        print("El inventario está vacío")


def stock_automatico():
    producto = input("Ingresa el nombre del producto: ").strip()
    for nombre, datos in inventario.items():
        if nombre == producto.lower():
            print(f"Nombre: {nombre} Precio: {datos['precio']}, Stock: {datos['stock']}")
    try:
        cantidad = int(input("Ingresa la nueva cantidad a disminuir: "))
    except ValueError:
        print("La cantidad debe ser un número entero")
        return
    
    if producto in inventario:
        if inventario[producto]["stock"] >= cantidad:
            inventario[producto]["stock"] -= cantidad
            print(f"Producto {producto} actualizado correctamente")
        else:
            print("Stock insuficiente")
    else:
        print("Producto no encontrado en la tienda")


def registro_inventario():
    with open("inventario.txt", "w", encoding="utf-8") as archivo:
        archivo.write("--------Registro de Inventario-------------\n")
        for nombre, datos in inventario.items():
            archivo.write(f"{nombre}: Precio ${datos['precio']}, Stock: {datos['stock']}\n")
        print("Datos guardados correctamente en el archivo inventario.txt")


def mostrar_productos():
    if inventario:
        print("Productos en el inventario:")
        for nombre, datos in inventario.items():
            print(f"{nombre}: Precio ${datos['precio']}, Stock: {datos['stock']}")
    else:
        print("El inventario está vacío")


def main():
    while True:
        print("*" * 30)
        print("1.- Agregar producto")
        print("2.- Actualizar producto por Nombre")
        print("3.- Eliminar producto por Nombre")
        print("4.- Buscar producto")
        print("5.- Filtrar productos sin stock")
        print("6.- Calcular valor total del inventario")
        print("7.- Disminuir stock")
        print("8.- Guardar datos en un archivo")
        print("9.- Mostrar todos los producto")
        print("10.- Salir")

        try:
            opcion = int(input("Ingresa una opcion: "))
        except ValueError:
            print("Ingrese una opcion valida")
            continue

        if opcion == 1:
            agregar_producto()
        elif opcion == 2:
            actualizar_producto()
        elif opcion == 3:
            eliminar_producto()
        elif opcion == 4:
            buscar_producto()
        elif opcion == 5:
            filtrar_stock()
        elif opcion == 6:
            calcular_stock()
        elif opcion == 7:
            stock_automatico()
        elif opcion == 8:
            registro_inventario()
        elif opcion == 9:
            mostrar_productos()
        elif opcion == 10:
            print("Saliendo del programa")
            break
        else:
            print("Ingresa una opcion valida")


if __name__ == "__main__":
    main()












          