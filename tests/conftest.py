"""Fixtures compartilhadas pelos testes: caminhos e artefatos consumidos pela aplicação."""
import json
from pathlib import Path

import joblib
import pandas as pd
import pytest

RAIZ = Path(__file__).resolve().parents[1]
CODIGO = RAIZ / "codigo_fonte"
APP = CODIGO / "visualizacao" / "app.py"
ARQ_MODELO = CODIGO / "modelos" / "modelo_hotspot_bh_h3.joblib"
ARQ_META = CODIGO / "modelos" / "metadados_modelo.json"
ARQ_HEX = CODIGO / "dados" / "hexagonos_bh.csv"
ARQ_HIST = CODIGO / "dados" / "historico_mensal_bh.csv"


def pytest_configure(config):
    # O modelo foi salvo com scikit-learn 1.6.1; versões mais novas avisam ao carregá-lo.
    # O aviso é esperado: test_previsoes_reproduzem_as_probabilidades_salvas confere que as previsões não mudam.
    config.addinivalue_line("filterwarnings", "ignore::sklearn.exceptions.InconsistentVersionWarning")


@pytest.fixture(scope="session")
def metadados():
    with open(ARQ_META, encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="session")
def modelo():
    return joblib.load(ARQ_MODELO)


@pytest.fixture(scope="session")
def hexagonos():
    return pd.read_csv(ARQ_HEX)


@pytest.fixture(scope="session")
def historico():
    return pd.read_csv(ARQ_HIST)
