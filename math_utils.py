"""Utilidades matemáticas para verificación de números."""


def es_par(numero: int) -> bool:
    """Verifica si un número es par.
    
    Args:
        numero: Número entero a verificar.
    
    Returns:
        True si el número es par, False en caso contrario.
    
    Examples:
        >>> es_par(4)
        True
        >>> es_par(3)
        False
    """
    return numero % 2 == 0


def es_multiplo_de(n: int, m: int) -> bool:
    """Verifica si n es múltiplo de m.
    
    Args:
        n: Número a verificar.
        m: Divisor.
    
    Returns:
        True si n es múltiplo de m, False en caso contrario.
        Por definición matemática, ningún número es múltiplo de 0.
    
    Examples:
        >>> es_multiplo_de(4, 2)
        True
        >>> es_multiplo_de(5, 2)
        False
        >>> es_multiplo_de(5, 0)
        False
    """
    if m == 0:
        return False
    return n % m == 0

