print("==============================================")
print("Nombre: SANTIAGO LOSADA CARDOSO")
print("Curso: Fundamentos de Programación")
print("Problema 4: Videoteca Digital")
print("==============================================")

def contar_titulos(catalogo, calificacion_minima, anio_limite):
    contador = 0
    titulos_cumplen = []

    for titulo in catalogo:
        if titulo[2] >= calificacion_minima and titulo[1] >= anio_limite:
            contador += 1
            titulos_cumplen.append(titulo[0])

    return contador, titulos_cumplen


catalogo = [
    ["Avatar", 2009, 8.5, "Ciencia Ficcion"],
    ["Titanic", 1997, 9.0, "Drama"],
    ["Avengers Endgame", 2019, 9.2, "Accion"],
    ["Joker", 2019, 8.8, "Drama"],
    ["Barbie", 2023, 7.8, "Comedia"],
    ["Dune", 2021, 8.7, "Ciencia Ficcion"],
    ["Oppenheimer", 2023, 9.1, "Drama"]
]

calificacion_minima = float(input("Ingrese la calificacion minima: "))
anio_limite = int(input("Ingrese el año limite: "))

resultado, titulos = contar_titulos(catalogo, calificacion_minima, anio_limite)

print("\nLos títulos que cumplen los criterios son:")
for titulo in titulos:
    print("-", titulo)

print("\nCantidad de titulos que cumplen los criterios:", resultado)

print("\nMuchas gracias por su atención.")
input("Presione ENTER para salir...")