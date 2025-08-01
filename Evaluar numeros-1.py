def evaluar_numero(numero):
    if numero == 7:
        print("Se ha ingresado un comodín")
    elif numero == 10:
        print("El número ingresado es 10")
    elif numero % 2 == 0:
        print("El número ingresado es par")
    else:
        print("El número ingresado es impar")

def main():
    while True:
        try:
            entrada = int(input("Ingrese el número a evaluar (o presione Ctrl+C para salir): "))
            evaluar_numero(entrada)
        except ValueError:
            print("Entrada no válida. Por favor ingrese un número entero.")
        except KeyboardInterrupt:
            print("\nPrograma finalizado por el usuario.")
            break

if __name__ == "__main__":
    main()
