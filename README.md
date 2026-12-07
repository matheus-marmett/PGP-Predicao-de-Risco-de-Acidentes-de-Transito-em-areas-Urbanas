# Predição de Risco de Acidentes de Trânsito em Áreas Urbanas

[![Testes](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/actions/workflows/testes.yml/badge.svg)](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/actions/workflows/testes.yml)

**Disciplina:** Planejamento e Gestão de Projetos (PGP) - Ciência da Computação

**Integrantes:** Matheus de Anhaya Marmett & Guilherme Scortegagna Ribeiro

Projeto proposto pelo docente Fabricio Herpich, responsável por ministrar a disciplina de Planejamento e Gestão de Projetos no curso de graduação em Ciência da Computação pela Universidade Federal da Fronteira Sul (UFFS), Campus Chapecó/SC.

Objetivos do projeto:

* Desenvolver um projeto aplicando Machine Learning para a Segurança Pública Brasileira.
* Conduzir o ciclo de vida de um projeto de ML, de ponta a ponta.
* Entregar uma solução tecnológica completa e publicada.
* Comunicar cientificamente os resultados por meio de um artigo.

---

## 📄 Artigo Científico

O artigo científico completo sobre a predição espaço-temporal de hotspots de acidentes de trânsito em Belo Horizonte utilizando indexação H3, modelos de Machine Learning e a metodologia DSRM está disponível em:

