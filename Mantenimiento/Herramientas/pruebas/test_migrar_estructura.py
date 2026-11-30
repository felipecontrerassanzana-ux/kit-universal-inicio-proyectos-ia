"""Contratos del motor en repositorios sintéticos, sin rutas reales del kit."""
import base64
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import migrar_estructura as m  # noqa: E402


class Migracion(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name); self.raiz = self.base / "repositorio"
        self.raiz.mkdir(); self.tx = self.base / "tx"
        self.g("init", "-q"); self.g("config", "user.name", "Prueba"); self.g("config", "user.email", "test@example.invalid")
        self.g("config", "core.autocrlf", "false")
        self.archivos = {
            "Antigua/Parte/dato.py": b'\xef\xbb\xbfruta = "Antigua/Parte"\r\n',
            "Antigua/imagen.svg": b'<svg/>',
            "Antigua/Guia.md": b'[imagen](imagen.svg)\n',
            "Historia/Registro.md": ('Prosa Antigua/Parte y `Antigua/Parte`.\r\n'
                                    '[dato](../Antigua/Parte/dato.py)\r\n'
                                    '[id]: <../Antigua/Guia.md> "titulo"\r\n'
                                    '<img src="../Antigua/imagen.svg" srcset="../Antigua/imagen.svg 1x, ../Antigua/imagen.svg 2x">\r\n'
                                    '```md\r\n[dato](../Antigua/Parte/dato.py)\r\n```\r\n').encode(),
            "Congelada/corte.md": b'[dato](../Antigua/Parte/dato.py)\n',
            ".gitignore": b'*.pyc\n',
        }
        for nombre, contenido in self.archivos.items():
            p = self.raiz / nombre; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(contenido)
        self.g("add", "."); self.g("commit", "-qm", "inicio")
        self.mapa = {"movimientos": [{"origen": "Antigua", "destino": "Nueva"},
                                    {"origen": "Antigua/Parte", "destino": "Nueva/Sub"}],
                     "solo_enlaces_historicos": ["Historia"], "congelados": ["Congelada"]}

    def g(self, *args):
        return m.git(self.raiz, *args)

    def indice(self):
        return (self.raiz / ".git/index").read_bytes()

    def test_planificar_no_escribe_y_aplicar_deja_dos_capas_en_git(self):
        indice = self.indice(); p = m.planificar(self.raiz, self.mapa)
        self.assertEqual(indice, self.indice()); self.assertFalse((self.raiz / "Nueva").exists())
        archivo = self.base / "plan.json"; m.atomico(archivo, m.serializar(p))
        m.aplicar(json.loads(archivo.read_text(encoding="utf-8")), self.tx)
        self.assertEqual((self.raiz / "Nueva/Sub/dato.py").read_bytes(), b'\xef\xbb\xbfruta = "Nueva/Sub"\r\n')
        staged = self.g("show", ":Nueva/Sub/dato.py")
        self.assertEqual(staged, self.archivos["Antigua/Parte/dato.py"])
        self.assertTrue(self.g("diff", "--name-only")); self.assertTrue(self.g("diff", "--cached", "--name-only"))
        self.assertEqual((self.raiz / "Congelada/corte.md").read_bytes(), self.archivos["Congelada/corte.md"])
        historia = (self.raiz / "Historia/Registro.md").read_bytes()
        self.assertIn(b'Prosa Antigua/Parte y `Antigua/Parte`.', historia)
        self.assertIn(b'[dato](../Nueva/Sub/dato.py)', historia)
        self.assertIn(b'srcset="../Nueva/imagen.svg 1x, ../Nueva/imagen.svg 2x"', historia)
        self.assertIn(b'```md\r\n[dato](../Antigua/Parte/dato.py)\r\n```', historia)

    def test_cambios_tras_plan_y_plan_alterado_se_rechazan(self):
        p = m.planificar(self.raiz, self.mapa)
        (self.raiz / "Antigua/Guia.md").write_text("cambio", encoding="utf-8")
        with self.assertRaises(ValueError): m.aplicar(p, self.tx)
        self.assertFalse(self.tx.exists())
        (self.raiz / "Antigua/Guia.md").write_bytes(self.archivos["Antigua/Guia.md"])
        p["cambios"][0]["datos"] = base64.b64encode(b"alterado").decode()
        with self.assertRaises(ValueError): m.aplicar(p, self.tx)

    def test_restos_ignorados_y_no_seguidos_impiden_aplicar_sin_borrarlos(self):
        (self.raiz / "Antigua/resto.pyc").write_bytes(b"residuo")
        (self.raiz / "Antigua/nota.local").write_text("propio", encoding="utf-8")
        p = m.planificar(self.raiz, self.mapa)
        self.assertEqual(p["restos"], ["Antigua/nota.local", "Antigua/resto.pyc"])
        with self.assertRaises(ValueError): m.aplicar(p, self.tx)
        self.assertEqual((self.raiz / "Antigua/resto.pyc").read_bytes(), b"residuo")

    def test_colision_escape_y_simulacion_dentro_del_arbol(self):
        (self.raiz / "Nueva/Sub").mkdir(parents=True)
        (self.raiz / "Nueva/Sub/dato.py").write_bytes(b"ajeno")
        with self.assertRaises(ValueError): m.planificar(self.raiz, self.mapa)
        with self.assertRaises(ValueError): m.mapa_validado({"movimientos": [{"origen": "Antigua", "destino": "../afuera"}]})
        with self.assertRaises(ValueError): m.externo(self.raiz, self.raiz / "plan.json")

    def test_fallos_recuperan_archivos_indice_y_no_tocan_ajenos(self):
        for tipo in ("movimiento", "antes_escritura", "escritura"):
            with self.subTest(tipo=tipo):
                p = m.planificar(self.raiz, self.mapa); indice = self.indice()
                ajeno = self.raiz / "propio.local"; ajeno.write_bytes(b"no tocar")
                tx = self.base / tipo
                def fallar(evento):
                    if evento == tipo: raise RuntimeError("fallo inyectado")
                with self.assertRaises(RuntimeError): m.aplicar(p, tx, fallar)
                self.assertEqual(indice, self.indice())
                for nombre, contenido in self.archivos.items():
                    self.assertEqual((self.raiz / nombre).read_bytes(), contenido)
                self.assertEqual(ajeno.read_bytes(), b"no tocar")
                self.assertFalse((self.raiz / "Nueva").exists())
                m.recuperar(tx)  # idempotente

    def test_interrupcion_puede_recuperarse_en_otro_proceso(self):
        plan = self.base / "plan.json"; m.atomico(plan, m.serializar(m.planificar(self.raiz, self.mapa)))
        codigo = ("import sys,json,os; from pathlib import Path; sys.path.insert(0,sys.argv[1]); "
                  "import migrar_estructura as m; m.aplicar(json.loads(Path(sys.argv[2]).read_text(encoding='utf-8')),Path(sys.argv[3]),lambda e: os._exit(17) if e=='escritura' else None)")
        indice = self.indice()
        r = subprocess.run([sys.executable, "-I", "-c", codigo, str(Path(m.__file__).parent), str(plan), str(self.tx)], check=False)
        self.assertEqual(r.returncode, 17)
        m.recuperar(self.tx)
        self.assertEqual(indice, self.indice())
        self.assertFalse(self.g("status", "--porcelain", "--untracked-files=no"))

    def test_segmentos_dinamicos_bloquean_hasta_corregir_mapa(self):
        mapa = {**self.mapa, "segmentos_dinamicos_a_vigilar": ["fragmento"], "subcadenas_dinamicas_a_vigilar": ["fragmento/"]}
        p = self.raiz / "Antigua/segmentos.py"; p.write_text('ruta = "fragmento/archivo"\n', encoding="utf-8")
        self.g("add", "."); self.g("commit", "-qm", "fragmento")
        plan = m.planificar(self.raiz, mapa)
        self.assertTrue(plan["avisos"])
        self.assertTrue(any(a["segmento"] == "fragmento/" for a in plan["avisos"]))
        with self.assertRaises(ValueError): m.aplicar(plan, self.tx)

    def test_guardia_ast_rechaza_reescritura_python_invalida(self):
        p = self.raiz / "Antigua/otro.py"; p.write_text('Antigua = 1\n',encoding="utf-8")
        self.g("add", "."); self.g("commit", "-qm", "variable")
        mapa = {"movimientos": [{"origen": "Antigua", "destino": "Nombre-invalido"}]}
        with self.assertRaises(SyntaxError): m.planificar(self.raiz,mapa)
        self.assertEqual(p.read_text(encoding="utf-8"),'Antigua = 1\n')

    def test_interrupcion_durante_reemplazo_atomico_recupera_temporal(self):
        plan = self.base / "plan.json"; m.atomico(plan, m.serializar(m.planificar(self.raiz,self.mapa)))
        codigo = ("import sys,json,os; from pathlib import Path; sys.path.insert(0,sys.argv[1]); import migrar_estructura as m; "
                  "original=m.os.replace; m.os.replace=lambda a,b: os._exit(18) if str(b).endswith('Guia.md') else original(a,b); "
                  "m.aplicar(json.loads(Path(sys.argv[2]).read_text(encoding='utf-8')),Path(sys.argv[3]))")
        r = subprocess.run([sys.executable,"-I","-c",codigo,str(Path(m.__file__).parent),str(plan),str(self.tx)],check=False)
        self.assertEqual(r.returncode,18)
        m.recuperar(self.tx)
        self.assertFalse(list(self.raiz.rglob('*.nuevo')))
        self.assertFalse(self.g("status","--porcelain","--untracked-files=no"))

    def test_literal_compatible_y_ajuste_partido_son_explicitos(self):
        ruta = "Antigua/datos.ps1"
        (self.raiz/ruta).write_text('$legacy = "Antigua/Parte"\n$actual = "Antigua/imagen.svg"\n$corta = "parte"\n',encoding="utf-8")
        self.g("add", "."); self.g("commit", "-qm", "compatibilidad")
        mapa = {**self.mapa, "segmentos_dinamicos_a_vigilar": ["Antigua"],
                "literales_compatibles": [{"ruta":ruta,"literal":'"Antigua/Parte"',"motivo":"dato anterior"}],
                "ajustes_por_archivo": [{"ruta":ruta,"antes":'"parte"',"despues":'"sub"',"veces":1,"motivo":"segmento operativo"}]}
        p = m.planificar(self.raiz,mapa)
        f = next(x for x in p["cambios"] if x["ruta"]==ruta)
        s = base64.b64decode(f["datos"]).decode()
        self.assertIn('$legacy = "Antigua/Parte"',s)
        self.assertIn('$actual = "Nueva/imagen.svg"',s)
        self.assertIn('$corta = "sub"',s)
        self.assertFalse(any(a["ruta"]==f["destino"] for a in p["avisos"]))
        mapa["ajustes_por_archivo"][0]["veces"]=2
        with self.assertRaises(ValueError): m.planificar(self.raiz,mapa)

    def test_archivo_suelto_a_subcarpeta_conserva_barras_posix(self):
        datos = b'entrada = "Entrada.md"\n'
        reglas = [{"origen":"Entrada.md","destino":"Nueva/Entrada.md"}]
        self.assertEqual(m.contenido(datos,"codigo.py","codigo.py",reglas,{}),b'entrada = "Nueva/Entrada.md"\n')


if __name__ == "__main__":
    unittest.main()
