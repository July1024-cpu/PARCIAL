notas = {
    "Harry": [3.8, 4.0, 4.2],
    "Ron": [3.2, 3.8, 2.8],
    "Hermione": [5.0, 1.0, 2.5],
    "Draco": [4.5, 4.2, 5.0],
    "Neville": [2.5, 3.0, 3.2]
}

def promedio_simple(l): return sum(l)/len(l)
def promedio_ponderado(l): return l[0]*0.3 + l[1]*0.3 + l[2]*0.4


for est, l in notas.items():
    ps, pp = promedio_simple(l), promedio_ponderado(l)
    print(f"{est}- Simple: {ps:.2f}, Ponderado: {pp:.2f}")


mejor = max(notas, key=lambda e: promedio_ponderado(notas[e]))
print("\nMayor promedio:", mejor, promedio_ponderado(notas[mejor]))


aprobados = [est for est, l in notas.items() if promedio_ponderado(l) >= 3.0]
print("Aprobados:")
for nombre in aprobados:
    print(nombre)


for est, l in notas.items():
    prom = promedio_ponderado(l)
    estado = "aprobó" if prom >= 3.0 else "NO aprobó"
    print(f"{est}: {prom:.2f} → {est} {estado} la clase de la profesora McGonagall")

