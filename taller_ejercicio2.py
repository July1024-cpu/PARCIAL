def suma(a, b): return a + b
def resta(a, b): return a - b
def multiplicacion(a, b): return a * b
def division(a, b): return a // b 
def raiz(x): return int(x ** 0.5)
def exponente(base, exp):
    r = 1
    for _ in range(exp): r = multiplicacion(r, base)
    return r

def factorial(n):
    r = 1
    for i in range(1, n+1): r = multiplicacion(r, i)
    return r

def inversa(x): return f"1/{x}" 


print("1) Suma 2) Resta 3) Multiplicación 4) División")
print("5) Raíz cuadrada 6) Exponente 7) Factorial 8) Inversa")

op = int(input("Elige opción: "))

if op in [1,2,3,4,6]:
    a = int(input("Número 1: "))
    b = int(input("Número 2: "))
    if op==1: print(suma(a,b))
    elif op==2: print(resta(a,b))
    elif op==3: print(multiplicacion(a,b))
    elif op==4: print(division(a,b))
    elif op==6: print(exponente(a,b))
elif op==5:
    x = int(input("Número: "))
    print(raiz(x))
elif op==7:
    n = int(input("Número: "))
    print(factorial(n))
elif op==8:
    x = int(input("Número: "))
    print(inversa(x))
else:
    print("Opción inválida")
