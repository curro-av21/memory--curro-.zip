from datetime import datetime

from memory_stats import *


def test_lee_partidas(partidas):
    print("TEST lee_partidas")
    print("Número de partidas leídas:", len(partidas))
    print()
    print("Las dos primeras partidas son:")
    print(partidas[0])
    print(partidas[1])
    print()
    print("Las dos últimas partidas son:")
    print(partidas[-2])
    print(partidas[-1])
    print()


def test_ranking(partidas, dificultad, n):
    print("TEST ranking")
    print(f"Las {n} mejores partidas de dificultad {dificultad} son:")
    resultado = ranking(partidas, dificultad, n)
    for jugador, movimientos, segundos in resultado:
        print(f"{jugador} con {movimientos} movimientos en {segundos} segundos.")
    print()


def test_jugador_con_mas_victorias(partidas):
    print("TEST jugador_con_mas_victorias")
    jugador, victorias = jugador_con_mas_victorias(partidas)
    print(f"El jugador con más victorias es {jugador} con {victorias} partidas terminadas.")
    print()


def test_mejor_tiempo_por_tablero(partidas):
    print("TEST mejor_tiempo_por_tablero")
    mejores = mejor_tiempo_por_tablero(partidas)
    for tablero in sorted(mejores):
        jugador, segundos = mejores[tablero]
        texto = f"{tablero.filas}x{tablero.columnas}"
        print(f"En el tablero {texto} el mejor tiempo es de {jugador} con {segundos} segundos.")
    print()


def test_partidas_por_mes(partidas, jugador):
    print("TEST partidas_por_mes")
    print(f"Las partidas por mes del jugador {jugador} son:")
    por_mes = partidas_por_mes(partidas, jugador)
    for mes in sorted(por_mes):
        print(f"{mes}: {por_mes[mes]}")
    print()


if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")

    test_lee_partidas(partidas)

    test_ranking(partidas, None, 3)
    test_ranking(partidas, "DIFICIL", 3)
    test_ranking(partidas, "FACIL", 5)

    test_jugador_con_mas_victorias(partidas)
    test_jugador_con_mas_victorias([])

    test_mejor_tiempo_por_tablero(partidas)

    test_partidas_por_mes(partidas, None)
    test_partidas_por_mes(partidas, "Bruno Salas")
    test_partidas_por_mes(partidas, "Nadie")

    # Pruebas extra de PRUEBAS.md
    # Empate: Ana y Zoe terminan 2 partidas cada una, debe ganar Ana
    fecha = datetime(2026, 12, 1, 10, 0)
    tablero = Tablero(2, 2)
    empate = [
        Partida("T1", "Zoe", fecha, tablero, 2, 2, 10, "FACIL"),
        Partida("T2", "Ana", fecha, tablero, 3, 2, 12, "FACIL"),
        Partida("T3", "Ana", fecha, tablero, 4, 1, 15, "FACIL"),  # sin terminar
        Partida("T4", "Zoe", fecha, tablero, 2, 2, 11, "FACIL"),
        Partida("T5", "Ana", fecha, tablero, 2, 2, 9, "FACIL"),
    ]
    test_jugador_con_mas_victorias(empate)

    # Listas vacías
    print(ranking([]))           # []
    print(partidas_por_mes([]))  # {}
