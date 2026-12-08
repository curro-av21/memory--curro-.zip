"""Hito M3 — Memory. Estadísticas de las partidas.

Completa las cinco funciones. Este módulo tiene el mismo formato que el examen práctico y
que el Control 2 (que usa datos muy parecidos a éstos, pero no idénticos): un CSV, dos
NamedTuple obligatorias y funciones que leen, filtran, agregan y ordenan esos datos.
NO cambies los nombres de las funciones, sus parámetros ni
los campos de las NamedTuple: el motor usa `lee_partidas` y `ranking` para pintar la
clasificación al terminar una partida.

Puedes añadir todas las funciones auxiliares que quieras. Escribe sus pruebas en
memory_stats_test.py y ejecuta ese módulo para probarlas.
"""

import csv
from datetime import datetime
from typing import NamedTuple, Optional

Tablero = NamedTuple("Tablero", [
    ("filas", int),
    ("columnas", int),
])

Partida = NamedTuple("Partida", [
    ("id_partida", str),
    ("jugador", str),
    ("fecha", datetime),
    ("tablero", Tablero),
    ("movimientos", int),
    ("parejas", int),
    ("segundos", int),
    ("dificultad", str),
])


def lee_partidas(ruta: str) -> list:
    """Ejercicio 1."""
    partidas = []
    with open(ruta, encoding="utf-8") as fichero:
        lector = csv.reader(fichero)
        next(lector)  # salta la cabecera
        for id_partida, jugador, fecha, filas, columnas, movimientos, parejas,segundos, dificultad in lector:
            fecha = datetime.strptime(fecha, "%Y-%m-%d %H:%M")
            tablero = Tablero(int(filas), int(columnas))
            partida = Partida(id_partida, jugador, fecha, tablero, int(movimientos),
                              int(parejas), int(segundos), dificultad)
            partidas.append(partida)
    return partidas


def esta_terminada(partida: Partida) -> bool:
    """True si se han encontrado todas las parejas del tablero."""
    total_parejas = partida.tablero.filas * partida.tablero.columnas // 2
    return partida.parejas == total_parejas


def clave_ranking(partida: Partida) -> tuple:
    """Criterio de orden del ranking: movimientos, luego segundos, luego fecha."""
    return (partida.movimientos, partida.segundos, partida.fecha)


def ranking(partidas: list, dificultad: Optional[str] = None, n: int = 3) -> list:
    """Ejercicio 2."""
    candidatas = []
    for partida in partidas:
        if esta_terminada(partida):
            if dificultad is None or partida.dificultad == dificultad:
                candidatas.append(partida)

    ordenadas = sorted(candidatas, key=clave_ranking)[:n]

    resultado = []
    for partida in ordenadas:
        resultado.append((partida.jugador, partida.movimientos, partida.segundos))
    return resultado


def jugador_con_mas_victorias(partidas: list) -> tuple:
    """Ejercicio 3."""
    victorias = {}
    for partida in partidas:
        if esta_terminada(partida):
            victorias[partida.jugador] = victorias.get(partida.jugador, 0) + 1

    mejor_jugador = None
    mejor_victorias = 0
    for jugador in victorias:
        total = victorias[jugador]
        if total > mejor_victorias:
            mejor_jugador = jugador
            mejor_victorias = total
        elif total == mejor_victorias and jugador < mejor_jugador:
            mejor_jugador = jugador
    return (mejor_jugador, mejor_victorias)


def mejor_tiempo_por_tablero(partidas: list) -> dict:
    """Ejercicio 4."""
    mejores = {}
    for partida in partidas:
        if esta_terminada(partida):
            tablero = partida.tablero
            if tablero not in mejores:
                mejores[tablero] = partida
            else:
                actual = mejores[tablero]
                if partida.segundos < actual.segundos:
                    mejores[tablero] = partida
                elif partida.segundos == actual.segundos and partida.fecha < actual.fecha:
                    mejores[tablero] = partida

    resultado = {}
    for tablero in mejores:
        mejor = mejores[tablero]
        resultado[tablero] = (mejor.jugador, mejor.segundos)
    return resultado


def partidas_por_mes(partidas: list, jugador: Optional[str] = None) -> dict:
    """Ejercicio 5."""
    por_mes = {}
    for partida in partidas:
        if jugador is None or partida.jugador == jugador:
            mes = partida.fecha.strftime("%Y-%m")
            por_mes[mes] = por_mes.get(mes, 0) + 1
    return por_mes
