# Nombre del estudiante: Edwin Leandro Toro Botero
# Grupo: 213022_274
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (213022)
# Actividad: Fase 5 - Evaluación Final POA
# Código Fuente: Autoría propia

"""
Problema 3: Se dispone de una matriz que contiene información de 
inventario y reabastecimiento de artículos.
"""

# R1: Matriz con al menos 5 artículos -> [Código, Nombre, Stock Actual, Stock Mínimo]
INVENTARIO_ARTICULOS = [
    [101, "Teclado Mecánico", 4, 10],
    [102, "Mouse Inalámbrico", 15, 12],
    [103, "Monitor 24 Pulgadas", 2, 8],
    [104, "Auriculares Gamer", 6, 6],
    [105, "Alfombrilla XL", 1, 5]
]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    R2: Determina la cantidad exacta a pedir para un artículo según las reglas de negocio.
    :param stock_actual: Un entero representando la existencia actual.
    :param stock_minimo: Un entero representando el stock de seguridad requerido.
    :return: Cantidad a solicitar (int)
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def evaluar_reabastecimiento(matriz_inventario):
    """
    R3 y R4: Procesa la matriz de inventario e imprime el informe formateado en consola.
    :param matriz_inventario: Lista de listas con los datos de los artículos.
    """
    print("=======================================================================")
    print("           SISTEMA DE CONTROL DE INVENTARIO Y REABASTECIMIENTO         ")
    print("=======================================================================")
    print(f"{'CÓDIGO':<8} | {'ARTÍCULO':<22} | {'STOCK':<6} | {'MÍNIMO':<6} | {'A PEDIR':<14}")
    print("-----------------------------------------------------------------------")

    articulos_reabastecer = 0

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Invocación de la función según regla de negocio
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        if cantidad_pedir > 0:
            articulos_reabastecer += 1
            estado = f"{cantidad_pedir} unidades"
        else:
            estado = "0 (Stock OK)"

        print(f"{codigo:<8} | {nombre:<22} | {stock_actual:<6} | {stock_minimo:<6} | {estado:<14}")

    print("=======================================================================")
    print(f"Total de artículos que requieren reabastecimiento: {articulos_reabastecer}")
    print("=======================================================================")


if __name__ == "__main__":
    evaluar_reabastecimiento(INVENTARIO_ARTICULOS)
