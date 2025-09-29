class Coche:
    def __init__(self, marca, modelo, año, velocidad=0):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.velocidad = velocidad

    def arrancar(self):
        return f"El {self.marca} {self.modelo} ha arrancado."

    def acelerar(self, incremento):
        self.velocidad += incremento
        return f"El coche acelera {incremento} km/h. Velocidad actual: {self.velocidad} km/h."

    def frenar(self, decremento):
        self.velocidad -= decremento
        if self.velocidad < 0:
            self.velocidad = 0
        return f"El coche frena {decremento} km/h. Velocidad actual: {self.velocidad} km/h."

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.año}) - Velocidad: {self.velocidad} km/h"


mi_coche = Coche("BMW", "E63 645ci", 2003)
print(mi_coche.arrancar())
print(mi_coche.acelerar(50))
print(mi_coche.frenar(20))
print(mi_coche)