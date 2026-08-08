#Drferencias de precio
producto = "Laptop"
precio = 2500.00
descuento = 0.2
descuentofinal = precio - (precio * descuento)
 #Presenramos  4 tipos de formateo Avanzado
 # Numero ONE
print("El metodo 1- Concatenacion")
print("El producto es: " + producto + " y su precio es: $" + str(precio)+ " y con descuento es: " + str(descuentofinal))
 
# Numero TWO
print("El metodo 2- Formateo con %")
print("El producto es: %s y su precio es: $%.2f y con descuento es: $%.2f" % (producto, precio, descuentofinal))

# Numero THREE
print("El metodo 3 - format():")
print("El producto es: {} y su precio es: ${:.2f} y con descuento es: ${:.2f}".format(producto, precio, descuentofinal))

# Numero FOUR
print("El metodo 4 - f-strings:")

precio_con_descuento = precio * (1 - descuento)
print(f"El producto es: {producto} y su precio es: ${precio:.2f} y con descuento del {descuento * 100}%: es: ${precio_con_descuento:.2f}")