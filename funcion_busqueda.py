import heapq

def algoritmo_a_estrella(inicio, destino, func_vecinos, func_heuristica):
    """
    Desarrolla la mejor ruta entre la estación A y la estación B proporcionada por el usuario usando búsquedas heurísticas.
    """
    frontera = []
    heapq.heappush(frontera, (0, inicio))
    
    procedencia = {inicio: None}
    costo_real = {inicio: 0}
    
    while frontera:
        _, actual = heapq.heappop(frontera)
        
        if actual == destino:
            # Reconstrucción del camino
            ruta = []
            while actual:
                ruta.append(actual)
                actual = procedencia[actual]
            return ruta[::-1], costo_real[destino]
        
        for vecino, costo in func_vecinos(actual).items():
            nuevo_costo = costo_real[actual] + costo
            
            if vecino not in costo_real or nuevo_costo < costo_real[vecino]:
                costo_real[vecino] = nuevo_costo
                # f(n) = g(n) + h(n)
                f_n = nuevo_costo + func_heuristica(vecino, destino)
                heapq.heappush(frontera, (f_n, vecino))
                procedencia[vecino] = actual
                
    return None, float("inf")