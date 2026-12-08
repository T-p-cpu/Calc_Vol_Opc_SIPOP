# Calc_Vol_Opc_SIPOP — Como executar

Projeto de cálculo de volatilidades condicionais do PLD (Submercado Sudeste)
e de precificação de opções CALL/PUT via Monte Carlo, no âmbito do projeto SIPOP.

Este guia explica como rodar **todo o projeto com um único comando**, usando o
script mestre `executar_tudo.py`, e lista as ferramentas e versões utilizadas.

---

## 1. Visão geral do pipeline

O repositório tem 8 notebooks Jupyter. O script mestre roda todos eles **na ordem
de dependência**. Cada notebook grava os resultados **na sua própria pasta**.

| Etapa | Parte | Notebook | Onde ficam os resultados |
|:-:|---|---|---|
| 1 | Parte 1 · HAR-RV | `1-CALCULO_VOLATILIDADES/HAR-RV/CALCULO_VOLATILIDADE_HAR_RV.ipynb` | `1-CALCULO_VOLATILIDADES/HAR-RV/` |
| 2 | Parte 1 · EGARCH | `1-CALCULO_VOLATILIDADES/EGARCH/CALCULO_VOLATILIDADE_EGARCH.ipynb` | `1-CALCULO_VOLATILIDADES/EGARCH/` |
| 3 | Parte 1 · GJR-GARCH | `1-CALCULO_VOLATILIDADES/GJR/CALCULO_VOLATILIDADE_GJR.ipynb` | `1-CALCULO_VOLATILIDADES/GJR/` |
| 4 | Parte 1 · EGARCH-t | `1-CALCULO_VOLATILIDADES/EGARCH-t/CALCULO_VOLATILIDADE_EGARCH_t.ipynb` | `1-CALCULO_VOLATILIDADES/EGARCH-t/` |
| 5 | Parte 1 · GJR-GARCH-t | `1-CALCULO_VOLATILIDADES/GJR-t/CALCULO_VOLATILIDADE_GJR_t.ipynb` | `1-CALCULO_VOLATILIDADES/GJR-t/` |
| 6 | Parte 3 · Critérios de ajuste (AIC, BIC, log-verossimilhança) | `CALC CRI AJUS EGARCH GJR/CALCULO_CRITERIOS_AJUSTE.ipynb` | `CALC CRI AJUS EGARCH GJR/` |
| 7 | Parte 4 · Acurácia preditiva (MSE, MAE, QLIKE, Mincer-Zarnowitz, Diebold-Mariano) | `CALC MET ACURACIA PREDIT/CALCULO_METRICAS_ACURACIA_PREDITIVA.ipynb` | `CALC MET ACURACIA PREDIT/` |
| 8 | Parte 2 · Opções via Monte Carlo (módulos 01 a 09) | `2-CALCULO_OPCOES/CALCULADOR_OPCOES.ipynb` | `2-CALCULO_OPCOES/RESULTADOS/` |

Ao terminar a etapa 5, o script copia as 5 planilhas `Volatilidades_*_1W1M1Y.xlsx`
da Parte 1 para `2-CALCULO_OPCOES/`. As etapas 7 e 8 usam essas planilhas como entrada.

```text
Preços diários do PLD (.xlsx)
        │
        ▼
[1–5] Parte 1: HAR-RV · EGARCH · GJR · EGARCH-t · GJR-t
        │  (Volatilidades_*_1W1M1Y.xlsx copiadas para 2-CALCULO_OPCOES/)
        ├──────────────► [6] Critérios de ajuste
        ├──────────────► [7] Acurácia preditiva
        ▼
[8] Parte 2: merge → MC-A (σ constante) → MC-B (σ(t) dinâmica) → métricas
             → dashboard Excel → heatmaps → correlações σ × erro
             → dashboard Plotly → relatório final (.docx)
```

---

## 2. Pré-requisitos

- **Python 3.9 ou superior** (testado com Python 3.13).
- `pip` disponível no terminal.
- Cerca de **1 GB de espaço livre**, para os resultados e as figuras.
- Opcional: **Microsoft Word**, no Windows ou no macOS, para gerar o relatório final em PDF.
  Sem o Word, o relatório sai só em `.docx`.

Os notebooks **não precisam do Jupyter** para rodar pelo script mestre. O script
os executa como programas Python comuns.

---

## 3. Passo a passo

### Passo 1 — Baixar o repositório

