class Numero:
    def __init__(self, Numero):
        self.Numero = Numero

    def EvaluarNumero(self):
        if self.Numero % 2 != 0:
            print("El número es impar")
            if self.Numero == 7:
                print("El número ingresado es un comodín")
        else:
            print("par")
            if self.Numero == 10:
                print("El número ingresado es 10")

    def sumar(self, numerosumar):
        return self.Numero + numerosumar


if __name__ == "__main__":
    numeroevaluar = Numero(int(input("Ingrese un número: ")))
    numeroevaluar.EvaluarNumero()
    sumarealizada = numeroevaluar.sumar(8)
    print("La suma realizada es:", sumarealizada)
