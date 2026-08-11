from restaurante.services import GestorRestaurante

def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN DE RESTAURANTE ---")
    print("1. Registrar platillo")
    print("2. Mostrar todos los platillos")
    print("3. Buscar platillo por código")
    print("4. Actualizar platillo")
    print("5. Eliminar platillo")
    print("6. Calcular precio promedio")
    print("7. Filtrar platillos por categoría")
    print("8. Mostrar platillo más caro")
    print("9. Salir")

def main():
    gestor = GestorRestaurante()

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            try:
                codigo = input("Código: ").strip()
                nombre = input("Nombre: ").strip()
                categoria = input("Categoría: ").strip()
                precio = float(input("Precio: "))
                disp_str = input("¿Está disponible? (s/n): ").strip().lower()
                disponible = True if disp_str == 's' else False

                platillo = {
                    "codigo": codigo,
                    "nombre": nombre,
                    "categoria": categoria,
                    "precio": precio,
                    "disponible": disponible
                }
                gestor.registrar_platillo(platillo)
                print("¡Platillo registrado con éxito!")
            except ValueError as e:
                print(f"Error en los datos: {e}")

        elif opcion == "2":
            platillos = gestor.obtener_todos()
            if not platillos:
                print("No hay platillos registrados.")
            else:
                for p in platillos:
                    estado = "Disponible"  "No disponible"
                    print(f"[{p['codigo']}] {p['nombre']} - {p['categoria']} - ${p['precio']} ({estado if p['disponible'] else 'No disponible'})")

        elif opcion == "3":
            codigo = input("Ingresa el código a buscar: ").strip()
            p = gestor.buscar_por_codigo(codigo)
            if p:
                print(f"Encontrado: {p['nombre']} | Categoría: {p['categoria']} | Precio: ${p['precio']}")
            else:
                print("Platillo no encontrado.")

        elif opcion == "4":
            codigo = input("Código del platillo a actualizar: ").strip()
            p = gestor.buscar_por_codigo(codigo)
            if not p:
                print("Platillo no encontrado.")
                continue
            
            try:
                nuevo_precio_str = input(f"Nuevo precio (actual: {p['precio']}, dejar en blanco para no cambiar): ").strip()
                nuevos_datos = {}
                if nuevo_precio_str:
                    nuevos_datos["precio"] = float(nuevo_precio_str)
                
                nueva_cat = input(f"Nueva categoría (actual: {p['categoria']}, dejar en blanco para no cambiar): ").strip()
                if nueva_cat:
                    nuevos_datos["categoria"] = nueva_cat

                gestor.actualizar_platillo(codigo, nuevos_datos)
                print("Platillo actualizado correctamente.")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "5":
            codigo = input("Código del platillo a eliminar: ").strip()
            try:
                gestor.eliminar_platillo(codigo)
                print("Platillo eliminado.")
            except KeyError as e:
                print(e)

        elif opcion == "6":
            promedio = gestor.calcular_precio_promedio()
            print(f"El precio promedio de los platillos es: ${promedio}")

        elif opcion == "7":
            cat = input("Ingresa la categoría a filtrar: ").strip()
            filtrados = gestor.filtrar_por_categoria(cat)
            if not filtrados:
                print(f"No hay platillos en la categoría '{cat}'.")
            else:
                for p in filtrados:
                    print(f"- {p['nombre']} (${p['precio']})")

        elif opcion == "8":
            caro = gestor.encontrar_platillo_mas_caro()
            if caro:
                print(f"El platillo más caro es: {caro['nombre']} con un precio de ${caro['precio']}")
            else:
                print("No hay platillos registrados.")

        elif opcion == "9":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    main()