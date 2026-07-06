# Problema de la Mochila 0/1 usando Fuerza Bruta
# Este metodo prueba todas las combinaciones posibles de productos.

productos = []
volumenes = []
rentabilidades = []

print("OPTIMIZACION DE PRODUCTOS - FUERZA BRUTA")
print("----------------------------------------")

n = int(input("Ingrese la cantidad de productos: "))

for i in range(n):
    print("\nProducto", i + 1)
    nombre = input("Nombre del producto: ")
    volumen = int(input("Volumen requerido: "))
    rentabilidad = int(input("Rentabilidad esperada: "))

    productos.append(nombre)
    volumenes.append(volumen)
    rentabilidades.append(rentabilidad)

capacidad = int(input("\nIngrese la capacidad maxima del almacen: "))

mejor_rentabilidad = 0
mejor_volumen = 0
mejor_productos = []

# La cantidad de combinaciones posibles es 2 elevado a n
total_combinaciones = 2 ** n

# Probar todas las combinaciones
for combinacion in range(total_combinaciones):
    volumen_total = 0
    rentabilidad_total = 0
    seleccion_actual = []

    for i in range(n):
        # Se revisa si el producto i pertenece a la combinacion actual
        tomar_producto = (combinacion // (2 ** i)) % 2

        if tomar_producto == 1:
            volumen_total = volumen_total + volumenes[i]
            rentabilidad_total = rentabilidad_total + rentabilidades[i]
            seleccion_actual.append(i)

    # Solo se acepta la combinacion si no supera la capacidad
    if volumen_total <= capacidad:
        if rentabilidad_total > mejor_rentabilidad:
            mejor_rentabilidad = rentabilidad_total
            mejor_volumen = volumen_total
            mejor_productos = seleccion_actual

# Mostrar resultados
print("\nRESULTADOS")
print("----------------------------------------")
print("Capacidad maxima del almacen:", capacidad)
print("Combinaciones evaluadas:", total_combinaciones)
print("Volumen total utilizado:", mejor_volumen)
print("Rentabilidad maxima obtenida:", mejor_rentabilidad)

print("\nProductos seleccionados:")
for indice in mejor_productos:
    print("-", productos[indice],
          "| Volumen:", volumenes[indice],
          "| Rentabilidad:", rentabilidades[indice])
