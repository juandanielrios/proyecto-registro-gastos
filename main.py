while True:
    print("=====CONTROL DE GASTOS=====")

    print("1. Agregar gasto")
    print("2. Ver gastos")
    print("3. Ver resumen")
    print("4. Salir")
    print("Seleccione una opción")

    opcion = input("Ingrese la opción:")

    if opcion == "1":
        print("Agregar gasto")

    elif opcion == "2":
        print("Ver gastos")

    elif opcion == "3":
        print("Ver resumen")

    elif opcion == "4":
        print("¡Hasta luego!")
        break

    else:
        print("Opción inválida, por favor seleccione una opción válida.")

    