* **Artigo Científico (PDF):** [`documentacao/artigo/artigo_hotspots_bh.pdf`](documentacao/artigo/artigo_hotspots_bh.pdf)
* **Artigo Científico (Word):** [`documentacao/artigo/artigo_hotspots_bh.docx`](documentacao/artigo/artigo_hotspots_bh.docx)
* **Versão editável (Google Docs):** [Acessar documento](https://docs.google.com/document/d/1cSGHn5iTDPIglaVhDRAHO9t2_PpPaSP_CavH2OUc2HY/edit?usp=sharing)

---

## 📦 Releases

Cada sprint entregue tem uma release no GitHub, que aponta para o estado do repositório ao final da sprint. As releases v0.0 a v0.3 foram criadas retroativamente, a partir do último commit de cada sprint. A **v1.0** é a release final do projeto.

| Versão | Sprint | Conteúdo principal |
| --- | --- | --- |
| [`v0.0`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.0) | Sprint 0 – Estruturação e iniciação | Project Model Canvas, backlog inicial e estrutura do repositório |
| [`v0.1`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.1) | Sprint 1 – Validação dos dados e exploração | Backlog priorizado e exploração dos dados |
| [`v0.2`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.2) | Sprint 2 – Engenharia de dados e modelo baseline | Primeiro modelo exportado (substituído na v0.4) |
| [`v0.3`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.3) | Sprint 3 – Desenvolvimento e publicação do MVP | Primeira versão do app em Streamlit (reescrito na v0.4) |
| [`v0.4`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.4) | Sprint 4 – Validação, explicabilidade e release intermediária | Modelo sem vazamento de dados, app atualizado e artigo revisado |
| [`v1.0`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v1.0) | Sprint 5 – Consolidação e release final | Artigo completo, testes automatizados, licença e guia de reprodução (versão final) |

Lista completa: [Releases do repositório](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases)

---

## 🚀 Entregáveis do Projeto

### Entregáveis da Sprint 0

* **Project Model Canvas (PMC):** [`documentacao/canvas.md`](documentacao/canvas.md)
* **Product Backlog:** [`documentacao/backlog.md`](documentacao/backlog.md)
* **Quadro Kanban:** [Acessar GitHub Projects](https://github.com/users/matheus-marmett/projects/1)
* **Release:** [`v0.0`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.0)

### Entregáveis da Sprint 1

* **Product Backlog priorizado (Histórias de Usuário):** [`documentacao/backlog.md`](documentacao/backlog.md)
* **Notebook de Exploração:** [`notebooks/01_exploracao_dados.ipynb`](notebooks/01_exploracao_dados.ipynb) · [Google Colab](https://colab.research.google.com/drive/1rqLzvzHPVH2hqNjvK_Y4RLOM6Did7ZQR?usp=sharing)
* **Release:** [`v0.1`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.1)

### Entregáveis da Sprint 2

* **Notebook de Pipeline e Modelagem (H3 + ML):** [`notebooks/02_feature_engineering_e_treinamento.ipynb`](notebooks/02_feature_engineering_e_treinamento.ipynb) · [Google Colab](https://colab.research.google.com/drive/14jam3dvSFaVjhnrpr-RLYCx8IZuLfFgT?usp=sharing)
* **Atualizações no Quadro Kanban:** [Acessar GitHub Projects](https://github.com/users/matheus-marmett/projects/1)
* **Atualizações do Artigo Científico:** [Google Docs](https://docs.google.com/document/d/1cSGHn5iTDPIglaVhDRAHO9t2_PpPaSP_CavH2OUc2HY/edit?usp=sharing)
* **Modelo Treinado Exportado (`.joblib`):** [`codigo_fonte/modelos/`](codigo_fonte/modelos/)
* **Release:** [`v0.2`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.2)

### Entregáveis da Sprint 3

* **Aplicação Web (Streamlit Cloud - MVP público):** [Acessar Solução Web](https://pgp-predicao-acidentes-transito.streamlit.app/)
* **Código Fonte da Aplicação:** [`codigo_fonte/visualizacao/app.py`](codigo_fonte/visualizacao/app.py)
* **Especificação de Dependências:** [`requirements.txt`](requirements.txt)
* **Quadro Kanban Final:** [Acessar GitHub Projects](https://github.com/users/matheus-marmett/projects/1)
* **Release:** [`v0.3`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.3)

### Entregáveis da Sprint 4

* **Notebook de Modelagem Preditiva (H3 + ML + LIME):** [`notebooks/03_modelagem_preditiva.ipynb`](notebooks/03_modelagem_preditiva.ipynb) · [Google Colab](https://colab.research.google.com/drive/1Gw0L65qX25j-XYbZM3rCbA10mPib-Nxy?usp=sharing) Pipeline refeito sem vazamento de dados: recorte pelo limite oficial de Belo Horizonte, alvo P90 recalculado a cada mês, 15 atributos calculados só com meses anteriores, divisão temporal (treino até 2024, teste em 2025), comparação com heurísticas de referência, importância por permutação e LIME.
* **Modelo atualizado e metadados:** [`codigo_fonte/modelos/`](codigo_fonte/modelos/). Regressão Logística, melhor PR-AUC no teste (0,9106).
* **MVP atualizado (Streamlit Cloud):** [Acessar Solução Web](https://pgp-predicao-acidentes-transito.streamlit.app/). Mapa de risco dos 462 hexágonos de BH, filtros por risco e bairro, ranking exportável, histórico mensal e fatores da previsão de cada hexágono.
* **Release (intermediária):** [`v0.4`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v0.4)
* **Artigo Científico atualizado (Resultados, Discussão e Limitações):** [Google Docs](https://docs.google.com/document/d/1cSGHn5iTDPIglaVhDRAHO9t2_PpPaSP_CavH2OUc2HY/edit?usp=sharing) · [versão salva na release `v0.4`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/blob/v0.4/documentacao/artigo/artigo_hotspots_bh.docx)
* **Quadro Kanban:** [Acessar GitHub Projects](https://github.com/users/matheus-marmett/projects/1)

### Entregáveis da Sprint 5

* **Release final:** [`v1.0`](https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas/releases/tag/v1.0)
* **Artigo Científico completo (Trabalhos Futuros e Considerações Finais):** [PDF](documentacao/artigo/artigo_hotspots_bh.pdf) · [Word](documentacao/artigo/artigo_hotspots_bh.docx) · [Google Docs](https://docs.google.com/document/d/1cSGHn5iTDPIglaVhDRAHO9t2_PpPaSP_CavH2OUc2HY/edit?usp=sharing)
* **Reprodutibilidade:** [guia de reprodução do zero](#-como-reproduzir-do-zero), notebook 01 executável do início ao fim e versões mínimas das bibliotecas em [`requirements.txt`](requirements.txt)
* **Testes automatizados:** [`tests/`](tests/), executados pelo GitHub Actions a cada atualização ([`.github/workflows/testes.yml`](.github/workflows/testes.yml))
* **Licença:** [`LICENSE`](LICENSE) (MIT)
* **Canvas e backlog revisados:** [`documentacao/canvas.md`](documentacao/canvas.md) · [`documentacao/backlog.md`](documentacao/backlog.md)
* **Quadro Kanban:** [Acessar GitHub Projects](https://github.com/users/matheus-marmett/projects/1)

A apresentação final prevista no backlog (PB48 a PB50) foi dispensada pelo professor, que avalia o projeto pelas entregas de cada sprint.

---

## 🧠 Pipeline de Dados e Modelo

O pipeline final roda no Google Colab em dois notebooks: o [`01_exploracao_dados.ipynb`](notebooks/01_exploracao_dados.ipynb) faz o primeiro recorte de Belo Horizonte na base nacional do RENAEST e gera o `renaest_bh_limpo.csv`, e o [`03_modelagem_preditiva.ipynb`](notebooks/03_modelagem_preditiva.ipynb) faz o restante:

1. **Limpeza:** registros do RENAEST dentro do limite oficial de Belo Horizonte ([`dados/limite_bh.geojson`](dados/limite_bh.geojson), malha IBGE), sem duplicatas e restritos aos meses com cobertura regular.
2. **Indexação espacial:** cada acidente é associado a um hexágono Uber H3 de resolução 8 (~0,74 km²).
3. **Alvo:** um hexágono é *hotspot* no mês quando seu número de acidentes está no percentil 90 entre os hexágonos de BH naquele mês.
4. **Atributos:** apenas informações de meses anteriores (histórico de acidentes, frequência como hotspot, óbitos, perfil horário, vizinhança e sazonalidade).
5. **Validação temporal:** treino nos meses até 2024 e teste em 2025, com comparação contra heurísticas simples e explicabilidade com LIME.

O notebook gera os arquivos consumidos pelo app:

| Arquivo | Conteúdo |
| --- | --- |
| `codigo_fonte/modelos/modelo_hotspot_bh_h3.joblib` | Modelo treinado (pipeline scikit-learn) |
| `codigo_fonte/modelos/metadados_modelo.json` | Atributos, período, configurações e métricas de teste |
| `codigo_fonte/dados/hexagonos_bh.csv` | Atributos de cada hexágono para a previsão do mês seguinte |
| `codigo_fonte/dados/historico_mensal_bh.csv` | Acidentes, óbitos e rótulo de hotspot por hexágono e mês |

Para atualizar o modelo com dados novos, rode o notebook 03 e substitua esses quatro arquivos.

O notebook [`02_feature_engineering_e_treinamento.ipynb`](notebooks/02_feature_engineering_e_treinamento.ipynb) é histórico (Sprint 2): seus atributos eram calculados no mesmo mês do rótulo, o que causava vazamento de dados. Ele foi mantido como registro e substituído pelo notebook 03 na Sprint 4.

---

## 🔁 Como Reproduzir do Zero

1. Baixe a base do RENAEST em [dados.transportes.gov.br/dataset/renaest](https://dados.transportes.gov.br/dataset/renaest) e salve o arquivo na raiz do seu Google Drive (`MyDrive`). O projeto usou o `Acidentes_DadosAbertos_20260412.csv` (≈ 2,6 GB, baixado em setembro de 2026); uma versão mais nova da base pode gerar números diferentes dos do artigo.
2. Abra o [`notebooks/01_exploracao_dados.ipynb`](notebooks/01_exploracao_dados.ipynb) no Google Colab e use **Ambiente de execução → Executar tudo**. Ele grava o `renaest_bh_limpo.csv` no Drive.
3. Abra o [`notebooks/03_modelagem_preditiva.ipynb`](notebooks/03_modelagem_preditiva.ipynb) e use **Executar tudo**. Ele instala o que precisa, lê o `renaest_bh_limpo.csv`, treina e avalia os modelos (semente fixa, `SEED = 42`) e salva os resultados em `MyDrive/pgp_saidas/`. A célula 15 baixa os quatro arquivos usados pelo app.
4. Copie `modelo_hotspot_bh_h3.joblib` e `metadados_modelo.json` para `codigo_fonte/modelos/`, e `hexagonos_bh.csv` e `historico_mensal_bh.csv` para `codigo_fonte/dados/`.
5. Rode os testes e o app, como descrito abaixo.

O modelo publicado foi treinado no Colab com scikit-learn 1.6.1 e numpy 2.x. Os testes conferem que, com as bibliotecas instaladas, ele gera exatamente as probabilidades salvas pelo notebook.

---

## 🛠️ Como Executar a Aplicação Localmente

1. Clone o repositório:
   ```bash
   git clone https://github.com/matheus-marmett/PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas.git
   cd PGP-Predicao-de-Risco-de-Acidentes-de-Transito-em-areas-Urbanas
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Execute o servidor Streamlit:
   ```bash
   streamlit run codigo_fonte/visualizacao/app.py
   ```

---

## 🧪 Testes

Os testes em [`tests/`](tests/) verificam se:

* o modelo carrega e espera os mesmos 15 atributos registrados nos metadados;
* as previsões reproduzem as probabilidades, a classificação e o ranking salvos em `hexagonos_bh.csv`;
* os hexágonos H3 são válidos e o histórico cobre os 55 meses e os 462 hexágonos;
* o modelo escolhido tem a maior PR-AUC e os números citados no artigo continuam iguais aos dos arquivos;
* o app abre sem erros e usa o modelo treinado (teste de aceite com `streamlit.testing`).

Para rodar localmente:

```bash
pip install -r requirements-dev.txt
pytest -v
```

O GitHub Actions roda os mesmos testes a cada push na `main` ([`.github/workflows/testes.yml`](.github/workflows/testes.yml)).

---

## 🗂️ Estrutura do Repositório

Os nomes das pastas foram definidos na Sprint 0. Eles foram mantidos para não mudar o caminho do app publicado no Streamlit Cloud, que depende do arquivo principal `codigo_fonte/visualizacao/app.py`. A tabela mostra onde está cada item da estrutura pedida pela disciplina:

| Estrutura da disciplina | Neste repositório |
| --- | --- |
| `README.md`, `LICENSE`, `requirements.txt` | Na raiz, com os mesmos nomes (mais o `requirements-dev.txt`, para os testes) |
| `article/` | [`documentacao/artigo/`](documentacao/artigo/) |
| `docs/` | [`documentacao/`](documentacao/): Canvas e backlog |
| `data/` | [`dados/`](dados/): limite oficial de BH (as bases brutas e processadas ficam no Google Drive, pelo tamanho) e [`codigo_fonte/dados/`](codigo_fonte/dados/): arquivos usados pelo app |
| `models/` | [`codigo_fonte/modelos/`](codigo_fonte/modelos/) |
| `notebooks/` | [`notebooks/`](notebooks/) |
| `src/` · `app/` | [`codigo_fonte/visualizacao/`](codigo_fonte/visualizacao/): app Streamlit |
| `tests/` | [`tests/`](tests/) |
| `.github/` | [`.github/`](.github/): workflow de testes e modelos de issue |

---

## 📜 Licença

O código e a documentação deste repositório estão sob a licença [MIT](LICENSE). Os dados de acidentes são do RENAEST (Ministério dos Transportes) e seguem os termos de uso da fonte.
