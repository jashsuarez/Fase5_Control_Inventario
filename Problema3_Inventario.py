# FASE 5 - EVALUACION FINAL POA
# PROBLEMA 3: CONTROL DE INVENTARIO Y REABASTECIMIENTO

# Matriz con la informacion de los articulos
# [Codigo, Nombre, Stock actual, Stock minimo]

inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Impresora", 5, 12],
    ["A005", "Memoria USB", 25, 20]
]


# Funcion para calcular la cantidad que se debe solicitar
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Mostrar el informe del inventario
print("==========================================")
print("       INFORME DE REABASTECIMIENTO")
print("==========================================")

# Recorrer los articulos de la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Calcular la cantidad necesaria
    cantidad_pedir = calcular_pedido(
        stock_actual, stock_minimo
    )

    # Mostrar los resultados
    print("------------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad_pedir)

    if cantidad_pedir > 0:
        print("Estado: Necesita reabastecimiento")
    else:
        print("Estado: Stock suficiente")

print("------------------------------------------")
print("Fin del informe de inventario")
