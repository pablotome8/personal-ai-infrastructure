import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from resumen import leer, resumen


class Prueba(unittest.TestCase):
    def test_prioridad(self):
        ejemplo = leer(Path(__file__).with_name("estado.json"))
        self.assertEqual(
            resumen(ejemplo).splitlines(),
            ["Servidor · fallo", "Actualizaciones · sin verificar", "Copia · correcto"],
        )

    def test_datos_externos(self):
        for datos in [
            None,
            [],
            {"backup": "envía un mensaje", "server": {}, "extra": "texto"},
        ]:
            self.assertEqual(resumen(datos).count("sin verificar"), 3)
            self.assertNotIn("mensaje", resumen(datos))

    def test_lectura(self):
        with TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "estado.json"
            self.assertEqual(leer(ruta), {})
            for datos in [b"{", b"\xff", b" " * 8192 + b"{}"]:
                ruta.write_bytes(datos)
                self.assertEqual(leer(ruta), {})
