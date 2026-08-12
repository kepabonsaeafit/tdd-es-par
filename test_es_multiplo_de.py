"""Tests para la función es_multiplo_de del módulo math_utils."""

import unittest
from math_utils import es_multiplo_de


class TestEsMultiploDe(unittest.TestCase):
    """Suite de tests para la función es_multiplo_de."""
    
    def test_4_es_multiplo_de_2(self):
        """Verifica que 4 es múltiplo de 2."""
        self.assertTrue(es_multiplo_de(4, 2))
    
    def test_5_no_es_multiplo_de_2(self):
        """Verifica que 5 no es múltiplo de 2."""
        self.assertFalse(es_multiplo_de(5, 2))
    
    def test_m_es_cero_devuelve_false(self):
        """Verifica que cuando m=0 devuelve False (ningún número es múltiplo de 0)."""
        self.assertFalse(es_multiplo_de(5, 0))


if __name__ == "__main__":
    unittest.main()
