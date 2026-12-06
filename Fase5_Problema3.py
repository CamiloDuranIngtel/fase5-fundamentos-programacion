# ==============================================================================
# Nombre del estudiante: Camilo Andrés Torres Durán
# Grupo: 213022
# Programa: Ingeniería en Telecomunicaciones
# Curso: Fundamentos de Programación - Fase 5 
# Código Fuente: Autoría propia
# ==============================================================================

def calcular_reabastecimiento(stock_actual, stock_minimo):
    """
    Evalúa el nivel de inventario de un artículo y determina
    la cantidad exacta que se debe solicitar.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte(inventario):
    """
    Recorre la matriz de inventario e imprime el reporte tabulado.
    """
    print("\n===============================================================")
    print("         REPORTE DE REABASTECIMIENTO DE INVENTARIO             ")
    print("===============================================================")
    print(f"{'CÓDIGO':<10} | {'ARTÍCULO':<28} | {'ACTUAL':<6} | {'MÍNIMO':<6} | {'A PEDIR'}")
    print("-" * 63)

    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_reabastecimiento(stock_actual, stock_minimo)
        print(f"{codigo:<10} | {nombre:<28} | {stock_actual:<6} | {stock_minimo:<6} | {cantidad_pedir} und.")

    print("===============================================================\n")


def actualizar_stock(inventario):
    """
    Permite modificar el stock actual y mínimo de un artículo existente.
    """
    codigo_buscar = input("Ingrese el código del artículo a modificar (ej. ART-001): ").strip().upper()
    for articulo in inventario:
        if articulo[0] == codigo_buscar:
            print(f"Artículo encontrado: {articulo[1]} (Actual: {articulo[2]}, Mínimo: {articulo[3]})")
            articulo[2] = int(input("Ingrese el nuevo stock actual: "))
            articulo[3] = int(input("Ingrese el nuevo stock mínimo requerido: "))
            print("-> Valores actualizados correctamente.")
            return
    print("-> Código no encontrado en el inventario.")


def ejecutar_inventario():
    # Matriz bidimensional inicial con 5 artículos
    inventario = [
        ["ART-001", "Router Wi-Fi Dual Band", 4, 10],
        ["ART-002", "Cable UTP Cat 6 (Caja)", 15, 12],
        ["ART-003", "Switch 8 Puertos Gigabit", 2, 6],
        ["ART-004", "Conectores RJ45 (Bolsa x100)", 20, 20],
        ["ART-005", "Patch Cord 2m Cat 6", 7, 15]
    ]

    while True:
        print("--- MENÚ DE GESTIÓN DE INVENTARIO ---")
        print("1. Ver reporte de reabastecimiento")
        print("2. Modificar valores de stock de un artículo")
        print("3. Salir")
        opcion = input("Seleccione una opción (1-3): ")

        if opcion == "1":
            mostrar_reporte(inventario)
        elif opcion == "2":
            actualizar_stock(inventario)
        elif opcion == "3":
            print("Finalizando el programa...")
            break
        else:
            print("Opción no válida. Intente nuevamente.\n")


if __name__ == "__main__":
    ejecutar_inventario()