# Menú y almacenamiento de tablas
historialTablas = {}

# Solicitar límites al usuario
limiteTablas = int(input("Ingrese número límite de tablas: "))
limiteMultiplicacion = int(input("Ingrese límite de la tabla: "))

# Ciclo for para generar tablas de multiplicar
for tablaBegin in range(1, limiteTablas + 1):
    print(f"\n--- Tabla del {tablaBegin} ---")

    # Ciclo interno para generar multiplicaciones
    for multiplicacion in range(1, limiteMultiplicacion + 1):
        resultado = tablaBegin * multiplicacion
        print(f"{tablaBegin} x {multiplicacion} = {resultado}")

        # Almacenamos el resultado automáticamente en nuestro diccionario (Create)
        historialTablas[(tablaBegin, multiplicacion)] = resultado

# Operaciones CRUD sencillas
while True:
    print("\n--- MENÚ CRUD ---")
    print("1. Leer un resultado específico")
    print("2. Actualizar un resultado")
    print("3. Eliminar una multiplicación")
    print("4. Salir")

    opcion = input("Seleccione una opción (1-4): ")

    if opcion == "1":
        # Read
        t = int(input("Ingrese el número de la tabla: "))
        m = int(input("Ingrese el multiplicador: "))
        if (t, m) in historialTablas:
            print(f"El resultado de {t} x {m} es: {historialTablas[(t, m)]}")
        else:
            print("Esa multiplicación no existe en el registro.")

    elif opcion == "2":
        # Update
        t = int(input("Ingrese el número de la tabla a modificar: "))
        m = int(input("Ingrese el multiplicador a modificar: "))
        if (t, m) in historialTablas:
            nuevoValor = int(input("Ingrese el nuevo resultado: "))
            historialTablas[(t, m)] = nuevoValor
            print("¡Resultado actualizado con éxito!")
        else:
            print("Esa multiplicación no existe en el registro.")

    elif opcion == "3":
        # Delete
        t = int(input("Ingrese el número de la tabla a eliminar: "))
        m = int(input("Ingrese el multiplicador a eliminar: "))
        if (t, m) in historialTablas:
            del historialTablas[(t, m)]
            print("¡Multiplicación eliminada del registro!")
        else:
            print("Esa multiplicación no existe en el registro.")

    elif opcion == "4":
        print("Saliendo del programa. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Intente de nuevo.")


