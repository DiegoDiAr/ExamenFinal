Algoritmo Mochila_Fuerza_Bruta
	Definir n, capacidad, i, combinacion, total_combinaciones Como Entero
	Definir volumen_total, rentabilidad_total Como Entero
	Definir mejor_volumen, mejor_rentabilidad Como Entero
	Definir tomar_producto Como Entero
	
	Escribir "Ingrese la cantidad de productos:"
	Leer n
	Escribir "Ingrese la capacidad maxima del almacen:"
	Leer capacidad
	
	Dimension volumen[n]
	Dimension rentabilidad[n]
	
	Para i <- 1 Hasta n Hacer
		Escribir "Ingrese el volumen del producto ", i, ":"
		Leer volumen[i]
		Escribir "Ingrese la rentabilidad del producto ", i, ":"
		Leer rentabilidad[i]
	FinPara
	
	mejor_rentabilidad <- 0
	mejor_volumen <- 0
	total_combinaciones <- 2 ^ n
	
	Para combinacion <- 0 Hasta total_combinaciones - 1 Hacer
		volumen_total <- 0
		rentabilidad_total <- 0
		
		Para i <- 1 Hasta n Hacer
			tomar_producto <- trunc(combinacion / (2 ^ (i - 1))) MOD 2
			Si tomar_producto = 1 Entonces
				volumen_total <- volumen_total + volumen[i]
				rentabilidad_total <- rentabilidad_total + rentabilidad[i]
			FinSi
		FinPara
		
		Si volumen_total <= capacidad Entonces
			Si rentabilidad_total > mejor_rentabilidad Entonces
				mejor_rentabilidad <- rentabilidad_total
				mejor_volumen <- volumen_total
			FinSi
		FinSi
	FinPara
	
	Escribir "Combinaciones evaluadas: ", total_combinaciones
	Escribir "Volumen utilizado: ", mejor_volumen
	Escribir "Rentabilidad maxima obtenida: ", mejor_rentabilidad
FinAlgoritmo
