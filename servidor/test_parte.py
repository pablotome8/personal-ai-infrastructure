import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import parte


class TestParte(unittest.TestCase):
    def test_fecha_y_estado(self):
        with TemporaryDirectory() as carpeta:
            path = Path(carpeta) / "ultima"
            self.assertEqual(parte.copia(path, 100000), "sin verificar")
            for entrada, resultado in [
                ("ok 99999", "correcta"),
                ("failed 99999", "fallo"),
                ("ok 1", "sin verificar"),
                ("ok 100001", "sin verificar"),
                ("muestra datos", "sin verificar"),
                ("ok", "sin verificar"),
            ]:
                path.write_text(entrada)
                self.assertEqual(parte.copia(path, 100000), resultado)

    @patch.object(parte, "copia", return_value="sin verificar")
    def test_fallos_aislados(self, _):
        with patch.object(
            parte,
            "consulta",
            side_effect=[(1, "degraded"), (0, "Inst ejemplo\nInst otro")],
        ):
            resultado = parte.parte()
            self.assertIn("degradado", resultado)
            self.assertIn("2 instalaciones", resultado)
            self.assertNotIn("ejemplo", resultado)
        with patch.object(parte, "consulta", return_value=(None, "")):
            self.assertEqual(parte.parte().count("sin verificar"), 3)
