# ==========================================
# PROBLEMA 2 - MENÚ DE RESTAURANTE
# ==========================================

# Matriz del menú
menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 32000],
    ["Ensalada", "Saludable", 18000],
    ["Pasta", "Italiana", 28000],
    ["Taco", "Mexicana", 22000],
    ["Sushi", "Japonesa", 45000]
]

# Categoría aplicar descuento
categoria_objetivo = "Comida Rapida"

# Precio mínimo para aplicar promoción
umbral_precio = 30000


# Función calcular precio final
def calcular_precio_final(precio_base, categoria):

    # Validar condiciones
    if categoria == categoria_objetivo and precio_base > umbral_precio:

        descuento = precio_base * 0.15
        precio_final = precio_base - descuento

    else:
        precio_final = precio_base

    return precio_final


# Mostrar resultados
print("========= MENÚ DEL RESTAURANTE =========\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(precio_base, categoria)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", round(precio_final))
    print("-----------------------------------")
