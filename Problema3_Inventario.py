# Carolina Muñoz Rengifo
# Ingenieria de Sistemas
# Fundamentos de programación
# Grupo  213022_631 
# Fase 5 - Problema 3: Reabastecimiento de inventario

def calcular_pedido(stock_actual,stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

inventario = [
    ["L01", "Cuaderno cuadriculado", 5, 15],
    ["L02", "Lápiz", 30, 20],
    ["L03", "Resaltador", 8, 8],
    ["L04", "Resma de papel carta", 2, 10],
    ["L05", "Borrador", 14, 10]
]

print("\033[1m--------------- REPORTE DE REABASTECIMIENTO DE INVENTARIO ---------------\033[0m")
print(f"\033[1m{'CÓDIGO':<8} | {'ARTÍCULO':<22} | {'STOCK ACTUAL':<14} | {'STOCK MÍNIMO':<13} | {'PEDIR':<6}\033[0m")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    actual = articulo[2]
    minimo = articulo[3]
    

    cantidad_pedir = calcular_pedido(actual, minimo)
    
    print(f"{codigo:<8} | {nombre:<22} | {actual:<14} | {minimo:<13} | {cantidad_pedir:<6}")  