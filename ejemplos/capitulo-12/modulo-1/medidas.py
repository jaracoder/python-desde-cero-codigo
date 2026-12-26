# medidas.py
KM_POR_MILLA = 1.609


def a_kilometros(millas):
    """Convierte millas en kilómetros."""
    return millas * KM_POR_MILLA


def a_millas(kilometros):
    """Convierte kilómetros en millas."""
    return kilometros / KM_POR_MILLA