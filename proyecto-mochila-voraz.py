# Problema de selección de productos usando Algoritmo Voraz

productos = []
volumenes = []
rentabilidades = []
relaciones = []

print("OPTIMIZACIÓN DE PRODUCTOS - MÉTODO VORAZ")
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

    relacion = rentabilidad / volumen
    relaciones.append(relacion)

capacidad = int(input("\nIngrese la capacidad máxima del almacén: "))

# Crear una lista de índices para ordenar los productos
indices = []

for i in range(n):
    indices.append(i)

# Ordenar los productos por rentabilidad por volumen de mayor a menor
for i in range(n):
    for j in range(i + 1, n):
        if relaciones[indices[j]] > relaciones[indices[i]]:
            aux = indices[i]
            indices[i] = indices[j]
            indices[j] = aux

# Seleccionar productos usando el método voraz
capacidad_restante = capacidad
productos_seleccionados = []

volumen_total = 0
rentabilidad_total = 0

for indice in indices:
    if volumenes[indice] <= capacidad_restante:
        productos_seleccionados.append(indice)

        capacidad_restante = capacidad_restante - volumenes[indice]
        volumen_total = volumen_total + volumenes[indice]
        rentabilidad_total = rentabilidad_total + rentabilidades[indice]

# Mostrar resultados
print("\nRESULTADOS")
print("----------------------------------------")
print("Capacidad máxima del almacén:", capacidad)
print("Volumen total utilizado:", volumen_total)
print("Rentabilidad total obtenida:", rentabilidad_total)

print("\nProductos seleccionados:")

for indice in productos_seleccionados:
    print("-", productos[indice],
          "| Volumen:", volumenes[indice],
          "| Rentabilidad:", rentabilidades[indice],
          "| Rentabilidad/Volumen:", round(relaciones[indice], 2))