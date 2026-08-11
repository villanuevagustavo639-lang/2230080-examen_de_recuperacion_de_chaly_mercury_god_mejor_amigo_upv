import pytest
from restaurante.services import GestorRestaurante

@pytest.fixture
def gestor_lleno():
    g = GestorRestaurante()
    g.registrar_platillo({"codigo": "P01", "nombre": "Tacos", "categoria": "Mexicana", "precio": 50.0, "disponible": True})
    g.registrar_platillo({"codigo": "P02", "nombre": "Pizza", "categoria": "Italiana", "precio": 150.0, "disponible": True})
    g.registrar_platillo({"codigo": "P03", "nombre": "Agua", "categoria": "Bebidas", "precio": 20.0, "disponible": False})
    return g

# 1. Prueba de funcionamiento normal (Registro y búsqueda)
def test_buscar_platillo_existente(gestor_lleno):
    resultado = gestor_lleno.buscar_por_codigo("P01")
    assert resultado is not None
    assert resultado["nombre"] == "Tacos"

# 2. Prueba de funcionamiento normal (Cálculo de promedio)
def test_calcular_precio_promedio(gestor_lleno):
    promedio = gestor_lleno.calcular_precio_promedio()
    assert promedio == 73.33

# 3. Prueba de funcionamiento normal (Filtro por categoría)
def test_filtrar_por_categoria(gestor_lleno):
    mexicanos = gestor_lleno.filtrar_por_categoria("Mexicana")
    assert len(mexicanos) == 1
    assert mexicanos[0]["nombre"] == "Tacos"

# 4. Caso límite (Platillo más caro)
def test_encontrar_platillo_mas_caro(gestor_lleno):
    caro = gestor_lleno.encontrar_platillo_mas_caro()
    assert caro["codigo"] == "P02"
    assert caro["precio"] == 150.0

# 5. Datos incorrectos o inválidos (Código duplicado)
def test_registrar_codigo_duplicado(gestor_lleno):
    with pytest.raises(ValueError):
        gestor_lleno.registrar_platillo({"codigo": "P01", "nombre": "Repetido", "categoria": "Mexicana", "precio": 30.0, "disponible": True})

# 6. Datos incorrectos o inválidos (Precio negativo)
def test_precio_negativo():
    g = GestorRestaurante()
    with pytest.raises(ValueError):
        g.registrar_platillo({"codigo": "P04", "nombre": "Error", "categoria": "Prueba", "precio": -10.0, "disponible": True})

# 7. Búsqueda o consulta sin resultados (Código inexistente)
def test_buscar_platillo_inexistente(gestor_lleno):
    resultado = gestor_lleno.buscar_por_codigo("P99")
    assert resultado is None

# 8. Búsqueda o categoría sin resultados
def test_filtrar_categoria_vacia(gestor_lleno):
    resultado = gestor_lleno.filtrar_por_categoria("Japonesa")
    assert len(resultado) == 0