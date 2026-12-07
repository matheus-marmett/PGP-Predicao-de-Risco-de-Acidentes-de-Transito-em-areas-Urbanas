"""Teste de aceite: a aplicação Streamlit abre sem erros e usa o modelo treinado."""
from pathlib import Path

import pytest

testing = pytest.importorskip("streamlit.testing.v1", reason="streamlit não instalado")

APP = Path(__file__).resolve().parents[1] / "codigo_fonte" / "visualizacao" / "app.py"


@pytest.fixture(scope="module")
def app():
    at = testing.AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    return at


def test_app_abre_sem_excecoes(app):
    assert not app.exception


def test_app_carrega_o_modelo(app):
    avisos = [w.value for w in app.warning]
    assert not any("não pôde ser carregado" in aviso for aviso in avisos), avisos


def test_app_exibe_titulo_e_indicadores(app):
    assert "Predição de Hotspots" in app.title[0].value
    metricas = {m.label: m.value for m in app.metric}
    assert metricas["Hexágonos analisados"] == "462"
    assert metricas["Hotspots previstos"] == "88"
