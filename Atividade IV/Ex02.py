import math


def distancia(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def menor_custo(modulos, origem, destino):
    n = len(modulos)
    ori = origem - 1
    dest = destino - 1

    dist = [float('inf')] * n
    visitado = [False] * n
    dist[ori] = 0

    for _ in range(n):
        u = -1
        for i in range(n):
            if not visitado[i] and (u == -1 or dist[i] < dist[u]):
                u = i

        if u == -1 or dist[u] == float('inf'):
            break

        visitado[u] = True

        xu, yu, ru = modulos[u]
        for v in range(n):
            if visitado[v]:
                continue
            xv, yv, rv = modulos[v]
            d = distancia(xu, yu, xv, yv)
            if d <= min(ru, rv):
                if dist[u] + d < dist[v]:
                    dist[v] = dist[u] + d

    if dist[dest] == float('inf'):
        return -1.0
    return dist[dest]


def main():
    n = int(input("Numero de modulos: "))
    modulos = []
    for i in range(n):
        partes = input("Modulo {} (X Y R): ".format(i + 1)).split()
        x = int(partes[0])
        y = int(partes[1])
        r = int(partes[2])
        modulos.append((x, y, r))

    linha = input("Origem e Destino (S T): ").split()
    origem = int(linha[0])
    destino = int(linha[1])

    resultado = menor_custo(modulos, origem, destino)
    if resultado == -1.0:
        print(-1)
    else:
        print("{:.2f}".format(resultado))


if __name__ == "__main__":
    main()
