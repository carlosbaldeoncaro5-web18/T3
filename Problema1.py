
def mostrar_laberinto(laberinto):
    for fila in range(9):
        for columna in range(9):
            valor= laberinto[fila][columna]
            print(str(valor).rjust(3),end=" ")
        print()
    print()

def buscar_inicio(laberinto):
    for fila in range(9):
        for columna in range(9):
            if laberinto[fila][columna]=='I':
                return fila,columna
    return None

def es_posible(laberinto,fila,columna):

    if fila< 0 or fila>= 9 or columna <0 or columna>= 9:
        return False
    valor=laberinto[fila][columna]

    if valor== 0 or valor== '*':
        return False
    return True

def resolver_laberinto(laberinto,fila, columna,vidas):

    original=laberinto[fila][columna]
    laberinto[fila][columna]='*'

    mostrar_laberinto(laberinto)

    if original=='F':
        return True

    movimientos = [
        (1, 0),
        (0, 1),
        (-1, 0),
        (0, -1)
    ]

    for df,dc in movimientos:

        nueva_fila= fila +df
        nueva_columna= columna +dc

        if not es_posible(laberinto,nueva_fila,nueva_columna):
            continue

        nuevo_valor=laberinto[nueva_fila][nueva_columna]

        if nuevo_valor==-1:
            nuevas_vidas=vidas-1

        elif nuevo_valor==-2:
            nuevas_vidas=vidas-2

        else:
            nuevas_vidas= vidas
        if nuevas_vidas <=0:
            continue
        if resolver_laberinto(laberinto,nueva_fila,nueva_columna,nuevas_vidas):
            return True

    laberinto[fila][columna]=original
    return False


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

print("laberinto original\n")
mostrar_laberinto(laberinto)

fila,columna= buscar_inicio(laberinto)

if resolver_laberinto(laberinto,fila,columna,3):

    print ("laberinto resuelto\n")
    mostrar_laberinto(laberinto)
else:
    print("no se encontro solucion")