
productos = {
    "Jugo Hit": 2500,
    "cheetos": 3000,
    "Platanitos": 2500,
    "Chicles": 500,
    "chocolatina": 1800
}

def cobrar(producto, pago):
    precio = productos[producto]
    if pago < precio:
        return None  
    return pago - precio  

print("Productos disponibles:")
for nombre, precio in productos.items():
    print(f"- {nombre}: ${precio}")

prod = input("\nElige un producto: ")
if prod in productos:
    pago = int(input("Ingresa el dinero: "))
    cambio = cobrar(prod, pago)

    if cambio is None:
        print("Le falta dinero.")
    elif cambio == 0:
        print(f"Has comprado {prod}. No hay cambio.")
    else:
        print(f"Has comprado {prod}. Tu cambio es ${cambio}")
else:
    print("Producto no válido.")
