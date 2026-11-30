"""Reparación en un home y escritorio sintéticos; nunca consulta los del equipo."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import entorno_compat as e  # noqa: E402
import instalar  # noqa: E402


class Entorno(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name); self.kit = self.base / "Kit con tildes ñ"
        self.home = self.base / "usuario"; self.desktop = self.base / "escritorio"
        self.home.mkdir(); self.desktop.mkdir(); self.kit.mkdir()
        self.regla = json.loads(Path(e.__file__).with_name("rutas_compatibles.json").read_text(encoding="utf-8"))["movimientos"][0]
        self.vieja = self.kit / self.regla["origen"] / "guía con espacio.py"
        self.nueva = self.kit / self.regla["destino"] / "guía con espacio.py"
        self.nueva.parent.mkdir(parents=True); self.nueva.write_text("# archivo", encoding="utf-8")
        (self.kit / "Inicio/INICIADOR.md").write_text("# marcador nuevo", encoding="utf-8")
        self.json = self.home / ".codex/hooks.json"; self.json.parent.mkdir()
        self.ajeno = str(self.base / "otra copia" / self.regla["origen"] / "dato.py")
        self.json.write_text(json.dumps({"propio": 'python "'+self.vieja.as_posix()+'" --x', "ajeno": self.ajeno},ensure_ascii=False),encoding="utf-8")

    def test_repara_json_y_cmd_preservando_respaldo_bytes_e_idempotencia(self):
        p = self.desktop / "Proyectos IA/Horas por proyecto.cmd"; p.parent.mkdir()
        original_cmd = ('@echo off\r\nchcp 65001 >nul\r\npython "'+self.vieja.as_posix()+'"\r\n').encode()
        p.write_bytes(original_cmd); original_json = self.json.read_bytes()
        vista = e.reparar(self.kit,self.home,self.desktop)
        self.assertEqual(self.json.read_bytes(),original_json); self.assertEqual(len(vista["cambios"]),2)
        r = e.reparar(self.kit,self.home,self.desktop,aplicar=True)
        self.assertEqual(r["avisos"],[]); self.assertEqual(len(r["respaldos"]),2)
        self.assertEqual(json.loads(self.json.read_text(encoding="utf-8"))["ajeno"], self.ajeno)
        self.assertIn(self.nueva.as_posix(), self.json.read_text(encoding="utf-8"))
        self.assertEqual(p.read_bytes(),original_cmd.replace(self.vieja.as_posix().encode(),self.nueva.as_posix().encode()))
        self.assertEqual({Path(x).read_bytes() for x in r["respaldos"]},{original_json,original_cmd})
        self.assertEqual(e.reparar(self.kit,self.home,self.desktop,aplicar=True)["respaldos"],[])

    def test_json_danado_destino_ausente_y_otra_raiz_no_se_pisan(self):
        self.nueva.unlink(); antes = self.json.read_bytes()
        r = e.reparar(self.kit,self.home,self.desktop,aplicar=True)
        self.assertEqual(r["estado"],"pendiente"); self.assertEqual(self.json.read_bytes(),antes)
        self.json.write_bytes(b'{mal formado'); antes = self.json.read_bytes()
        self.assertTrue(e.reparar(self.kit,self.home,self.desktop,aplicar=True)["avisos"])
        self.assertEqual(self.json.read_bytes(),antes)

    def test_conflicto_concurrente_se_conserva_y_es_visible(self):
        def cambiar(ruta): ruta.write_text('{"otro":"nuevo"}',encoding="utf-8")
        r = e.reparar(self.kit,self.home,self.desktop,aplicar=True,antes_de_escribir=cambiar)
        self.assertEqual(r["estado"],"pendiente"); self.assertEqual(r["cambios"],[])
        self.assertEqual(self.json.read_text(encoding="utf-8"),'{"otro":"nuevo"}')

    def test_destino_de_instalacion_no_consulta_home_aun_con_bandera(self):
        with patch.object(instalar, "instalar", return_value=0), patch.object(instalar,"revisar_modulos",return_value=0), patch.object(Path,"home",side_effect=AssertionError("no leer home")):
            codigo = instalar.main(["--kit",str(instalar.RAIZ_KIT),"--destino",str(self.base/"skills"),"--migrar-entorno"])
        self.assertEqual(codigo,0)

    def test_barra_windows_y_raiz_parecida_se_distinguen(self):
        orden = 'python "'+str(self.vieja).replace('/','\\')+'"'
        nuevo,avisos = e.reemplazar(orden,self.kit,[self.regla])
        self.assertEqual(avisos,[]); self.assertIn(str(self.nueva).replace('/','\\'),nuevo)
        escapada = orden.replace('\\', '\\\\')
        nuevo, avisos = e.reemplazar(escapada,self.kit,[self.regla])
        self.assertEqual(avisos,[]); self.assertIn(str(self.nueva).replace('/','\\').replace('\\','\\\\'),nuevo)
        ajeno = orden.replace(str(self.kit).replace('/','\\'),str(self.kit).replace('/','\\')+'-otra')
        self.assertEqual(e.reemplazar(ajeno,self.kit,[self.regla])[0],ajeno)

    def test_estructura_anterior_no_inspecciona_entorno_real(self):
        (self.kit / "Inicio/INICIADOR.md").unlink()
        with patch.object(Path,"read_bytes",side_effect=AssertionError("no inspeccionar archivos")):
            r = e.reparar(self.kit,self.home,self.desktop,aplicar=True)
        self.assertEqual(r["estado"],"completo"); self.assertEqual(r["cambios"],[])


if __name__ == "__main__":
    unittest.main()
