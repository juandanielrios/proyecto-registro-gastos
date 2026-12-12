import json
import os

ARCHIVO = "gastos.json"

def cargar_gastos():
    if os.path.exists(ARCHIVO): #revisa si el archivo ya existe. La primera vez que corras el programa no existe, así que devuelve [] (lista vacía).
        with open(ARCHIVO, "r", encoding="utf-8") as archivo: #open(..., "r") abre para leer 
            return json.load(archivo)
    return []

def guardar_gastos(gastos):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo: # "w" abre para escribir.
        json.dump(gastos, archivo, indent=4, ensure_ascii=False)

gastos = cargar_gastos()

while True:
    print("=====CONTROL DE GASTOS=====")

    print("1. Agregar gasto")
    print("2. Ver gastos")
    print("3. Ver resumen")
    print("4. Salir")
    print("Seleccione una opción")

    opcion = input("Ingrese la opción:")

    if opcion == "1":
        descripcion = input("ingrese la descripcion del gasto: ")
        monto = float(input("ingrese el monto del gasto:"))
        categoria = input("ingrese la categoria del gasto:")

        gasto = {
            "descripcion": descripcion,
            "monto": monto,
            "categoria": categoria
        }

        gastos.append(gasto)
        guardar_gastos(gastos)
        print("Gasto agregado.")

    elif opcion == "2":
        if len(gastos) == 0:
            print("No hay gastos registrados. ")

        else:
            for gasto in gastos:
                print(f"Descripcion: {gasto['descripcion']}, Monto: {gasto['monto']}, Categoria: {gasto['categoria']}")

    elif opcion == "3":
        if len(gastos) == 0:
            print("No hay gastos registrados.")
            
        else:
            total = 0
            por_categoria = {}

            for gasto in gastos:
                total += gasto["monto"]

                categoria = gasto["categoria"]
                if categoria in por_categoria:
                    por_categoria[categoria] += gasto["monto"]
                else:
                    por_categoria[categoria] = gasto["monto"]

            print("===== RESUMEN =====")
            print(f"Total gastado: ${total}")
            print("Por categoría:")
            for categoria, monto in por_categoria.items():
                print(f"  - {categoria}: ${monto}")

    elif opcion == "4":
        print("¡Hasta luego!")
        break

    else:
        print("Opción inválida, por favor seleccione una opción válida.")

    