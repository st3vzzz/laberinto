laberinto = [
    ['F', 1, 1, 1, 0, 1, 1, 1, 1],
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    ['I', 1, -1, 1, 1, 1, 0, 1, 1]
]

filas = len(laberinto)
columnas = len(laberinto[0])

inicio = (8, 0)  # I
fin = (0, 0)     # F

visitado = [[False] * columnas for _ in range(filas)]
camino = []

movimientos = [
    (1, 0),   # abajo
    (0, 1),   # derecha
    (-1, 0),  # arriba
    (0, -1)   # izquierda
]

def valor_celda(fila, col):
    if laberinto[fila][col] in ['I', 'F']:
        return 1
    return laberinto[fila][col]

def backtracking(fila, col, vidas):

    if (fila, col) == fin:
        camino.append((fila, col))
        return True

    visitado[fila][col] = True
    camino.append((fila, col))

    for df, dc in movimientos:

        nf = fila + df
        nc = col + dc

        if 0 <= nf < filas and 0 <= nc < columnas:

            if not visitado[nf][nc]:

                valor = valor_celda(nf, nc)

                if valor != 0:

                    nuevas_vidas = vidas

                    if valor == -1:
                        nuevas_vidas -= 1
                    elif valor == -2:
                        nuevas_vidas -= 2

                    if nuevas_vidas > 0:

                        print(f"Avanza a ({nf},{nc}) | Vidas restantes: {nuevas_vidas}")

                        if backtracking(nf, nc, nuevas_vidas):
                            return True

                    else:
                        print(f"Camino descartado en ({nf},{nc}) - vidas agotadas")

    camino.pop()
    visitado[fila][col] = False

    print(f"Retrocede desde ({fila},{col})")

    return False


print("LABERINTO ORIGINAL\n")

for fila in laberinto:
    print(fila)

print("\nVidas iniciales: 3")
print("\nRECORRIDO DEL RATÓN\n")

if backtracking(inicio[0], inicio[1], 3):

    print("\nSALIDA ENCONTRADA\n")

    matriz_solucion = [[0] * columnas for _ in range(filas)]

    for f, c in camino:
        matriz_solucion[f][c] = 1

    print("MATRIZ DE SALIDA:\n")

    for fila in matriz_solucion:
        print(fila)

    print("\nCAMINO ENCONTRADO:")
    print(camino)

else:
    print("\nNO EXISTE UN CAMINO VÁLIDO PARA LLEGAR A LA SALIDA")