```bash
git clone https://github.com/T-p-cpu/Calc_Vol_Opc_SIPOP.git
cd Calc_Vol_Opc_SIPOP
```

Também dá para baixar o ZIP pelo GitHub (**Code → Download ZIP**) e descompactar.

### Passo 2 — (Recomendado) Criar um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (cmd)
.venv\Scripts\activate.bat

# Linux / macOS
source .venv/bin/activate
```

> No Linux/macOS, use `python3` no lugar de `python` se for o caso.

### Passo 3 — Instalar as dependências

Escolha uma das opções:

```bash
# Opção A: deixar o próprio script instalar
python executar_tudo.py --instalar

# Opção B: instalar manualmente
pip install pandas numpy scipy arch openpyxl matplotlib seaborn plotly xlsxwriter python-docx pyarrow
```

Opcional, para gerar o relatório final em PDF (só funciona com o Word instalado):

```bash
pip install docx2pdf
```

### Passo 4 — Conferir as etapas

```bash
python executar_tudo.py --listar
```

O comando mostra as 8 etapas, o notebook de cada uma e a pasta de saída.

### Passo 5 — Rodar tudo

```bash
python executar_tudo.py
```

No terminal aparece o andamento de cada etapa, com a saída dos próprios notebooks.
No fim vem um resumo:

```text
======================================================================
RESUMO
======================================================================
✓ 1. Parte 1 · HAR-RV                                         0m02s
      resultados em: 1-CALCULO_VOLATILIDADES/HAR-RV/
...
✓ 8. Parte 2 · Opções Monte Carlo (módulos 01–09)            11m25s
      resultados em: 2-CALCULO_OPCOES/RESULTADOS/
