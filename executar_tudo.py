# -*- coding: utf-8 -*-
"""
=====================================================================
EXECUTAR_TUDO.PY — Script mestre do repositório Calc_Vol_Opc_SIPOP
=====================================================================

Roda, em sequência e na ordem correta, todos os notebooks do projeto,
e cada um grava os seus resultados na sua própria pasta:

  PARTE 1 — Volatilidades (1-CALCULO_VOLATILIDADES/<modelo>/)
     1. HAR-RV      -> Volatilidades_HAR_RV_1W1M1Y.xlsx
     2. EGARCH      -> Volatilidades_EGARCH_1W1M1Y.xlsx
     3. GJR         -> Volatilidades_GJR_1W1M1Y.xlsx
     4. EGARCH-t    -> Volatilidades_EGARCH_t_1W1M1Y.xlsx
     5. GJR-t       -> Volatilidades_GJR_t_1W1M1Y.xlsx
     -> as 5 planilhas são copiadas para 2-CALCULO_OPCOES/

  PARTE 3 — Critérios de ajuste (CALC CRI AJUS EGARCH GJR/)
     6. criterios_ajuste_egarch_gjr.csv / .xlsx

  PARTE 4 — Acurácia preditiva (CALC MET ACURACIA PREDIT/)
     7. metricas_*.csv, dm_*.csv, ranking_sintetico.csv, ...

  PARTE 2 — Opções via Monte Carlo (2-CALCULO_OPCOES/RESULTADOS/)
     8. Módulos 01 a 09 (MC-A, MC-B, métricas, dashboards,
        heatmaps, correlações, Plotly e relatório final)

Os notebooks foram escritos para o Google Colab (caminhos "/content",
comandos "!pip", download via google.colab). Este script NÃO altera os
notebooks: ele converte cada um em um .py temporário, troca "/content"
pela pasta local certa, desativa os comandos exclusivos do Colab e
executa o resultado num processo Python separado, dentro da pasta do
próprio notebook.

USO
---
    python executar_tudo.py                 # roda tudo
    python executar_tudo.py --listar        # mostra as etapas
    python executar_tudo.py --apenas 1 2 8  # roda só as etapas indicadas
    python executar_tudo.py --a-partir 6    # roda da etapa 6 em diante
    python executar_tudo.py --parar-no-erro # interrompe na primeira falha
    python executar_tudo.py --instalar      # instala as dependências antes

Os registros (stdout/stderr) de cada etapa ficam em _execucao/logs/ e
os .py gerados em _execucao/scripts/ (úteis para depurar).
=====================================================================
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
DIR_EXEC = RAIZ / "_execucao"
DIR_LOGS = DIR_EXEC / "logs"
DIR_SCRIPTS = DIR_EXEC / "scripts"

P1 = RAIZ / "1-CALCULO_VOLATILIDADES"
P2 = RAIZ / "2-CALCULO_OPCOES"
P3 = RAIZ / "CALC CRI AJUS EGARCH GJR"
P4 = RAIZ / "CALC MET ACURACIA PREDIT"

DEPENDENCIAS = [
    "pandas", "numpy", "scipy", "arch", "openpyxl", "matplotlib",
    "seaborn", "plotly", "xlsxwriter", "python-docx", "pyarrow",
]

# Planilhas de volatilidade geradas na Parte 1 (pasta do modelo, arquivo)
SAIDAS_PARTE1 = [
    ("HAR-RV", "Volatilidades_HAR_RV_1W1M1Y.xlsx"),
    ("EGARCH", "Volatilidades_EGARCH_1W1M1Y.xlsx"),
    ("GJR", "Volatilidades_GJR_1W1M1Y.xlsx"),
    ("EGARCH-t", "Volatilidades_EGARCH_t_1W1M1Y.xlsx"),
    ("GJR-t", "Volatilidades_GJR_t_1W1M1Y.xlsx"),
]


def copiar_volatilidades():
    """Copia as 5 planilhas da Parte 1 para 2-CALCULO_OPCOES/."""
    for pasta, arq in SAIDAS_PARTE1:
        origem = P1 / pasta / arq
        if not origem.exists():
            raise FileNotFoundError(f"Saída da Parte 1 não encontrada: {origem}")
        shutil.copy2(origem, P2 / arq)
        print(f"   copiado: {origem.relative_to(RAIZ)} -> {(P2 / arq).relative_to(RAIZ)}")


# ---------------------------------------------------------------------
# Etapas, na ordem de dependência.
#   notebook : caminho do .ipynb
#   cwd      : pasta onde o notebook roda (onde grava as saídas)
#   content  : pasta que substitui "/content" (onde estão as entradas)
#   pos      : função opcional executada depois da etapa
# ---------------------------------------------------------------------
ETAPAS = [
    dict(nome="Parte 1 · HAR-RV",
         notebook=P1 / "HAR-RV" / "CALCULO_VOLATILIDADE_HAR_RV.ipynb",
         cwd=P1 / "HAR-RV", content=P1 / "HAR-RV"),
    dict(nome="Parte 1 · EGARCH",
         notebook=P1 / "EGARCH" / "CALCULO_VOLATILIDADE_EGARCH.ipynb",
         cwd=P1 / "EGARCH", content=P1 / "EGARCH"),
    dict(nome="Parte 1 · GJR-GARCH",
         notebook=P1 / "GJR" / "CALCULO_VOLATILIDADE_GJR.ipynb",
         cwd=P1 / "GJR", content=P1 / "GJR"),
    dict(nome="Parte 1 · EGARCH-t",
         notebook=P1 / "EGARCH-t" / "CALCULO_VOLATILIDADE_EGARCH_t.ipynb",
         cwd=P1 / "EGARCH-t", content=P1 / "EGARCH-t"),
    dict(nome="Parte 1 · GJR-GARCH-t",
         notebook=P1 / "GJR-t" / "CALCULO_VOLATILIDADE_GJR_t.ipynb",
         cwd=P1 / "GJR-t", content=P1 / "GJR-t",
         pos=copiar_volatilidades),
    dict(nome="Parte 3 · Critérios de ajuste (AIC/BIC/LL)",
         notebook=P3 / "CALCULO_CRITERIOS_AJUSTE.ipynb",
         cwd=P3, content=P1 / "EGARCH"),  # usa a planilha de preços do PLD
    dict(nome="Parte 4 · Acurácia preditiva (MSE/MAE/QLIKE/MZ/DM)",
         notebook=P4 / "CALCULO_METRICAS_ACURACIA_PREDITIVA.ipynb",
         cwd=P4, content=P2),
    dict(nome="Parte 2 · Opções Monte Carlo (módulos 01–09)",
         notebook=P2 / "CALCULADOR_OPCOES.ipynb",
         cwd=P2 / "RESULTADOS", content=P2),
]


# ---------------------------------------------------------------------
# Conversão notebook -> script
# ---------------------------------------------------------------------
_RE_COLAB = re.compile(r"^\s*(from\s+google\.colab\b|import\s+google\.colab\b|files\.download\(|drive\.mount\()")


def notebook_para_script(nb_path: Path, pasta_content: Path) -> str:
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    content = pasta_content.as_posix()
    partes = [
        "# -*- coding: utf-8 -*-",
        f"# Gerado automaticamente por executar_tudo.py a partir de: {nb_path.name}",
        "import matplotlib",
        "matplotlib.use('Agg')  # gráficos são salvos em arquivo, sem abrir janelas",
        "",
    ]
    for i, cel in enumerate(nb.get("cells", [])):
        if cel.get("cell_type") != "code":
            continue
        fonte = "".join(cel.get("source", []))
        linhas_saida = []
        continuacao = False
        for linha in fonte.splitlines():
            s = linha.lstrip()
            # comandos de shell/mágicos do Jupyter (!pip, %matplotlib, ...)
            if continuacao or s.startswith("!") or s.startswith("%"):
                indent = linha[: len(linha) - len(s)]
                linhas_saida.append(f"{indent}pass  # [desativado] {s}")
                continuacao = s.rstrip().endswith("\\")
                continue
            # recursos exclusivos do Colab
            if _RE_COLAB.match(linha):
                indent = linha[: len(linha) - len(s)]
                linhas_saida.append(f"{indent}pass  # [desativado: Colab] {s}")
                continue
            linhas_saida.append(linha.replace("/content", content))
        partes.append(f"\n# ======================= Célula {i} =======================")
        partes.append("\n".join(linhas_saida))
    return "\n".join(partes) + "\n"


# ---------------------------------------------------------------------
# Execução
# ---------------------------------------------------------------------
def rodar_etapa(n: int, etapa: dict) -> tuple[bool, float, Path]:
    nb = etapa["notebook"]
    slug = re.sub(r"[^A-Za-z0-9]+", "_", nb.stem).strip("_")
    script = DIR_SCRIPTS / f"{n:02d}_{slug}.py"
    log = DIR_LOGS / f"{n:02d}_{slug}.log"

    script.write_text(notebook_para_script(nb, etapa["content"]), encoding="utf-8")
    etapa["cwd"].mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUNBUFFERED"] = "1"

    t0 = time.time()
    with open(log, "w", encoding="utf-8") as flog:
        flog.write(f"# {etapa['nome']}\n# notebook: {nb}\n# pasta: {etapa['cwd']}\n"
                   f"# início: {datetime.now():%Y-%m-%d %H:%M:%S}\n\n")
        flog.flush()
        proc = subprocess.Popen(
            [sys.executable, str(script)], cwd=etapa["cwd"], env=env,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, encoding="utf-8", errors="replace",
        )
        for linha in proc.stdout:
            sys.stdout.write("   │ " + linha)
            flog.write(linha)
        proc.wait()
    dt = time.time() - t0
    ok = proc.returncode == 0

    if ok and etapa.get("pos"):
        try:
            etapa["pos"]()
        except Exception as e:  # noqa: BLE001
            print(f"   ✗ falha no pós-processamento: {e}")
            ok = False
    return ok, dt, log


def fmt_tempo(seg: float) -> str:
    m, s = divmod(int(round(seg)), 60)
    h, m = divmod(m, 60)
    return f"{h}h{m:02d}m{s:02d}s" if h else f"{m}m{s:02d}s"


def main():
    ap = argparse.ArgumentParser(description="Roda todos os notebooks do projeto SIPOP em sequência.")
    ap.add_argument("--listar", action="store_true", help="lista as etapas e sai")
    ap.add_argument("--apenas", type=int, nargs="+", metavar="N", help="roda só as etapas N")
    ap.add_argument("--a-partir", type=int, metavar="N", help="roda da etapa N em diante")
    ap.add_argument("--parar-no-erro", action="store_true", help="interrompe na primeira falha")
    ap.add_argument("--instalar", action="store_true", help="instala as dependências via pip antes")
    args = ap.parse_args()

    if args.listar:
        for n, e in enumerate(ETAPAS, 1):
            print(f"{n}. {e['nome']}\n     {e['notebook'].relative_to(RAIZ)}  ->  saídas em {e['cwd'].relative_to(RAIZ)}/")
        return 0

    if args.instalar:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", *DEPENDENCIAS])

    selecionadas = list(range(1, len(ETAPAS) + 1))
    if args.apenas:
        selecionadas = [n for n in args.apenas if 1 <= n <= len(ETAPAS)]
    elif args.a_partir:
        selecionadas = [n for n in selecionadas if n >= args.a_partir]

    DIR_LOGS.mkdir(parents=True, exist_ok=True)
    DIR_SCRIPTS.mkdir(parents=True, exist_ok=True)

    print("=" * 70)
    print(f"Calc_Vol_Opc_SIPOP — execução completa  ({datetime.now():%d/%m/%Y %H:%M})")
    print(f"Python: {sys.executable}")
    print("=" * 70)

    resumo = []
    t_total = time.time()
    for n in selecionadas:
        etapa = ETAPAS[n - 1]
        print(f"\n▶ [{n}/{len(ETAPAS)}] {etapa['nome']}")
        ok, dt, log = rodar_etapa(n, etapa)
        print(f"   {'✓ concluída' if ok else '✗ FALHOU'} em {fmt_tempo(dt)}  (log: {log.relative_to(RAIZ)})")
        resumo.append((n, etapa["nome"], ok, dt, etapa["cwd"]))
        if not ok and args.parar_no_erro:
            print("\nInterrompido (--parar-no-erro).")
            break

    print("\n" + "=" * 70)
    print("RESUMO")
    print("=" * 70)
    for n, nome, ok, dt, cwd in resumo:
        print(f"{'✓' if ok else '✗'} {n}. {nome:<52} {fmt_tempo(dt):>9}")
        print(f"      resultados em: {cwd.relative_to(RAIZ)}/")
    falhas = sum(1 for r in resumo if not r[2])
    print("-" * 70)
    print(f"Tempo total: {fmt_tempo(time.time() - t_total)} | "
          f"{len(resumo) - falhas} ok, {falhas} com falha")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
