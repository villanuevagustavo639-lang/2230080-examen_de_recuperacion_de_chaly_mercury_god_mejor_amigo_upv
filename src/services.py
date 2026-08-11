class GestorRestaurante:
    def __init__(self):
        self.platillos = []

    def registrar_platillo(self, platillo: dict) -> bool:
        if any(p["codigo"] == platillo["codigo"] for p in self.platillos):
            raise ValueError(f"El código '{platillo['codigo']}' ya existe.")
        if platillo["precio"] < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.platillos.append(platillo)
        return True

    def obtener_todos(self) -> list:
        return self.platillos

    def buscar_por_codigo(self, codigo: str) -> dict | None:
        for p in self.platillos:
            if p["codigo"] == codigo:
                return p
        return None

    def actualizar_platillo(self, codigo: str, nuevos_datos: dict) -> bool:
        platillo = self.buscar_por_codigo(codigo)
        if not platillo:
            raise KeyError(f"No se encontró el platillo con código '{codigo}'.")
        
        if "precio" in nuevos_datos and nuevos_datos["precio"] < 0:
            raise ValueError("El precio no puede ser negativo.")

        platillo.update(nuevos_datos)
        return True

    def eliminar_platillo(self, codigo: str) -> bool:
        platillo = self.buscar_por_codigo(codigo)
        if not platillo:
            raise KeyError(f"No se encontró el platillo con código '{codigo}'.")
        self.platillos.remove(platillo)
        return True

    # --- Funciones particulares (Variante 06) ---
    def calcular_precio_promedio(self) -> float:
        if not self.platillos:
            return 0.0
        total = sum(p["precio"] for p in self.platillos)
        return round(total / len(self.platillos), 2)

    def filtrar_por_categoria(self, categoria: str) -> list:
        return [p for p in self.platillos if p["categoria"].lower() == categoria.lower()]

    def encontrar_platillo_mas_caro(self) -> dict | None:
        if not self.platillos:
            return None
        return max(self.platillos, key=lambda p: p["precio"])