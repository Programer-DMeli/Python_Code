#eJERCICIO 2: 

registro_empleados = {
    "71234567": {"nombre": "Ana Flores", "sueldo": 2500.0},
    "72345678": {"nombre": "Luis Gomez", "sueldo": 1800.0},
    "73456789": {"nombre": "Carlos Ruiz", "sueldo": 3200.0},
    "74567890": {"nombre": "Maria Paz", "sueldo": 1500.0},
    "75678901": {"nombre": "Jorge Luna", "sueldo": 4100.0},
    "76789012": {"nombre": "Diana Rios", "sueldo": 2800.0}
}

#Definimos el valor del porcentaje de afp
porcentaje_afp = 0.10

for dni, datos in registro_empleados.items():
    # Calculamos el valor del AFP basado en su sueldo
    descuento = datos["sueldo"] * porcentaje_afp
    
    # Agregamos el nuevo dato al diccionario de esa persona
    datos["descuento_afp"] = descuento

# 3. Verificamos el resultado (mostramos a la primera persona para comprobar)
print(registro_empleados["76789012"]) 

