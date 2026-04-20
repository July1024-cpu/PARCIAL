
temperaturas = [18, 20, 22, 23, 19, 23, 25, 23,
                27, 28, 29, 30, 31, 23, 28, 27,
                26, 24, 23, 22, 21, 20, 19, 18]


def promedio(lista):
    return sum(lista) / len(lista)


def extremos(lista):
    return max(lista), min(lista)


def dias_sobre_promedio(lista):
    prom = promedio(lista)
    return sum(1 for temp in lista if temp > prom)

print("Promedio del día:", promedio(temperaturas), "°C")
print("Temperatura más alta:", max(temperaturas), "°C")
print("Temperatura más baja:", min(temperaturas), "°C")
print("Horas por encima del promedio:", dias_sobre_promedio(temperaturas))
