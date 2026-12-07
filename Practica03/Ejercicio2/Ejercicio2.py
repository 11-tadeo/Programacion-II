import random
class Juego:
    def __init__(self, numero_de_vidas):
        self.numeroDeVidas = numero_de_vidas
        self.record = 0
    def reiniciaPartida(self):
        pass
    def actualizaRecord(self):
        print("¡Récord actualizado!")
    def quitaVida(self):
        self.numeroDeVidas -= 1
        return self.numeroDeVidas > 0
class JuegoAdivinaNumero(Juego):
    def __init__(self, numero_de_vidas):
        super().__init__(numero_de_vidas)
        self.numeroAAdivinar = 0
    def validaNumero(self, numero):
        if 0 <= numero <= 10:
            return True
        else:
            return False
    def juega(self):
        self.reiniciaPartida()
        self.numeroAAdivinar = random.randint(0, 10)
        print("\n--- NUEVO JUEGO: Adivina el Número (0 al 10) ---")
        print("He pensado en un número entre el 0 y el 10. ¡Intenta adivinarlo!")
        while True:
            try:
                intento = int(input("Introduce tu número: "))
            except ValueError:
                print("Por favor, introduce un número entero válido.")
                continue
            if not self.validaNumero(intento):
                print("Error: El número debe estar entre el 0 y el 10.")
                continue
            if intento == self.numeroAAdivinar:
                print("¡Acertaste!!")
                self.actualizaRecord()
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
class JuegoAdivinaPar(JuegoAdivinaNumero):
    def __init__(self, numero_de_vidas):
        super().__init__(numero_de_vidas)
    def validaNumero(self, numero):
        if not super().validaNumero(numero):
            print("Error: El número debe estar entre el 0 y el 10.")
            return False
        if numero % 2 == 0:
            return True
        else:
            print("Error: El número ingresado no es par.")
            return False
    def juega(self):
        self.reiniciaPartida()
        self.numeroAAdivinar = random.choice([0, 2, 4, 6, 8, 10])
        print("\n--- NUEVO JUEGO: Adivina el Número PAR ---")
        print("He pensado en un número PAR entre el 0 y el 10. ¡Intenta adivinarlo!")
        while True:
            try:
                intento = int(input("Introduce tu número par: "))
            except ValueError:
                print("Por favor, introduce un número entero válido.")
                continue
            if not self.validaNumero(intento):
                continue
            if intento == self.numeroAAdivinar:
                print("¡Acertaste!!")
                self.actualizaRecord()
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
class JuegoAdivinaImpar(JuegoAdivinaNumero):
    def __init__(self, numero_de_vidas):
        super().__init__(numero_de_vidas)
    def validaNumero(self, numero):
        if not super().validaNumero(numero):
            print("Error: El número debe estar entre el 0 y el 10.")
            return False        
        if numero % 2 != 0:
            return True
        else:
            print("Error: El número ingresado no es impar.")
            return False
    def juega(self):
        self.reiniciaPartida()
        self.numeroAAdivinar = random.choice([1, 3, 5, 7, 9])        
        print("\n--- NUEVO JUEGO: Adivina el Número IMPAR ---")
        print("He pensado en un número IMPAR entre el 0 y el 10. ¡Intenta adivinarlo!")
        while True:
            try:
                intento = int(input("Introduce tu número impar: "))
            except ValueError:
                print("Por favor, introduce un número entero válido.")
                continue
            if not self.validaNumero(intento):
                continue
            if intento == self.numeroAAdivinar:
                print("¡Acertaste!!")
                self.actualizaRecord()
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
        juego_normal = JuegoAdivinaNumero(numero_de_vidas=3)
        juego_par = JuegoAdivinaPar(numero_de_vidas=3)
        juego_impar = JuegoAdivinaImpar(numero_de_vidas=3)
        juego_normal.juega()
        juego_par.juega()
        juego_impar.juega()
if __name__ == "__main__":
    Aplicacion.main()