
tareas = []

def mostrar_tareas():
    if not tareas:
        print("\nNo hay tareas aún.")
    else:
        print("\n--- LISTA DE TAREAS ---")
        for i, tarea in enumerate(tareas, start=1):
            estado = "Hecha" if tarea["hecha"] else "Pendiente"
            print(f"{i}. {tarea['nombre']} - {estado}")

def agregar_tarea():
    nombre = input("\nNombre de la tarea: ")
    tareas.append({"nombre": nombre, "hecha": False})
    print("Tarea agregada.")

def marcar_hecha():
    mostrar_tareas()
    if tareas:
        num = int(input("\nNúmero de la tarea a marcar como hecha: "))
        if 1 <= num <= len(tareas):
            tareas[num - 1]["hecha"] = True
            print(f"✅ Tarea '{tareas[num - 1]['nombre']}' marcada como hecha.")
        else:
            print("Número inválido.")

def eliminar_tarea():
    mostrar_tareas()
    if tareas:
        num = int(input("\nNúmero de la tarea a eliminar: "))
        if 1 <= num <= len(tareas):
            eliminada = tareas.pop(num - 1)
            print(f"❌ Tarea '{eliminada['nombre']}' eliminada.")
        else:
            print("Número inválido.")

# --- MENÚ PRINCIPAL ---
while True:
    print("\n===== MENÚ DE TAREAS =====")
    print("1. Ver tareas")
    print("2. Agregar tarea")
    print("3. Marcar tarea como hecha")
    print("4. Eliminar tarea")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        mostrar_tareas()
    elif opcion == "2":
        agregar_tarea()
    elif opcion == "3":
        marcar_hecha()
    elif opcion == "4":
        eliminar_tarea()
    elif opcion == "5":
        print("👋 Saliendo del programa...")
        break
    else:
        print("❌ Opción no válida, intenta de nuevo.")
