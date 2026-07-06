Algoritmo Mochila_Programacion_Dinamica
	Definir n, capacidad, i, c Como Entero
	Definir incluir, no_incluir Como Entero
	Definir rentabilidad_maxima Como Entero
	
	Escribir "Ingrese la cantidad de productos:"
	Leer n
	Escribir "Ingrese la capacidad maxima del almacen:"
	Leer capacidad
	
	Dimension volumen[n]
	Dimension rentabilidad[n]
	Dimension DP[n + 1, capacidad + 1]
	
	Para i <- 1 Hasta n Hacer
		Escribir "Ingrese el volumen del producto ", i, ":"
		Leer volumen[i]
		Escribir "Ingrese la rentabilidad del producto ", i, ":"
		Leer rentabilidad[i]
	FinPara
	
	Para i <- 0 Hasta n Hacer
		Para c <- 0 Hasta capacidad Hacer
			DP[i, c] <- 0
		FinPara
	FinPara
	
	Para i <- 1 Hasta n Hacer
		Para c <- 1 Hasta capacidad Hacer
			Si volumen[i] <= c Entonces
				incluir <- rentabilidad[i] + DP[i - 1, c - volumen[i]]
				no_incluir <- DP[i - 1, c]
				Si incluir > no_incluir Entonces
					DP[i, c] <- incluir
				SiNo
					DP[i, c] <- no_incluir
				FinSi
			SiNo
				DP[i, c] <- DP[i - 1, c]
			FinSi
		FinPara
	FinPara
	
	rentabilidad_maxima <- DP[n, capacidad]
	Escribir "Rentabilidad maxima obtenida: ", rentabilidad_maxima
FinAlgoritmo
