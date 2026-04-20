def agregar_producto(inv, nombre, cantidad, precio):
    inv[nombre] = {"cantidad": cantidad, "precio": precio}

def eliminar_producto(inv, nombre):
    if nombre in inv: del inv[nombre]

def calcular_valor_total(inv):
    return sum(d["cantidad"] * d["precio"] for d in inv.values())

def mostrar_inventario(inv):
    for n, d in inv.items():
        print(f"{n}: {d['cantidad']} unidades, ${d['precio']} c/u")

# Programa principal
inventario = {}
while True:
    print("\n1) Agregar 2) Eliminar 3) Mostrar 4) Valor total 5) Salir")
    op = int(input("Opción: "))
    if op==1:
        n = input("Fruta: ")
        c = int(input("Cantidad: "))
        p = int(input("Precio: "))
        agregar_producto(inventario,n,c,p)
    elif op==2:
        n = input("Fruta a eliminar: ")
        eliminar_producto(inventario,n)
    elif op==3:
        mostrar_inventario(inventario)
    elif op==4:
        print("Valor total:", calcular_valor_total(inventario))
    elif op==5:
        break
