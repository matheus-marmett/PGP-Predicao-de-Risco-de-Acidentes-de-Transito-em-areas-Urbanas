"""Testes unitários e de integração do modelo e dos arquivos de dados exportados pelo notebook 03."""
import numpy as np
import pandas as pd
import pytest

COLUNAS_APP = ["h3", "bairro", "probabilidade", "previsao_hotspot", "ranking_risco"]


def test_atributos_do_modelo_iguais_aos_metadados(modelo, metadados):
    assert list(modelo.feature_names_in_) == metadados["features"]


def test_modelo_e_regressao_logistica_com_padronizacao(modelo, metadados):
    assert metadados["modelo"] == "Regressão Logística"
    assert [nome for nome, _ in modelo.steps] == ["standardscaler", "logisticregression"]


def test_hexagonos_tem_as_colunas_usadas_pelo_app(hexagonos, metadados):
    faltando = set(metadados["features"] + COLUNAS_APP) - set(hexagonos.columns)
    assert not faltando


def test_hexagonos_h3_validos_e_unicos(hexagonos, metadados):
    assert len(hexagonos) == metadados["n_hexagonos"]
    assert hexagonos["h3"].is_unique
    # índices H3 de resolução 8 têm 15 dígitos hexadecimais e começam com "88"
    assert hexagonos["h3"].str.fullmatch(r"88[0-9a-f]{13}").all()


def test_atributos_sem_valores_ausentes(hexagonos, metadados):
    assert not hexagonos[metadados["features"]].isna().any().any()


def test_previsoes_reproduzem_as_probabilidades_salvas(modelo, metadados, hexagonos):
    prob = modelo.predict_proba(hexagonos[metadados["features"]])[:, 1]
    np.testing.assert_allclose(prob, hexagonos["probabilidade"], atol=1e-9)
    assert ((prob >= 0) & (prob <= 1)).all()


def test_classificacao_e_ranking_coerentes_com_as_probabilidades(hexagonos, metadados):
    esperado = (hexagonos["probabilidade"] >= metadados["limiar_decisao"]).astype(int)
    assert (hexagonos["previsao_hotspot"] == esperado).all()
    ranking = hexagonos["probabilidade"].rank(ascending=False, method="min").astype(int)
    assert (hexagonos["ranking_risco"] == ranking).all()


def test_historico_cobre_todo_o_periodo_e_todos_os_hexagonos(historico, hexagonos, metadados):
    inicio, fim = metadados["periodo_dados"]
    meses = pd.period_range(inicio, fim, freq="M").astype(str)
    assert sorted(historico["periodo"].unique()) == list(meses)
    assert set(historico["h3"]) == set(hexagonos["h3"])
    assert len(historico) == len(meses) * len(hexagonos)  # painel completo hexágono × mês
    assert int(historico["acidentes"].sum()) == metadados["n_acidentes"]


def test_modelo_escolhido_tem_a_maior_pr_auc(metadados):
    metricas = pd.DataFrame(metadados["metricas_teste"]).set_index("Modelo")
    assert metricas["PR-AUC"].idxmax() == metadados["modelo"]


@pytest.mark.parametrize(
    "valor, esperado",
    [
        pytest.param(lambda m, h: m["n_hexagonos"], 462, id="hexagonos_analisados"),
        pytest.param(lambda m, h: m["n_acidentes"], 350745, id="acidentes_na_base"),
        pytest.param(lambda m, h: int(h["previsao_hotspot"].sum()), 88, id="hotspots_previstos_jan2026"),
        pytest.param(lambda m, h: _metrica(m, "PR-AUC"), 0.9106, id="pr_auc_regressao_logistica"),
        pytest.param(lambda m, h: _metrica(m, "Recall"), 0.9655, id="recall_regressao_logistica"),
    ],
)
def test_numeros_citados_no_artigo(metadados, hexagonos, valor, esperado):
    """Garante que os números publicados no artigo continuam iguais aos dos artefatos do app."""
    assert valor(metadados, hexagonos) == pytest.approx(esperado)


def _metrica(metadados, nome):
    linha = next(r for r in metadados["metricas_teste"] if r["Modelo"] == metadados["modelo"])
    return linha[nome]