----------------------------------------------------------------------
Tempo total: 11m40s | 8 ok, 0 com falha
```

**Tempo esperado:** cerca de 12 minutos no total. As etapas 1 a 7 levam poucos
segundos cada. A etapa 8 leva uns 11 minutos, por causa do Monte Carlo com
10.000 simulações por contrato. O tempo varia com o computador.

### Passo 6 — Conferir os resultados

Veja a seção 5 (*Resultados gerados*). Se alguma etapa falhar, abra o log dela
em `_execucao/logs/`.

---

## 4. Opções do script mestre

| Comando | O que faz |
|---|---|
| `python executar_tudo.py` | Roda as 8 etapas em sequência |
| `python executar_tudo.py --listar` | Lista as etapas e sai |
| `python executar_tudo.py --apenas 1 2 8` | Roda só as etapas indicadas |
| `python executar_tudo.py --a-partir 6` | Roda da etapa 6 até o fim |
| `python executar_tudo.py --parar-no-erro` | Interrompe na primeira etapa que falhar (o padrão é continuar) |
| `python executar_tudo.py --instalar` | Instala as dependências antes de rodar |

As opções podem ser combinadas, por exemplo `python executar_tudo.py --instalar --parar-no-erro`.

**Exemplos úteis:**

- Mudou algo só na precificação? Rode `python executar_tudo.py --apenas 8`.
- Mudou um modelo de volatilidade? Rode `python executar_tudo.py --a-partir 1`
  (ou só o modelo alterado, seguido de `--apenas 5 6 7 8`). A etapa 5 é a que
  copia as planilhas para a Parte 2.

> **Atenção:** se usar `--apenas` sem incluir a etapa 5, as planilhas da Parte 1 **não**
> são copiadas para `2-CALCULO_OPCOES/`, e a Parte 2 usa as cópias que já estavam lá.

---

## 5. Resultados gerados

### Parte 1 — Volatilidades (uma planilha por modelo)

Cada planilha tem duas abas: a série (volatilidade realizada, diária, 1W, 1M e 1Y,
inclusive anualizadas) e `Parametros` (parâmetros estimados, AIC, BIC e convergência).

- `1-CALCULO_VOLATILIDADES/HAR-RV/Volatilidades_HAR_RV_1W1M1Y.xlsx`
- `1-CALCULO_VOLATILIDADES/EGARCH/Volatilidades_EGARCH_1W1M1Y.xlsx`
- `1-CALCULO_VOLATILIDADES/GJR/Volatilidades_GJR_1W1M1Y.xlsx`
- `1-CALCULO_VOLATILIDADES/EGARCH-t/Volatilidades_EGARCH_t_1W1M1Y.xlsx`
- `1-CALCULO_VOLATILIDADES/GJR-t/Volatilidades_GJR_t_1W1M1Y.xlsx`

### Parte 3 — Critérios de ajuste

- `CALC CRI AJUS EGARCH GJR/criterios_ajuste_egarch_gjr.csv`
- `CALC CRI AJUS EGARCH GJR/criterios_ajuste_egarch_gjr.xlsx`

### Parte 4 — Acurácia preditiva

Todos em `CALC MET ACURACIA PREDIT/`:

- `metricas_amostra_completa.csv` e `metricas_dias_efetivos.csv`
- `dm_stat_matrix.csv` e `dm_p_matrix.csv` (teste de Diebold-Mariano)
- `ranking_sintetico.csv`
- `dataset_unificado_completo.csv`
- `resultados_finais.json`

### Parte 2 — Opções via Monte Carlo

Todos em `2-CALCULO_OPCOES/RESULTADOS/`:

| Pasta / arquivo | Conteúdo |
|---|---|
| `df_vols_merged.parquet`, `saida_parquet.csv` | Base consolidada das 5 volatilidades (módulo 01) |
| `RESULTADOS_MC_OPCAO_A/` | Prêmios com σ constante, por ano (2019–2024) e consolidado |
| `RESULTADOS_MC_OPCAO_B/` | Prêmios com σ(t) dinâmica, por ano (2019–2024) e consolidado |
| `METRICAS_MC/` | `Metricas_MC.xlsx` (RMSE, MAE, MAPE, SMAPE) e `Rankings_MC.xlsx` |
| `DASHBOARDS/` | `Dashboard_Opcoes_MC.xlsx` e `dashboard_plotly_opcoes_mc.html` (abre no navegador) |
| `HEATMAPS_MC/` | Heatmaps PNG por métrica (`RMSE/`, `MAE/`, `MAPE/`, `SMAPE/`) e `COMPARATIVO_A_B/` |
| `CORRELACAO_SIGMA/` | `Correlacoes_sigma_erros.csv` e gráficos de dispersão em `SCATTERS/` |
| `RELATORIOS/` | `Relatorio_Final_Opcoes_MC.docx` (e `.pdf`, se houver Word + docx2pdf) |

### Arquivos de execução

- `_execucao/logs/NN_<notebook>.log`: saída completa de cada etapa.
- `_execucao/scripts/NN_<notebook>.py`: versão `.py` de cada notebook, gerada pelo
  script mestre. Serve para depurar.

Recomenda-se incluir `_execucao/` no `.gitignore`.

---

## 6. Como o script mestre funciona

Os notebooks foram escritos para o **Google Colab**. Eles leem os arquivos de
`/content/...`, usam `!pip install` e terminam com um download via `google.colab`.
Para rodar fora do Colab **sem modificar nenhum notebook**, o `executar_tudo.py`:

1. Lê o `.ipynb` e junta as células de código num script `.py` temporário.
2. Troca `/content` pela pasta local onde estão as entradas daquela etapa.
3. Desativa as linhas `!…` e `%…` (comandos de shell e comandos mágicos do Jupyter)
   e as chamadas ao `google.colab`. Isso inclui o `!zip` e o `files.download` do fim
   do `CALCULADOR_OPCOES`.
4. Força o matplotlib no modo `Agg`, para os gráficos irem para arquivo sem abrir janelas.
5. Roda o script num processo Python separado, com a pasta do notebook como pasta de trabalho.
6. Grava a saída no terminal e no log, mede o tempo e registra se a etapa deu certo.

Entradas usadas em cada etapa:

| Etapa | `/content` passa a apontar para | Arquivos lidos |
|---|---|---|
| 1–5 | a própria pasta do modelo | `PREÇO MED DIARIO PLD  VERTICAL PERIODO 17-04-18 A 03-06-25.xlsx` |
| 6 | `1-CALCULO_VOLATILIDADES/EGARCH/` | a mesma planilha de preços do PLD |
| 7 | `2-CALCULO_OPCOES/` | as 5 planilhas `Volatilidades_*_1W1M1Y.xlsx` |
| 8 | `2-CALCULO_OPCOES/` | as 5 planilhas `Volatilidades_*_1W1M1Y.xlsx` |

Os notebooks continuam funcionando normalmente no Colab, como antes.

---

## 7. Reprodutibilidade

- **Monte Carlo (Parte 2):** é reprodutível. Usa a semente-mestra `SEED = 42`, com um
  fluxo pseudoaleatório determinístico para cada contrato, modelo e horizonte. Com as
  mesmas volatilidades de entrada, os prêmios saem idênticos.
- **HAR-RV:** reprodutível. Os resultados saem idênticos.
- **EGARCH, GJR, EGARCH-t e GJR-t:** os parâmetros estimados se repetem, mas as séries
  de volatilidade podem ter **pequenas diferenças entre execuções**. No teste, a maior
  diferença foi de cerca de 0,003 na volatilidade anualizada do EGARCH. A causa provável
  são as previsões de mais de um passo da biblioteca `arch`, que para o EGARCH são feitas
  por simulação, sem semente fixa. Essas diferenças passam para os prêmios das opções e
  podem aparecer bastante no MAPE, quando os prêmios estão perto de zero. Para
  reprodutibilidade exata, fixe a semente nessas previsões dentro dos notebooks.
- Registre as versões dos pacotes do seu ambiente com `pip freeze > requirements.txt`.

---

## 8. Problemas comuns

| Sintoma | Causa provável e solução |
|---|---|
| `ModuleNotFoundError: No module named 'arch'` (ou outro pacote) | Dependências não instaladas. Rode `python executar_tudo.py --instalar`. |
| `FileNotFoundError` com `PREÇO MED DIARIO PLD…` | A planilha de preços foi removida ou renomeada na pasta do modelo. O nome tem **dois espaços** entre `PLD` e `VERTICAL`. |
| `Saída da Parte 1 não encontrada` | Alguma das etapas 1 a 5 falhou. Veja o log dela em `_execucao/logs/`. |
| `Não foi possível converter para PDF automaticamente` | Normal sem Word ou sem `docx2pdf`. O `.docx` é gerado do mesmo jeito. |
| Erro com `.parquet` | Falta o `pyarrow`: `pip install pyarrow`. |
| Etapa 8 demorando | É esperado: cerca de 11 minutos. Acompanhe no terminal ou no log `_execucao/logs/08_CALCULADOR_OPCOES.log`. |
| Caracteres estranhos no terminal do Windows | Rode `chcp 65001` antes, ou use o Windows Terminal. Os arquivos gerados não são afetados. |

---

## 9. Ferramentas e versões utilizadas

### Ambiente em que o pipeline completo foi testado (07/12/2026)

| Ferramenta | Versão | Uso no projeto |
|---|---|---|
| Python | 3.13.18 | Linguagem de todo o projeto |
| pandas | 3.0.5 | Leitura, tratamento e gravação dos dados |
| NumPy | 2.5.3 | Cálculo numérico e geração pseudoaleatória do Monte Carlo |
| SciPy | 1.18.1 | Testes estatísticos (Diebold-Mariano, Mincer-Zarnowitz) |
| arch | 9.0.0 | Estimação dos modelos EGARCH, GJR-GARCH, EGARCH-t e GJR-GARCH-t |
| openpyxl | 3.1.5 | Leitura e gravação das planilhas `.xlsx` |
| XlsxWriter | 3.2.9 | Dashboard em Excel |
| matplotlib | 3.11.2 | Gráficos (heatmaps e dispersões) |
| seaborn | 0.13.2 | Heatmaps |
| Plotly | 7.2.0 | Dashboard interativo em HTML |
| python-docx | 1.2.0 | Relatório final em Word |
| PyArrow | 26.0.1 | Arquivo intermediário `.parquet` |
| docx2pdf | opcional | Conversão do relatório para PDF (exige Microsoft Word) |
| Sistema operacional | Linux (kernel 6.18) | Ambiente do teste. O script também foi feito para Windows e macOS. |

As versões acima são as do teste, **não são exigências mínimas**. Versões recentes
desses pacotes devem funcionar.

### Ambiente original dos notebooks

- **Google Colab** (Jupyter), com os arquivos de entrada carregados em `/content`.

### Assistente de IA

- O script mestre `executar_tudo.py` e este `README` foram feitos com o
  **Claude Opus 5.5** (Anthropic; identificador do modelo: `claude-opus-5-5`), em
  dezembro de 2026. O Claude também executou o pipeline completo para testá-lo
  e comparou os resultados com os que estavam versionados no repositório.

---

## 10. Autoria

**Autor:** Prof. Paulo Cavalcante · Versão 2026

Para a descrição metodológica completa dos modelos, dos horizontes (1W = 5,
1M = 21 e 1Y = 252 dias úteis) e das métricas, veja a documentação do projeto.
