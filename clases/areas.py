import math

class Areas:
    # TRIÁNGULO 
    def leer_triangulo(self):
        base = float(input("Base del triángulo: "))
        altura = float(input("Altura del triángulo: "))
        return base, altura

    def area_triangulo(self, base, altura):
        return (base * altura) / 2

    def mostrar_triangulo(self, area):
        print(f"Área del triángulo = {area}")


    # RECTÁNGULO
    def leer_rectangulo(self):
        ancho = float(input("Ancho del rectángulo: "))
        alto = float(input("Alto del rectángulo: "))
        return ancho, alto

    def area_rectangulo(self, ancho, alto):
        return ancho * alto

    def mostrar_rectangulo(self, area):
        print(f"Área del rectángulo = {area}")



    # CÍRCULO 
    def leer_circulo(self):
        radio = float(input("Radio del círculo: "))
        return radio
    def area_circulo(self, radio):
        return math.pi * (radio ** 2)

    def mostrar_circulo(self, area):
        print(f"Área del círculo = {area}")



  