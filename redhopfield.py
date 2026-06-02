letra_E = [
    [ 1,  1,  1,  1, -1],
    [ 1, -1, -1, -1, -1],
    [ 1,  1,  1, -1, -1],
    [ 1, -1, -1, -1, -1],
    [ 1,  1,  1,  1, -1] 
]

letra_S = [
    [ 1,  1,  1,  1,  1],
    [ 1, -1, -1, -1, -1],
    [ 1,  1,  1,  1,  1],
    [-1, -1, -1, -1,  1],
    [ 1,  1,  1,  1,  1]
]

letra_A = [
    [-1,  1,  1,  1, -1],
    [ 1, -1, -1, -1,  1],
    [ 1,  1,  1,  1,  1],
    [ 1, -1, -1, -1,  1],
    [ 1, -1, -1, -1,  1]
]
letra_U = [
    [ 1, -1, -1, -1,  1],
    [ 1, -1, -1, -1,  1],
    [ 1, -1, -1, -1,  1],
    [ 1, -1, -1, -1,  1],
    [-1,  1,  1,  1, -1]
]

#Letra E
letra_ruido = [
    [ -1, 1,  1,  1, -1],
    [ -1, 1, -1,  1, -1],
    [ 1,  1, -1, -1,  1],
    [ 1, -1, -1, -1,  1],
    [ 1, -1, -1, -1,  1]
]

def imprimir_matriz(matriz, titulo):
    
    print(f"\n--- {titulo} ---")
    for fila in matriz:
        print(" ".join(f"{str(elemento):4}" for elemento in fila))
    print("-" * (len(titulo) + 8))

imprimir_matriz(letra_ruido, "Letra con Ruido")

def matriz_a_vector(matriz):
    vector = []
    for fila in matriz:
        for elemento in fila:
            vector.append(elemento)
    return vector

vector_ruido = matriz_a_vector(letra_ruido)

def procesar_letra(letra, nombre):

    vector_fila = []
    for fila in letra:
        for elemento in fila:
            vector_fila.append(elemento)

    vector_columna = [[elemento] for elemento in vector_fila]

    dim = len(vector_fila)

    matriz_base = [[0 for _ in range(dim)] for _ in range(dim)]

    for i in range(dim):
        for j in range(dim):
            matriz_base[i][j] = vector_columna[i][0] * vector_fila[j]

    matriz_resultante = [row[:] for row in matriz_base]

    for i in range(dim):
        matriz_resultante[i][i] = 0

    return vector_fila

vector_E = procesar_letra(letra_E, "E")
vector_S = procesar_letra(letra_S, "S")
vector_A = procesar_letra(letra_A, "A")
vector_U = procesar_letra(letra_U, "U")

vectores = [vector_E, vector_S, vector_A, vector_U]

dim = len(vector_E)

matriz_pesos = [[0 for _ in range(dim)] for _ in range(dim)]

for v in vectores:
    for i in range(dim):
        for j in range(dim):
            matriz_pesos[i][j] += v[i] * v[j]

for i in range(dim):
    matriz_pesos[i][i] = 0

print("\n--- PRUEBA CON LETRA CON RUIDO ---")

vector_ruido = matriz_a_vector(letra_ruido)

resultado = [0]*dim

for i in range(dim):
    suma = 0
    for j in range(dim):
        suma += matriz_pesos[i][j] * vector_ruido[j]

    if suma >= 0:
        resultado[i] = 1
    else:
        resultado[i] = -1

matriz_recuperada = []
k = 0

for i in range(5):
    fila = []
    for j in range(5):
        fila.append(resultado[k])
        k += 1
    matriz_recuperada.append(fila)

imprimir_matriz(matriz_recuperada, "Letra Recuperada por la Red")