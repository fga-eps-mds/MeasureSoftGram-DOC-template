from __future__ import annotations

import unittest

import config
from scripts import fontes


class TestFontes(unittest.TestCase):
    def test_le_as_fontes_opcionais_do_coleta_yml(self):
        self.assertEqual(config.FONTES, {"zenhub": False, "github": True})

    def test_saidas_para_o_workflow(self):
        self.assertEqual(fontes.saidas(), ["zenhub=false", "github=true", "zenhub_workspace="])

    def test_projetos_do_sonar_saem_da_lista_de_repositorios(self):
        self.assertIn("fga-eps-mds_2026.2-MeasureSoftGram-Service", config.SONAR_PROJETOS)
        self.assertEqual(len(config.SONAR_PROJETOS), len(config.GITHUB_REPOS))


if __name__ == "__main__":
    unittest.main()
