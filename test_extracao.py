import json
import unittest
from datetime import date
from pathlib import Path

from extracao import extrair


class TesteExtracao(unittest.TestCase):
    def test_casos_originais(self):
        casos = json.loads(Path(__file__).with_name("casos-sinteticos.json").read_text(encoding="utf-8"))
        for caso in casos["casos"]:
            with self.subTest(caso=caso["id"]):
                referencia = caso["data_referencia"]
                eventos = extrair(caso["relato"], date.fromisoformat(referencia) if referencia else None)
                self.assertEqual([evento.model_dump(mode="json") for evento in eventos], caso["eventos"])

    def test_datas_alternativas_preservam_o_trecho(self):
        for relato in (
            "Senti coceira ontem ou anteontem",
            "Fiquei rouco em 2026-12-01 ou em 2026-12-02",
            "Fiquei rouco em 1 de dezembro de 2026 ou em 2 de dezembro de 2026",
            "Fiquei rouco na segunda passada ou na terça passada",
        ):
            with self.subTest(relato=relato):
                evento, = extrair(relato + ".", date(2026, 12, 3))
                self.assertEqual(evento.trecho_original, relato)
                self.assertIsNone(evento.data)
                self.assertTrue(evento.revisar)

    def test_alternativa_entre_palavras_nao_anula_data(self):
        evento, = extrair("Ontem senti ardor ou coceira.", date(2026, 12, 3))
        self.assertEqual(evento.data, date(2026, 12, 2))
        self.assertFalse(evento.revisar)
