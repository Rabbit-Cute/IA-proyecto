import heapq
from collections import deque
from datos import Aristas, Arista

# CONSTRUCCIÓN DEL GRAFO
GRAFO = {}      # Diccionario grafo, donde las claves son los nodos y los valores son listas de aristas salientes
INVERSO = {}    # Diccionario grafo inverso, donde las claves son los nodos y los valores son listas de aristas entrantes
NODOS = set()   # Conjunto para almacenar todos los nodos del grafo

for arista in Aristas:  
    if arista.origen not in GRAFO: GRAFO[arista.origen] = []
    if arista.destino not in INVERSO: INVERSO[arista.destino] = []

    GRAFO[arista.origen].append(arista)
    INVERSO[arista.destino].append(arista.origen)

    NODOS.add(arista.origen)
    NODOS.add(arista.destino)

# FUNCIÓN AUXILIAR PARA CALCULAR DISTANCIAS MÍNIMAS
# Hace una Búsqueda en Anchura (BFS) sobre el grafo inverso partiendo del destino
def calcular_distancias(destino):
    distancias = {destino: 0}
    cola = deque([destino])

    while cola:
        nodo_actual = cola.popleft()
        for vecino in INVERSO.get(nodo_actual, []):
            if vecino not in distancias:
                distancias[vecino] = distancias[nodo_actual] + 1
                cola.append(vecino)

    return distancias

# FUNCIÓN HEURÍSTICA h(n)
COSTE_MINIMO_GLOBAL = 1.0
PENALIZACION_TRANSBORDO = 5

# Calcula la estimación h(n) del coste restante desde nodo_actual hasta destino
def calcular_h(nodo_actual, destino, distancias):
    estFaltantes = distancias.get(nodo_actual, float('inf'))
    estimacion = estFaltantes * COSTE_MINIMO_GLOBAL
    lineaAct = nodo_actual.split("_")[-1]   # Extraemos la línea del nodo actual
    lineaDest = destino.split("_")[-1]      # Extraemos la línea del destino
    
    # Si la línea actual es diferente a la línea del destino, sumamos la penalización por transbordo
    if lineaAct != lineaDest: estimacion += PENALIZACION_TRANSBORDO
    
    return estimacion

# ALGORITMO A*
# Devuelve el camino más corto y su coste desde origen hasta destino
def a_estrella(origen, destino):
    if origen == destino: return [origen], 0
    
    distancias = calcular_distancias(destino)
    if origen not in distancias: return None, float('inf')
    
    # Costes reales acumulados
    gCoste = {nodo: float('inf') for nodo in NODOS}    # Se inicializan todos los costes a infinito
    gCoste[origen] = 0 # El coste del nodo origen es 0
    
    # Reconstrucción del camino
    padres = {origen: None} # El origen no tiene padre
    frontera = []   # Cola de prioridad: (f(n), g(n), nodo)
    hInicial = calcular_h(origen, destino, distancias) # Estimación inicial h(n) para el nodo origen
    
    # Agregamos el nodo origen a la frontera, como g(origen) = 0, f(origen) = h(origen)
    heapq.heappush(frontera, (hInicial, 0, origen))

    while frontera:
        fActual, gActual, nodoActual = heapq.heappop(frontera)   # Extraemos el nodo con el menor coste f(n) de la frontera
        if gActual != gCoste[nodoActual]: continue   # Ignoramos entradas desactualizadas
        
        # Si hemos alcanzado el destino, entonces reconstruimos el camino
        if nodoActual == destino:
            camino = []
            actual = destino
            # Reconstruimos el camino desde el destino hasta el origen (None)
            while actual is not None:
                camino.append(actual)
                actual = padres[actual]
            
            camino.reverse()    # Invertimos el camino para que vaya del origen al destino

            return camino, gCoste[destino]

        # Exploramos los vecinos
        for arista in GRAFO.get(nodoActual, []):
            vecino = arista.destino
            costeArista = arista.coste     # Coste real de la arista
            if arista.tipo == "transbordo": costeArista += PENALIZACION_TRANSBORDO
            gNuevo = gActual + costeArista    # Calculamos el nuevo coste acumulado

            # Si encontramos un camino más barato, actualizamos
            if gNuevo < gCoste[vecino]:
                gCoste[vecino] = gNuevo
                padres[vecino] = nodoActual
                # Calculamos f(n) = g(n) + h(n)
                hVecino = calcular_h(vecino, destino, distancias)
                fVecino = gNuevo + hVecino
                # Agregamos el vecino a la frontera con su coste f(n)
                heapq.heappush(frontera, (fVecino, gNuevo, vecino))

    return None, float('inf')   # Si la cola se vacía y no encontramos el destino, no hay camino

# PRUEBAS
if __name__ == "__main__":
    pruebas = [
        ("Talleres_L1", "Exposicion_L1"),
        ("Talleres_L1", "HospitalMetropolitano_L3"),
        ("Sendero_L2", "GeneralIZaragoza_L3"), 
        ("DelGolfo_L1", "EstacionInexistente_L9"),
    ]
    
    for origen, destino in pruebas:
        camino, coste = a_estrella(origen, destino)
        print(f"\n{'='*60}")
        print(f"📍 {origen}  ➡️  {destino}")
        print(f"{'='*60}")
        
        if camino:
            print(f"✅ Camino ({len(camino)} estaciones):")
            print(f"   {' -> '.join(camino)}")
            print(f"💰 Coste total: {coste}")
        else:
            print("❌ No se encontró camino")