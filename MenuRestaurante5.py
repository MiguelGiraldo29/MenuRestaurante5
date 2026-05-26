# Matriz del menú
menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 40000],
    ["Ensalada Cesar", "Saludable", 18000],
    ["Sushi", "Japonesa", 50000],
    ["Taco Mexicano", "Mexicana", 22000],
    ["Pasta Alfredo", "Italiana", 35000]
]

# Categoría objetivo y umbral
categoria_objetivo = "Comida Rapida"
umbral_precio = 30000

# Función para calcular precio final
def calcular_precio_final(categoria, precio):
    
    if categoria == categoria_objetivo and precio > umbral_precio:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio
    
    return precio_final

# Mostrar resultados
print("----- MENÚ DEL RESTAURANTE -----\n")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base}")
    print(f"Precio Final: ${precio_final}")
    print("-----------------------------")