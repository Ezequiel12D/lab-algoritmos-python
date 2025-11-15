def ejercicio1():
    print("\nEjercicio 1")
    a = int(input("Ingrese el primer número: "))
    b = int(input("Ingrese el segundo número: "))
    print("La suma es:", a + b)


def ejercicio2():
    print("\nEjercicio 2")
    total = 0
    for i in range(4):
        num = int(input(f"Ingrese el número {i+1}: "))
        total += num
    print("La suma total es:", total)


def ejercicio3():
    print("\nEjercicio 3")
    lado1 = int(input("Ingrese el primer lado del rectángulo: "))
    lado2 = int(input("Ingrese el segundo lado: "))
    superficie = lado1 * lado2
    print("La superficie del rectángulo es:", superficie)


def ejercicio4():
    print("\nEjercicio 4")
    lado = float(input("Ingrese el lado del cuadrado: "))
    superficie = lado * lado
    print("La superficie del cuadrado es:", superficie)


def ejercicio5():
    print("\nEjercicio 5")
    h = int(input("Horas: "))
    m = int(input("Minutos: "))
    s = int(input("Segundos: "))
    total = h * 3600 + m * 60 + s
    print("El total en segundos es:", total)
    print("¿Es conveniente usar h/m/s según la info?: Sí, porque evita valores no válidos.")


def ejercicio6():
    print("\nEjercicio 6")
    base = float(input("Base del triángulo: "))
    altura = float(input("Altura del triángulo: "))
    superficie = (base * altura) / 2
    print("La superficie del triángulo es:", superficie)
    print("¿Conviene usar base/altura? Sí, siempre que sean constantes y válidas.")


def ejercicio7():
    print("\nEjercicio 7")
    nums = []
    for i in range(6):
        n = float(input(f"Ingrese el número real {i+1}: "))
        nums.append(n)
    promedio = sum(nums) / 6
    print("El promedio es:", promedio)


def ejercicio8():
    print("\nEjercicio 8")
    parcial = int(input("Ingrese la nota del parcial: "))
    total = int(input("Ingrese la nota total: "))
    porcentaje = (parcial / total) * 100
    print(f"La primera representa el {porcentaje:.2f}% de la segunda.")
    print("Tipo de datos recomendado: float.")


def ejercicio9():
    print("\nEjercicio 9")
    fecha = input("Ingrese la fecha en formato DDMMYYYY: ")

    dia = int(fecha[0:2])
    mes = int(fecha[2:4])
    año = int(fecha[4:8])

    print("Día:", dia)
    print("Mes:", mes)
    print("Año:", año)


def ejercicio10():
    print("\nEjercicio 10")
    print("Calificación final del estudiante según reglamento:")

    parciales = float(input("Promedio de exámenes parciales: "))
    practicos = float(input("Promedio de trabajos prácticos: "))
    integrador = float(input("Nota del examen integrador: "))

    final = parciales * 0.30 + practicos * 0.20 + integrador * 0.50

    print("La calificación final es:", round(final, 2))


def ejercicio11():
    print("\nEjercicio 11")

    sueldo_base = 5500
    autos = int(input("Número de autos vendidos: "))
    valor_auto = float(input("Valor promedio de cada auto vendido: "))

    comision_por_auto = autos * 200
    comision_extra = autos * (valor_auto * 0.05)

    salario_total = sueldo_base + comision_por_auto + comision_extra

    print("El salario total del vendedor es:", salario_total)

def main():
    while True:
        print("\n===== MENÚ DE EJERCICIOS (PYTHON) =====")
        print("1  - Suma de 2 números")
        print("2  - Suma de 4 números")
        print("3  - Superficie de rectángulo")
        print("4  - Superficie de cuadrado")
        print("5  - Convertir h/m/s a segundos")
        print("6  - Superficie de triángulo")
        print("7  - Promedio de 6 números")
        print("8  - Porcentaje entre 2 valores")
        print("9  - Separar fecha DDMMYYYY")
        print("10 - Calificación final estudiante")
        print("11 - Salario del vendedor de autos")
        print("0  - SALIR")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ejercicio1()
        elif opcion == "2":
            ejercicio2()
        elif opcion == "3":
            ejercicio3()
        elif opcion == "4":
            ejercicio4()
        elif opcion == "5":
            ejercicio5()
        elif opcion == "6":
            ejercicio6()
        elif opcion == "7":
            ejercicio7()
        elif opcion == "8":
            ejercicio8()
        elif opcion == "9":
            ejercicio9()
        elif opcion == "10":
            ejercicio10()
        elif opcion == "11":
            ejercicio11()
        elif opcion == "0":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")


if __name__ == "__main__":
    main()
