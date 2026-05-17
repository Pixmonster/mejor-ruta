import sys
from datos_estaciones import obtener_vecinos, calcular_heuristica, obtener_todas_las_estaciones
from funcion_busqueda import algoritmo_a_estrella
sys.stdout.reconfigure(encoding="utf-8")

def separador():
    print("-" * 52)

def mostrar_analisis(inicio, destino):
    estaciones = obtener_todas_las_estaciones()

    print()
    print("=" * 52)
    print(" SISTEMA DE ANALISIS DE RUTAS DEL METRO DE MEDELLIN")
    print("=" * 52)
    print()
    print("* INICIANDO EL ANALISIS DE TU RUTA...")
    print(f"   Origen  : {inicio}")
    print(f"   Destino : {destino}")
    print()
    print("* REVISANDO TODAS LAS MEJORES RUTAS POSIBLES...")
    print()

    rutas_descartadas = []

    for estacion in estaciones:
        if estacion in (inicio, destino):
            continue

        ruta_via, tiempo_via = algoritmo_a_estrella(
            inicio, estacion,
            obtener_vecinos, calcular_heuristica
        )
        ruta_fin, tiempo_fin = algoritmo_a_estrella(
            estacion, destino,
            obtener_vecinos, calcular_heuristica
        )

        if ruta_via and ruta_fin:
            rutas_descartadas.append({
                "via": estacion,
                "tiempo": tiempo_via + tiempo_fin
            })

        print(f"   Analizando la ruta via: {estacion}")

    print()

    ruta_optima, tiempo_optimo = algoritmo_a_estrella(
        inicio, destino,
        obtener_vecinos, calcular_heuristica
    )

    print()
    separador()
    print(">> DESCARTANDO RUTAS NO OPTIMAS...")
    separador()
    print()

    mostradas = 0
    for r in sorted(rutas_descartadas, key=lambda x: x["tiempo"]):
        if r["tiempo"] > tiempo_optimo:
            print(f"  [X] Ruta via \"{r['via']}\" DESCARTADA")
            print(f"      -> TIEMPO {r['tiempo']} min > tiempo optimo {tiempo_optimo} min")
            mostradas += 1
            if mostradas >= 6:
                break

    restantes = sum(1 for r in rutas_descartadas if r["tiempo"] > tiempo_optimo) - mostradas
    if restantes > 0:
        print(f"   y {restantes} rutas mas descartadas por mayor tiempo, por lo cual no son optimas")

    print()
    separador()

    if ruta_optima:
        print("* SE ENCONTRO LA RUTA MAS OPTIMA:")
        print()

        for i, estacion in enumerate(ruta_optima):
            if i == 0:
                print(f"  [INICIO] {estacion}")
            elif i == len(ruta_optima) - 1:
                print(f"  [FIN]    {estacion}")
            else:
                print(f"    |      {estacion}")

        print()
        separador()
        print(f"  EL TOTAL DE PARADAS RECORRIDAS ES DE : {len(ruta_optima) - 1}")
        print(f"  TIEMPO TOTAL       : {tiempo_optimo} minutos")
        separador()
        print()
        print(f"LA MEJOR RUTA ES: {'   ->   '.join(ruta_optima)}")
    else:
        print(f"[X] No se encontro ninguna ruta entre {inicio} y {destino}.")

    print()

def seleccionar_estacion(mensaje, estaciones):
    print(f"\n{mensaje}")
    separador()
    for i, e in enumerate(estaciones, 1):
        print(f"  {str(i).zfill(2)}  {e}")
    separador()

    while True:
        try:
            idx = int(input("  Numero de estacion: ").strip()) - 1
            if 0 <= idx < len(estaciones):
                return estaciones[idx]
            print("  Numero fuera de rango. Intenta de nuevo.")
        except ValueError:
            print("  Ingresa un numero valido.")

def main():
    estaciones = obtener_todas_las_estaciones()

    print("\n  METRO BUSCADOR DE RUTAS OPTIMAS DE MEDELLIN\n")

    while True:
        inicio  = seleccionar_estacion("Selecciona la estacion de ORIGEN:", estaciones)
        destino = seleccionar_estacion("Selecciona la estacion de DESTINO:", estaciones)

        if inicio == destino:
            print("\n  Advertencia: El origen y destino son iguales. Elige una diferente.")
            continue

        mostrar_analisis(inicio, destino)

        if input("  DESEA BUSCAR OTRA RUTA? : ").strip().lower() != "si":
            print("\n  HASTA LUEGO.\n")
            break

if __name__ == "__main__":
    main()
