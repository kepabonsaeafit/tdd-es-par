"""Tests para la función es_par del módulo math_utils."""

import unittest
from math_utils import es_par


class TestEsPar(unittest.TestCase):
    """Suite de tests para la función es_par."""
    
    def test_numero_par_devuelve_true(self):
        """Verifica que un número par devuelve True."""
        self.assertTrue(es_par(4))
    
    def test_numero_impar_devuelve_false(self):
        """Verifica que un número impar devuelve False."""
        self.assertFalse(es_par(3))
    
    def test_cero_es_par(self):
        """Verifica que cero es considerado par."""
        self.assertTrue(es_par(0))


if __name__ == "__main__":
    unittest.main()
