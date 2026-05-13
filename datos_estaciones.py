# PERSONA 1: BASE DE CONOCIMIENTO DEL METRO DE MADRID

MAPA_METRO_MADRID = {
    "Atocha": {
        "Anton Martin": 2,
        "Embajadores": 5
    },

    "Anton Martin": {
        "Atocha": 2,
        "Sol": 2
    },

    "Sol": {
        "Anton Martin": 2,
        "Gran Via": 2,
        "Opera": 3,
        "Callao": 1,
        "Sevilla": 2
    },

    "Gran Via": {
        "Sol": 2,
        "Tribunal": 3,
        "Callao": 1
    },

    "Tribunal": {
        "Gran Via": 3,
        "Bilbao": 2,
        "Alonso Martinez": 2,
        "Plaza de Espana": 4
    },

    "Bilbao": {
        "Tribunal": 2,
        "Alonso Martinez": 2,
        "Quevedo": 2
    },

    "Quevedo": {
        "Bilbao": 2
    },

    "Sevilla": {
        "Sol": 2,
        "Banco de Espana": 2
    },

    "Banco de Espana": {
        "Sevilla": 2,
        "Retiro": 2
    },

    "Retiro": {
        "Banco de Espana": 2,
        "Goya": 3
    },

    "Goya": {
        "Retiro": 3,
        "Alonso Martinez": 4,
        "Principe de Vergara": 2
    },

    "Principe de Vergara": {
        "Goya": 2
    },

    "Opera": {
        "Sol": 3,
        "Plaza de Espana": 2,
        "Principe Pio": 4,
        "Noviciado": 2
    },

    "Noviciado": {
        "Opera": 2,
        "Plaza de Espana": 1
    },

    "Callao": {
        "Sol": 1,
        "Gran Via": 1,
        "Plaza de Espana": 2
    },

    "Plaza de Espana": {
        "Callao": 2,
        "Opera": 2,
        "Noviciado": 1,
        "Tribunal": 4,
        "Principe Pio": 3
    },

    "Principe Pio": {
        "Plaza de Espana": 3,
        "Opera": 4,
        "Lago": 5
    },

    "Lago": {
        "Principe Pio": 5
    },

    "Alonso Martinez": {
        "Tribunal": 2,
        "Bilbao": 2,
        "Goya": 4
    },

    "Embajadores": {
        "Atocha": 5
    }
}


# Heurística tomando como destino principal la estación "Sol"
# Entre menor sea el valor, más cerca se estima que está de Sol.

HEURISTICA_SOL = {
    "Sol": 0,
    "Callao": 1,
    "Gran Via": 1,
    "Anton Martin": 2,
    "Sevilla": 2,
    "Opera": 2,
    "Noviciado": 3,
    "Plaza de Espana": 3,
    "Tribunal": 4,
    "Banco de Espana": 4,
    "Atocha": 5,
    "Bilbao": 5,
    "Alonso Martinez": 5,
    "Retiro": 6,
    "Principe Pio": 6,
    "Embajadores": 6,
    "Goya": 7,
    "Quevedo": 7,
    "Principe de Vergara": 8,
    "Lago": 10
}


def obtener_vecinos(estacion):
    """
    Retorna las estaciones conectadas directamente
    con la estación recibida.
    """
    return MAPA_METRO_MADRID.get(estacion, {})


def calcular_heuristica(estacion, destino="Sol"):
    """
    Retorna el valor heurístico de una estación.
    En este caso, la heurística está calculada tomando
    como destino principal la estación Sol.
    """
    return HEURISTICA_SOL.get(estacion, 99)


def obtener_todas_las_estaciones():
    """
    Retorna la lista de las 20 estaciones disponibles.
    """
    return sorted(MAPA_METRO_MADRID.keys())
    print(obtener_todas_las_estaciones())

print(obtener_vecinos("Sol"))

print(calcular_heuristica("Atocha"))