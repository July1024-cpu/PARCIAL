import random

def elegir_dificultad():
    print("Elige nivel de dificultad:")
    print("1) Fácil (10 intentos)")
    print("2) Medio (7 intentos)")
    print("3) Difícil (5 intentos)")
    op = int(input("Opción: "))
    if op == 1: return 10
    elif op == 2: return 7
    elif op == 3: return 5
    else:
        print("Opción inválida, se asigna nivel Medio.")
        return 7

def generar_numero():
    return random.randint(1, 100)

def jugar(intentos):
    secreto = generar_numero()
    print("\n¡Adivina el número secreto entre 1 y 100!")
    while intentos > 0:
        print("Intentos restantes:", intentos)
        num = int(input("Tu número: "))
        if num == secreto:
            print("¡Correcto! Ganaste.")
            return
        elif num < secreto:
            print("El número secreto es mayor.")
        else:
            print("El número secreto es menor.")
        intentos -= 1
    print("Perdiste. El número secreto era", secreto)

# Programa principal
intentos = elegir_dificultad()
jugar(intentos)

