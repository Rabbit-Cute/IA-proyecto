import heapq                        # Importación de la biblioteca heapq para la cola de prioridad
from collections import deque       # Importación de deque para la cola de exploración
from datos import Aristas, Arista   # Importación de la lista de aristas y la clase Arista desde el archivo datos.py

# CONSTRUCCIÓN DEL GRAFO
GRAFO = {}      # Diccionario grafo, donde las claves son los nodos y los valores son listas de aristas salientes
INVERSO = {}    # Diccionario grafo inverso, donde las claves son los nodos y los valores son listas de aristas entrantes
NODOS = set()   # Conjunto para almacenar todos los nodos del grafo

# Recorremos todas las aristas para construir el grafo y el grafo inverso y almacenar todos los nodos
for arista in Aristas:  
    if arista.origen not in GRAFO:
        GRAFO[arista.origen] = []

    if arista.destino not in INVERSO:
        INVERSO[arista.destino] = []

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
COSTE_MINIMO_GLOBAL = 1.0       # Coste mínimo de cualquier arista en el grafo
PENALIZACION_TRANSBORDO = 5     # Penalización por transbordo

# Calcula la estimación h(n) del coste restante desde nodo_actual hasta destino
def calcular_h(nodo_actual, destino, distancias):
    # Obtenemos cuántas estaciones faltan como mínimo. Si el nodo no está, devolvemos infinito
    estaciones_faltantes = distancias.get(
        nodo_actual, float('inf')
    )

    estimacion = estaciones_faltantes * COSTE_MINIMO_GLOBAL

    linea_actual = nodo_actual.split("_")[-1]   # Extraemos la línea del nodo actual
    linea_destino = destino.split("_")[-1]      # Extraemos la línea del destino

    # Si la línea actual es diferente a la línea del destino, sumamos la penalización por transbordo
    if linea_actual != linea_destino:
        estimacion += PENALIZACION_TRANSBORDO

    return estimacion

# ALGORITMO A*
# Devuelve el camino más corto y su coste desde origen hasta destino
def a_estrella(origen, destino):

    if origen == destino:
        return [origen], 0

    # Calculamos las distancias heurísticas
    distancias = calcular_distancias(destino)

    # Si el origen no es alcanzable desde el destino, no hay camino
    if origen not in distancias:
        return None, float('inf')

    # Costes reales acumulados
    g_coste = {nodo: float('inf') for nodo in NODOS}    # Se inicializan todos los costes a infinito
    g_coste[origen] = 0                                 # El coste del nodo origen es 0

    # Reconstrucción del camino
    padres = {origen: None}                             # El origen no tiene padre

    # Cola de prioridad: (f(n), g(n), nodo)
    frontera = []

    # Estimación inicial h(n) para el nodo origen
    h_inicial = calcular_h(origen, destino, distancias)

    # Agregamos el nodo origen a la frontera, como g(origen) = 0, f(origen) = h(origen)
    heapq.heappush(
        frontera,
        (h_inicial, 0, origen)
    )

    while frontera:

        # Extraemos el nodo con el menor coste f(n) de la frontera
        f_actual, g_actual, nodo_actual = heapq.heappop(frontera)

        # Ignoramos entradas desactualizadas
        if g_actual != g_coste[nodo_actual]:
            continue

        # Si hemos alcanzado el destino, entonces reconstruimos el camino
        if nodo_actual == destino:

            camino = []
            actual = destino

            # Reconstruimos el camino desde el destino hasta el origen (None)
            while actual is not None:
                camino.append(actual)
                actual = padres[actual]

            # Invertimos el camino para que vaya del origen al destino
            camino.reverse()

            return camino, g_coste[destino]

        # Exploramos los vecinos
        for arista in GRAFO.get(nodo_actual, []):

            vecino = arista.destino

            # Coste real de la arista
            coste_arista = arista.coste

            if arista.tipo == "transbordo":
                coste_arista += PENALIZACION_TRANSBORDO

            # Calculamos el nuevo coste acumulado
            nuevo_g = g_actual + coste_arista

            # Si encontramos un camino más barato, actualizamos
            if nuevo_g < g_coste[vecino]:

                g_coste[vecino] = nuevo_g
                padres[vecino] = nodo_actual

                # Calculamos f(n) = g(n) + h(n)
                h_vecino = calcular_h(vecino, destino, distancias)

                f_vecino = nuevo_g + h_vecino

                # Agregamos el vecino a la frontera con su coste f(n)
                heapq.heappush(
                    frontera,
                    (f_vecino, nuevo_g, vecino)
                )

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