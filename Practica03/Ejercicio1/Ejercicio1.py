import random

class Juego:
    def __init__(self, numero_de_vidas):
        self.numeroDeVidas = numero_de_vidas
        self.record = None 
    def reiniciaPartida(self):
        pass
    def actualizaRecord(self, intentos_actuales):
        if self.record is None or intentos_actuales < self.record:
            self.record = intentos_actuales
            print(f"¡Nuevo récord! Lo lograste en {self.record} intentos.")
        else:
            print(f"Has ganado. Tu récord actual sigue siendo de {self.record} intentos.")
    def quitaVida(self):
        self.numeroDeVidas -= 1
        return self.numeroDeVidas > 0
class JuegoAdivinaNumero(Juego):
    def __init__(self, numero_de_vidas):
        super().__init__(numero_de_vidas)
        self.numeroAAdivinar = 0
    def juega(self):
        self.reiniciaPartida()
        self.numeroAAdivinar = random.randint(0, 10)
        print("¡Bienvenido a Adivina el Número!")
        print("He pensado en un número entre el 0 y el 10. ¡Intenta adivinarlo!")
        intentos_realizados = 0
        while True:
            intento = int(input("Introduce tu número: "))
            intentos_realizados += 1
            if intento == self.numeroAAdivinar:
                print("¡Acertaste!!")
                self.actualizaRecord(intentos_realizados)
                return
            else:
                siguen_vidas = self.quitaVida()
                if siguen_vidas:
                    if intento < self.numeroAAdivinar:
                        print(f"Fallaste. El número a adivinar es MAYOR. Te quedan {self.numeroDeVidas} vidas.")
                    else:
                        print(f"Fallaste. El número a adivinar es MENOR. Te quedan {self.numeroDeVidas} vidas.")
                else:
                    print(f"¡Te has quedado sin vidas! El número era {self.numeroAAdivinar}.")
                    return
class Aplicacion:
    @staticmethod
    def main():
        juego = JuegoAdivinaNumero(numero_de_vidas=3)
        juego.juega()
if __name__ == "__main__":
    Aplicacion.main()