import unittest
import juros


class TestCalculadora(unittest.TestCase):
    def test_modulo_juros_importado(self):
        self.assertIsNotNone(juros)


if __name__ == "__main__":
    unittest.main()
