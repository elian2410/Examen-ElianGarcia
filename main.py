from clases.areas import Areas

def menu():
    print("\n=== Calculadora de Áreas ===")
    print("1) Triángulo")
    print("2) Rectángulo")
    print("3) Circulo")
    print("0) Salir")

def main():
    a = Areas()  
    while True:
        menu()
        opcion = input("Elige una opción: ")

        if opcion == "0":
            print("Gracias por usar la calculadora espero un 10 :)")
            break

        elif opcion == "1":
            base, altura = a.leer_triangulo()
            area = a.area_triangulo(base, altura)
            a.mostrar_triangulo(area)

        elif opcion == "2":
            ancho, alto = a.leer_rectangulo()
            area = a.area_rectangulo(ancho, alto)
            a.mostrar_rectangulo(area)

        elif opcion == "3":
            radio = a.leer_circulo()
            area = a.area_circulo(radio)
            a.mostrar_circulo(area)

        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()
