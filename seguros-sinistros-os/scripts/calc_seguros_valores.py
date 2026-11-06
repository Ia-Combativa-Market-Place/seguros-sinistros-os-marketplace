#!/usr/bin/env python3
"""calc_seguros_valores.py - contas em reais do Seguros e Sinistros OS.

Contas (campo "conta" da entrada):
  conciliacao  reconhecido x creditado, honorarios contratuais e liquido aritmetico
  acordo       reclamado x oferta x contraproposta e faixa autorizada
  salvamento   reembolso de despesas de contencao ou salvamento: Lei 15.040, art. 67,
               x regime anterior (CC 771, par. un., revogado), lado a lado, sem escolher

Conta aberta, fontes e CAMPOS: context/calculo-valores.md.

USO:
    python3 calc_seguros_valores.py --entrada caso.json
    echo '{...}' | python3 calc_seguros_valores.py
    python3 calc_seguros_valores.py --versao

Saida: JSON no stdout. Exit 0 = calculado; 2 = entrada invalida (JSON de erro;
qualquer excecao nao prevista tambem sai aqui); 3 = formula aberta: falta dado, ou
duas leituras que mudam o resultado (sai com as duas contas, sem escolher).
Valor sem documento nunca vira zero.

So biblioteca padrao, Python 3.9+, sem rede.
"""

import argparse
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

VERSAO = "0.1.1"
SCRIPT = "calc_seguros_valores.py"
EXIT_OK, EXIT_ENTRADA, EXIT_FORMULA = 0, 2, 3
CENTAVO = Decimal("0.01")
CEM = Decimal(100)
ZERO = Decimal(0)
VINTE_POR_CENTO = Decimal(20)
LIMITE_MAGNITUDE = Decimal("1e13")

CONTAS = ("conciliacao", "acordo", "salvamento")
BASES = ("recebido", "reconhecido")
STATUS_LIMITE = ("pactuado", "nao_pactuado", "nao_informado")
EXCLUSOES = ("nao", "prevencao_ordinaria", "notoriamente_inadequada")

# Contrato da entrada (context/calculo-valores.md, secao 2). Cada skill declara, num bloco
# ```campos``` ligado a este script e a uma conta, os campos de _comum mais os da sua conta;
# tests/test_contrato_flags.py compara os dois lados.
CAMPOS = {
    "_comum": {
        "conta": {"tipo": "enum", "obrigatorio": "sim", "valores": "conciliacao|acordo|salvamento"},
    },
    "conciliacao": {
        "reconhecido": {"tipo": "valor", "obrigatorio": "sim", "valores": "valor reconhecido pela seguradora"},
        "reconhecido_fonte": {"tipo": "texto", "obrigatorio": "nao", "valores": "documento e pagina"},
        "creditos": {"tipo": "lista", "obrigatorio": "condicional",
                     "valores": "sem creditos documentados o recebido fica nao documentado (exit 3)"},
        "creditos[].valor": {"tipo": "valor", "obrigatorio": "sim", "valores": "-"},
        "creditos[].data": {"tipo": "data", "obrigatorio": "nao", "valores": "AAAA-MM-DD"},
        "creditos[].fonte": {"tipo": "texto", "obrigatorio": "nao", "valores": "documento e pagina"},
        "honorarios_percentual": {"tipo": "percentual", "obrigatorio": "condicional",
                                  "valores": "sem ele honorarios e liquido saem em formula (exit 3)"},
        "honorarios_base": {"tipo": "enum", "obrigatorio": "condicional", "valores": "recebido|reconhecido"},
        "honorarios_fonte": {"tipo": "texto", "obrigatorio": "nao", "valores": "contrato de honorarios e pagina"},
        "despesas": {"tipo": "lista", "obrigatorio": "nao",
                     "valores": "so despesas autorizadas e documentadas; ausente = nenhuma deduzida, com aviso"},
        "despesas[].valor": {"tipo": "valor", "obrigatorio": "sim", "valores": "-"},
        "despesas[].descricao": {"tipo": "texto", "obrigatorio": "sim", "valores": "-"},
        "despesas[].fonte": {"tipo": "texto", "obrigatorio": "nao", "valores": "documento e pagina"},
    },
    "acordo": {
        "contraproposta": {"tipo": "valor", "obrigatorio": "sim", "valores": "valor da contraproposta"},
        "oferta": {"tipo": "valor", "obrigatorio": "nao", "valores": "oferta da seguradora"},
        "oferta_fonte": {"tipo": "texto", "obrigatorio": "nao", "valores": "documento e pagina"},
        "reclamado": {"tipo": "valor", "obrigatorio": "nao", "valores": "valor reclamado"},
        "reclamado_fonte": {"tipo": "texto", "obrigatorio": "nao", "valores": "documento e pagina"},
        "faixa_minima": {"tipo": "valor", "obrigatorio": "nao", "valores": "piso autorizado pelo cliente"},
        "faixa_maxima": {"tipo": "valor", "obrigatorio": "nao", "valores": "teto autorizado pelo cliente"},
    },
    "salvamento": {
        "despesas_salvamento": {"tipo": "lista", "obrigatorio": "sim", "valores": "ao menos 1 despesa"},
        "despesas_salvamento[].valor": {"tipo": "valor", "obrigatorio": "sim", "valores": "-"},
        "despesas_salvamento[].recomendada_expressamente": {"tipo": "bool", "obrigatorio": "sim",
                                                             "valores": "true so com documento da seguradora"},
        "despesas_salvamento[].excluida": {"tipo": "enum", "obrigatorio": "nao",
                                           "valores": "nao|prevencao_ordinaria|notoriamente_inadequada"},
        "despesas_salvamento[].fonte": {"tipo": "texto", "obrigatorio": "nao", "valores": "documento e pagina"},
        "limite_pactuado_status": {"tipo": "enum", "obrigatorio": "sim",
                                   "valores": "pactuado|nao_pactuado|nao_informado"},
        "limite_pactuado": {"tipo": "valor", "obrigatorio": "condicional",
                            "valores": "obrigatorio se limite_pactuado_status = pactuado"},
        "limite_maximo_indenizacao": {"tipo": "valor", "obrigatorio": "condicional",
                                      "valores": "obrigatorio se limite_pactuado_status = nao_pactuado"},
    },
}

LEI = "context/lei-15040-2024.md"
FONTE = {
    "aritmetica": "aritmetica sobre os valores informados; cada valor com o documento indicado na entrada",
    "art85": "Lei 15.040, art. 85: regulacao e oferta nao reconhecem a obrigacao de pagar (" + LEI + ":492)",
    "art87p6": "Lei 15.040, art. 87, par. 6: valor apurado apresentado de forma fundamentada (" + LEI + ":520)",
    "honorarios": "contrato de honorarios (documento do caso indicado em honorarios_fonte)",
    "art67": "Lei 15.040, art. 67, caput: ate o limite pactuado, sem reduzir a garantia (" + LEI + ":414)",
    "art67p2p3": "Lei 15.040, art. 67, par. 2 e 3: prevencao ordinaria e medidas notoriamente inadequadas "
                 "fora do reembolso (" + LEI + ":418-420)",
    "art67p4": "Lei 15.040, art. 67, par. 4: sem limite diverso pactuado, 20% do limite maximo de "
               "indenizacao aplicavel (" + LEI + ":422)",
    "art67p5": "Lei 15.040, art. 67, par. 5: medidas expressamente recomendadas, totalidade, ainda que "
               "excedam o limite pactuado (" + LEI + ":424)",
    "cc771": "CC 771, par. un. (revogado pela Lei 15.040): ate o limite fixado no contrato "
             "(context/cc-2002-original.md:308)",
    "circ621": "Circ. Susep 621/2021, art. 39, I: ate os limites maximos de indenizacao; vigencia nao "
               "certificada (L4) (context/circular-susep-621-2021.md:336-339)",
}


class EntradaInvalida(Exception):
    def __init__(self, erros):
        super().__init__("; ".join(erros))
        self.erros = erros


def build_parser():
    p = argparse.ArgumentParser(
        prog=SCRIPT,
        description="Contas em reais do Seguros e Sinistros OS: conciliacao, acordo e salvamento. "
                    "Saida JSON; exit 0 calculado, 2 entrada invalida, 3 formula aberta.")
    p.add_argument("--entrada", metavar="ARQUIVO", help="JSON de entrada; sem ele, le a entrada padrao")
    p.add_argument("--versao", action="store_true", help="imprime a versao e sai")
    return p


# ---------------------------------------------------------------- valores

RE_INTEIRO = re.compile(r"^\d+$")
RE_MILHAR = re.compile(r"^\d{1,3}(\.\d{3})+$")
RE_MILHAR_DEC = re.compile(r"^\d{1,3}(\.\d{3})+,\d{1,2}$")
RE_DEC = re.compile(r"^\d+,\d{1,2}$")
RE_PCT = re.compile(r"^\d{1,3}(,\d{1,4})?\s*%?$")
FORMAS = "use 50000, 50.000, 50.000,00 ou 50000,00 (com ou sem R$)"


def q(valor):
    return valor.quantize(CENTAVO, rounding=ROUND_HALF_UP)


def brl(valor):
    sinal = "-" if valor < 0 else ""
    inteiro, dec = f"{abs(q(valor)):.2f}".split(".")
    grupos = []
    while len(inteiro) > 3:
        grupos.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    grupos.insert(0, inteiro)
    return f"{sinal}R$ {'.'.join(grupos)},{dec}"


def num(valor):
    return {"valor": f"{q(valor):.2f}", "formatado": brl(valor)}


def ler_valor(nome, bruto, erros):
    if isinstance(bruto, bool) or bruto is None:
        erros.append(f"{nome}: valor ausente ou invalido; {FORMAS}")
        return None
    if isinstance(bruto, int):
        texto = str(bruto)
    elif isinstance(bruto, float):
        erros.append(f"{nome}: numero JSON com casas decimais e ambiguo; informe como texto, {FORMAS}")
        return None
    elif isinstance(bruto, str):
        texto = bruto.strip()
        if texto.upper().startswith("R$"):
            texto = texto[2:].strip()
    else:
        erros.append(f"{nome}: tipo nao aceito; {FORMAS}")
        return None
    if RE_INTEIRO.match(texto):
        limpo = texto
    elif RE_MILHAR.match(texto):
        limpo = texto.replace(".", "")
    elif RE_MILHAR_DEC.match(texto):
        limpo = texto.replace(".", "").replace(",", ".")
    elif RE_DEC.match(texto):
        limpo = texto.replace(",", ".")
    else:
        erros.append(f"{nome}: formato ambiguo ou nao aceito ({bruto!r}); nao normalizo por adivinhacao; "
                     f"{FORMAS}. Recusados: sufixo k/mil/milhoes, notacao exponencial, sinal, ponto decimal")
        return None
    try:
        valor = Decimal(limpo)
    except InvalidOperation:
        erros.append(f"{nome}: valor invalido ({bruto!r}); {FORMAS}")
        return None
    if valor >= LIMITE_MAGNITUDE:
        erros.append(f"{nome}: valor fora da faixa aceita ({bruto!r})")
        return None
    return q(valor)


def ler_percentual(nome, bruto, erros):
    if isinstance(bruto, bool):
        erros.append(f"{nome}: percentual invalido")
        return None
    texto = str(bruto).strip() if isinstance(bruto, (int, str)) else None
    if texto is None or not RE_PCT.match(texto):
        erros.append(f"{nome}: percentual invalido ({bruto!r}); use 10, 10% ou 10,5")
        return None
    valor = Decimal(texto.replace("%", "").strip().replace(",", "."))
    if valor > CEM:
        erros.append(f"{nome}: percentual acima de 100 ({bruto!r})")
        return None
    return valor


def ler_enum(nome, bruto, opcoes, erros, padrao=None):
    if bruto is None:
        return padrao
    if bruto not in opcoes:
        erros.append(f"{nome}: valor {bruto!r} fora de {'|'.join(opcoes)}")
        return None
    return bruto


def ler_lista(nome, bruto, erros):
    if bruto is None:
        return None
    if not isinstance(bruto, list):
        erros.append(f"{nome}: deve ser lista")
        return None
    for i, item in enumerate(bruto):
        if not isinstance(item, dict):
            erros.append(f"{nome}[{i}]: deve ser objeto")
    return bruto


def texto_opcional(dados, chave):
    v = dados.get(chave)
    return v.strip() if isinstance(v, str) and v.strip() else None


def campos_desconhecidos(dados, conta, erros):
    aceitos = set(CAMPOS["_comum"]) | {k for k in CAMPOS[conta] if "[]" not in k}
    for chave in dados:
        if chave not in aceitos:
            erros.append(f"campo desconhecido para conta = {conta}: {chave}")
    for lista in [k for k in CAMPOS[conta] if CAMPOS[conta][k]["tipo"] == "lista"]:
        sub = {k.split("[].", 1)[1] for k in CAMPOS[conta] if k.startswith(lista + "[].")}
        for i, item in enumerate(dados.get(lista) or []):
            if isinstance(item, dict):
                for chave in item:
                    if chave not in sub:
                        erros.append(f"campo desconhecido: {lista}[{i}].{chave}")


def passo(memoria, nome, operacao, resultado, regra, fonte):
    memoria.append({"passo": nome, "operacao": operacao, "resultado": brl(resultado) if isinstance(
        resultado, Decimal) else resultado, "regra": regra, "fonte": fonte})


# ---------------------------------------------------------------- conciliacao

def conta_conciliacao(dados):
    erros = []
    campos_desconhecidos(dados, "conciliacao", erros)
    reconhecido = ler_valor("reconhecido", dados.get("reconhecido"), erros)
    creditos_brutos = ler_lista("creditos", dados.get("creditos"), erros)
    despesas_brutas = ler_lista("despesas", dados.get("despesas"), erros)
    pct = None
    if dados.get("honorarios_percentual") is not None:
        pct = ler_percentual("honorarios_percentual", dados.get("honorarios_percentual"), erros)
    base = ler_enum("honorarios_base", dados.get("honorarios_base"), BASES, erros)
    if dados.get("honorarios_percentual") is not None and dados.get("honorarios_base") is None:
        erros.append("honorarios_base: obrigatoria com honorarios_percentual (recebido|reconhecido)")
    creditos, despesas = [], []
    for i, c in enumerate(creditos_brutos or []):
        if isinstance(c, dict):
            v = ler_valor(f"creditos[{i}].valor", c.get("valor"), erros)
            creditos.append((v, c.get("data"), texto_opcional(c, "fonte")))
    for i, d in enumerate(despesas_brutas or []):
        if isinstance(d, dict):
            v = ler_valor(f"despesas[{i}].valor", d.get("valor"), erros)
            if not texto_opcional(d, "descricao"):
                erros.append(f"despesas[{i}].descricao: obrigatoria")
            despesas.append((v, texto_opcional(d, "descricao"), texto_opcional(d, "fonte")))
    if erros:
        raise EntradaInvalida(erros)

    memoria, avisos, nao_calculado, contraprovas = [], [], [], []
    resultado = {"reconhecido": num(reconhecido)}
    fonte_rec = texto_opcional(dados, "reconhecido_fonte") or "documento nao indicado [VERIFICAR]"
    passo(memoria, "reconhecido", "valor informado", reconhecido, "valor do documento", fonte_rec)

    recebido = None
    if creditos:
        recebido = q(sum((v for v, _, _ in creditos), ZERO))
        ops = " + ".join(brl(v) for v, _, _ in creditos)
        fontes = "; ".join(f or "documento nao indicado [VERIFICAR]" for _, _, f in creditos)
        passo(memoria, "recebido", ops, recebido, "soma dos creditos documentados", fontes)
        resultado["recebido"] = num(recebido)
        dif = q(reconhecido - recebido)
        passo(memoria, "diferenca", f"{brl(reconhecido)} - {brl(recebido)}", dif,
              "reconhecido menos recebido", FONTE["aritmetica"])
        resultado["diferenca"] = num(dif)
        resultado["divergencia_aberta"] = dif != ZERO
        contraprovas.append(f"{brl(recebido)} + {brl(dif)} = {brl(recebido + dif)}")
        if dif > ZERO:
            avisos.append("Creditado abaixo do reconhecido: a divergencia nao tem explicacao no calculo; "
                          "quitacao integral nao sai com divergencia aberta (" + FONTE["art87p6"] + ").")
        elif dif < ZERO:
            avisos.append("Creditado acima do reconhecido: conferir se ha outro titulo para o excedente.")
    else:
        nao_calculado.append({"item": "recebido, diferenca e liquido",
                              "motivo": "nenhum credito documentado: o recebido fica nao documentado, nunca R$ 0",
                              "formula": "diferenca = reconhecido - soma dos creditos documentados [VERIFICAR]"})

    honorarios = None
    if pct is None:
        nao_calculado.append({"item": "honorarios e liquido",
                              "motivo": "percentual dos honorarios nao informado",
                              "formula": "honorarios = percentual contratual x base contratual [VERIFICAR]"})
    else:
        valor_base = recebido if base == "recebido" else reconhecido
        if valor_base is None:
            nao_calculado.append({"item": "honorarios",
                                  "motivo": "base = recebido, mas o recebido nao esta documentado",
                                  "formula": f"honorarios = {pct}% x recebido [VERIFICAR]"})
        else:
            honorarios = q(valor_base * pct / CEM)
            passo(memoria, "honorarios", f"{pct}% x {brl(valor_base)} ({base})", honorarios,
                  "percentual contratual sobre a base contratual",
                  texto_opcional(dados, "honorarios_fonte") or FONTE["honorarios"] + " [VERIFICAR]")
            resultado["honorarios"] = num(honorarios)

    total_despesas = None
    if despesas_brutas is None:
        avisos.append("Nenhuma despesa informada: nenhuma foi deduzida. Isso nao prova que nao houve despesa.")
    else:
        total_despesas = q(sum((v for v, _, _ in despesas), ZERO))
        ops = " + ".join(f"{brl(v)} ({d})" for v, d, _ in despesas) or "nenhuma"
        passo(memoria, "despesas autorizadas", ops, total_despesas, "soma das despesas autorizadas e documentadas",
              "; ".join(f or "documento nao indicado [VERIFICAR]" for _, _, f in despesas) or "-")
        resultado["despesas"] = num(total_despesas)

    if recebido is not None and honorarios is not None:
        deduzir = total_despesas if total_despesas is not None else ZERO
        liquido = q(recebido - honorarios - deduzir)
        op = f"{brl(recebido)} - {brl(honorarios)}"
        if total_despesas is not None:
            op += f" - {brl(total_despesas)}"
        passo(memoria, "liquido aritmetico", op, liquido,
              "recebido menos honorarios" + (" e despesas informadas" if total_despesas is not None
                                              else " (despesas nao informadas, nao deduzidas)"),
              FONTE["aritmetica"])
        resultado["liquido_aritmetico"] = num(liquido)
        contraprovas.append(f"{brl(honorarios)} + {brl(liquido)}"
                            + (f" + {brl(total_despesas)}" if total_despesas is not None else "")
                            + f" = {brl(honorarios + liquido + deduzir)}")
        avisos.append("Liquido aritmetico nao e quitacao nem prova de repasse.")

    formula = None
    if nao_calculado:
        formula = " | ".join(f"{n['item']}: {n['formula']}" for n in nao_calculado)
    return resultado, memoria, contraprovas, nao_calculado, avisos, formula, bool(nao_calculado)


# ---------------------------------------------------------------- acordo

def conta_acordo(dados):
    erros = []
    campos_desconhecidos(dados, "acordo", erros)
    p = ler_valor("contraproposta", dados.get("contraproposta"), erros)
    o = ler_valor("oferta", dados.get("oferta"), erros) if dados.get("oferta") is not None else None
    r = ler_valor("reclamado", dados.get("reclamado"), erros) if dados.get("reclamado") is not None else None
    fmin = ler_valor("faixa_minima", dados.get("faixa_minima"), erros) if dados.get(
        "faixa_minima") is not None else None
    fmax = ler_valor("faixa_maxima", dados.get("faixa_maxima"), erros) if dados.get(
        "faixa_maxima") is not None else None
    if fmin is not None and fmax is not None and fmin > fmax:
        erros.append("faixa_minima maior que faixa_maxima")
    if erros:
        raise EntradaInvalida(erros)

    memoria, avisos, nao_calculado, contraprovas = [], [], [], []
    resultado = {"contraproposta": num(p)}
    if o is not None:
        d = q(p - o)
        passo(memoria, "sobre a oferta", f"{brl(p)} - {brl(o)}", d, "contraproposta menos oferta",
              FONTE["aritmetica"] + "; " + FONTE["art85"])
        resultado["acima_da_oferta"] = num(d)
        if d < ZERO:
            avisos.append("Contraproposta abaixo da oferta da seguradora.")
    else:
        nao_calculado.append({"item": "contraproposta x oferta", "motivo": "oferta nao informada",
                              "formula": "contraproposta - oferta [VERIFICAR]"})
    if r is not None:
        d = q(r - p)
        passo(memoria, "abaixo do reclamado", f"{brl(r)} - {brl(p)}", d, "reclamado menos contraproposta",
              FONTE["aritmetica"])
        resultado["abaixo_do_reclamado"] = num(d)
        if d < ZERO:
            avisos.append("Contraproposta acima do valor reclamado.")
    else:
        nao_calculado.append({"item": "reclamado x contraproposta", "motivo": "reclamado nao informado",
                              "formula": "reclamado - contraproposta [VERIFICAR]"})
    if o is not None and r is not None:
        total = q(r - o)
        passo(memoria, "reclamado x oferta", f"{brl(r)} - {brl(o)}", total, "reclamado menos oferta",
              FONTE["aritmetica"])
        resultado["reclamado_menos_oferta"] = num(total)
        contraprovas.append(f"{brl(o)} + {brl(p - o)} + {brl(r - p)} = {brl(o + (p - o) + (r - p))}")
    if fmin is not None or fmax is not None:
        dentro = (fmin is None or p >= fmin) and (fmax is None or p <= fmax)
        faixa = f"{brl(fmin) if fmin is not None else '-'} a {brl(fmax) if fmax is not None else '-'}"
        passo(memoria, "faixa autorizada", f"{brl(p)} em {faixa}", "dentro" if dentro else "fora",
              "parametro interno do cliente; nao vai a minuta", "faixa informada pelo advogado")
        resultado["dentro_da_faixa"] = dentro
        if not dentro:
            avisos.append("Contraproposta fora da faixa autorizada: exige nova decisao do cliente.")
    comparou = any(k in resultado for k in ("acima_da_oferta", "abaixo_do_reclamado", "dentro_da_faixa"))
    formula = None
    if not comparou:
        formula = "contraproposta - oferta; reclamado - contraproposta [VERIFICAR: nada a comparar]"
    avisos.append("Oferta da seguradora nao e reconhecimento de cobertura (" + FONTE["art85"] + ").")
    return resultado, memoria, contraprovas, nao_calculado, avisos, formula, not comparou


# ---------------------------------------------------------------- salvamento

def conta_salvamento(dados):
    erros = []
    campos_desconhecidos(dados, "salvamento", erros)
    brutas = ler_lista("despesas_salvamento", dados.get("despesas_salvamento"), erros)
    if not brutas:
        erros.append("despesas_salvamento: obrigatoria, ao menos 1 despesa")
    status = ler_enum("limite_pactuado_status", dados.get("limite_pactuado_status"), STATUS_LIMITE, erros)
    if dados.get("limite_pactuado_status") is None:
        erros.append("limite_pactuado_status: obrigatoria (pactuado|nao_pactuado|nao_informado)")
    limite = None
    if status == "pactuado":
        limite = ler_valor("limite_pactuado", dados.get("limite_pactuado"), erros)
    elif dados.get("limite_pactuado") is not None:
        erros.append("limite_pactuado: so com limite_pactuado_status = pactuado")
    lmi = None
    if dados.get("limite_maximo_indenizacao") is not None:
        lmi = ler_valor("limite_maximo_indenizacao", dados.get("limite_maximo_indenizacao"), erros)
    despesas = []
    for i, d in enumerate(brutas or []):
        if not isinstance(d, dict):
            continue
        v = ler_valor(f"despesas_salvamento[{i}].valor", d.get("valor"), erros)
        rec = d.get("recomendada_expressamente")
        if not isinstance(rec, bool):
            erros.append(f"despesas_salvamento[{i}].recomendada_expressamente: obrigatoria, true ou false")
        exc = ler_enum(f"despesas_salvamento[{i}].excluida", d.get("excluida"), EXCLUSOES, erros, "nao")
        if rec is True and exc not in (None, "nao"):
            erros.append(f"despesas_salvamento[{i}]: recomendada expressamente e excluida ao mesmo tempo; "
                         "a classificacao e do advogado")
        despesas.append((v, rec, exc, texto_opcional(d, "fonte")))
    if erros:
        raise EntradaInvalida(erros)

    memoria, avisos, nao_calculado, contraprovas = [], [], [], []
    rec_total = q(sum((v for v, r, e, _ in despesas if r is True and e == "nao"), ZERO))
    dem_total = q(sum((v for v, r, e, _ in despesas if r is False and e == "nao"), ZERO))
    exc_total = q(sum((v for v, _, e, _ in despesas if e != "nao"), ZERO))
    todas = q(rec_total + dem_total)
    passo(memoria, "recomendadas expressamente", "soma", rec_total, "despesas com recomendacao expressa",
          "; ".join(f or "documento nao indicado [VERIFICAR]" for v, r, e, f in despesas if r and e == "nao") or "-")
    passo(memoria, "demais despesas", "soma", dem_total, "despesas sem recomendacao expressa", FONTE["aritmetica"])
    if exc_total:
        passo(memoria, "fora do reembolso", "soma", exc_total, "prevencao ordinaria ou notoriamente inadequada",
              FONTE["art67p2p3"])
    resultado = {"recomendadas": num(rec_total), "demais": num(dem_total), "excluidas": num(exc_total)}

    # Hipotese Lei 15.040
    lei = {"hipotese": "Lei 15.040", "reembolso": None, "leituras": None}
    teto, fonte_teto = None, None
    if status == "pactuado":
        teto, fonte_teto = limite, FONTE["art67"]
    elif status == "nao_pactuado":
        if lmi is not None:
            teto = q(lmi * VINTE_POR_CENTO / CEM)
            fonte_teto = FONTE["art67p4"]
            passo(memoria, "limite supletivo (Lei 15.040)", f"20% x {brl(lmi)}", teto,
                  "sem limite diverso pactuado", FONTE["art67p4"])
    if dem_total == ZERO:
        lei["reembolso"] = num(rec_total)
        passo(memoria, "reembolso (Lei 15.040)", f"{brl(rec_total)} (so recomendadas)", rec_total,
              "totalidade das recomendadas, ainda que excedam o limite", FONTE["art67p5"])
    elif teto is None:
        lei["formula"] = ("reembolso = recomendadas (totalidade, par. 5) + min(demais, limite pactuado "
                          "ou 20% do limite maximo de indenizacao, par. 4) [VERIFICAR: limite]")
        nao_calculado.append({"item": "reembolso na hipotese Lei 15.040",
                              "motivo": "limite pactuado nao informado ou limite maximo de indenizacao ausente",
                              "formula": lei["formula"]})
    elif rec_total == ZERO:
        valor = min(dem_total, teto)
        lei["reembolso"] = num(valor)
        passo(memoria, "reembolso (Lei 15.040)", f"min({brl(dem_total)}, {brl(teto)})", valor,
              "ate o limite", fonte_teto)
    else:
        a = q(rec_total + min(dem_total, teto))
        b = q(rec_total + min(dem_total, max(teto - rec_total, ZERO)))
        passo(memoria, "reembolso (Lei 15.040), leitura A", f"{brl(rec_total)} + min({brl(dem_total)}, {brl(teto)})",
              a, "recomendadas fora do limite das demais", FONTE["art67p5"] + "; " + fonte_teto)
        if a == b:
            lei["reembolso"] = num(a)
        else:
            passo(memoria, "reembolso (Lei 15.040), leitura B",
                  f"{brl(rec_total)} + min({brl(dem_total)}, max({brl(teto)} - {brl(rec_total)}, 0))", b,
                  "recomendadas consomem o limite das demais", FONTE["art67p5"] + "; " + fonte_teto)
            lei["leituras"] = {"A_recomendadas_fora_do_limite": num(a), "B_recomendadas_consomem_limite": num(b)}
            nao_calculado.append({"item": "reembolso na hipotese Lei 15.040",
                                  "motivo": "a lei nao diz se as recomendadas consomem o limite das demais; "
                                            "duas leituras mudam o resultado",
                                  "formula": f"leitura A {brl(a)} ou leitura B {brl(b)} [VERIFICAR]"})

    # Hipotese regime anterior
    ant = {"hipotese": "regime anterior", "reembolso": None, "circ_621_L4": None}
    if status == "pactuado":
        valor = min(todas, limite)
        ant["reembolso"] = num(valor)
        passo(memoria, "reembolso (regime anterior)", f"min({brl(todas)}, {brl(limite)})", valor,
              "ate o limite fixado no contrato; sem excecao para recomendadas", FONTE["cc771"])
    else:
        ant["formula"] = "reembolso = min(despesas, limite fixado no contrato) [VERIFICAR: limite nao pactuado ou nao informado]"
        nao_calculado.append({"item": "reembolso na hipotese regime anterior",
                              "motivo": "CC 771 par. un. limita ao fixado no contrato; sem regra supletiva no corpus",
                              "formula": ant["formula"]})
    if lmi is not None:
        valor = min(todas, lmi)
        ant["circ_621_L4"] = num(valor)
        passo(memoria, "Circ. 621 (regime anterior, L4)", f"min({brl(todas)}, {brl(lmi)})", valor,
              "ate os limites maximos de indenizacao; vigencia nao certificada", FONTE["circ621"])
    resultado["lei_15040"] = lei
    resultado["regime_anterior"] = ant

    divergem = False
    if lei["reembolso"] is not None and ant["reembolso"] is not None and lei["reembolso"] != ant["reembolso"]:
        divergem = True
        nao_calculado.append({"item": "regime", "motivo": "as hipoteses de regime dao valores diferentes; "
                                                          "o script nao escolhe o regime",
                              "formula": f"Lei 15.040 {lei['reembolso']['formatado']} | regime anterior "
                                         f"{ant['reembolso']['formatado']} [VERIFICAR]"})
    avisos.append("Reembolso e hipotese por regime, nao promessa de pagamento; o regime nao foi escolhido.")
    avisos.append("A obrigacao subsiste ainda que o prejuizo nao supere a franquia (Lei 15.040, art. 67, par. 1, "
                  + LEI + ":416).")
    formula = " | ".join(f"{n['item']}: {n['formula']}" for n in nao_calculado) or None
    return resultado, memoria, contraprovas, nao_calculado, avisos, formula, bool(nao_calculado) or divergem


# ---------------------------------------------------------------- execucao

def saida(obj, codigo):
    sys.stdout.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
    return codigo


def calcular(dados):
    if not isinstance(dados, dict):
        raise EntradaInvalida(["a entrada deve ser um objeto JSON"])
    conta = dados.get("conta")
    if conta not in CONTAS:
        raise EntradaInvalida([f"conta: obrigatoria, uma de {'|'.join(CONTAS)}"])
    resto = {k: v for k, v in dados.items() if k != "conta"}
    func = {"conciliacao": conta_conciliacao, "acordo": conta_acordo, "salvamento": conta_salvamento}[conta]
    resultado, memoria, contraprovas, nao_calculado, avisos, formula, aberta = func(resto)
    obj = {"script": SCRIPT, "versao": VERSAO, "conta": conta, "parametros_usados": dados,
           "resultado": resultado, "memoria": memoria, "contraprovas": contraprovas,
           "nao_calculado": nao_calculado, "formula_aberta": formula, "avisos": avisos,
           "status": "formula_aberta" if aberta else "calculado"}
    return obj, EXIT_FORMULA if aberta else EXIT_OK


def main(argv=None):
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as e:
        if e.code == 0:
            raise
        return saida({"script": SCRIPT, "versao": VERSAO, "erro": "argumentos invalidos"}, EXIT_ENTRADA)
    if args.versao:
        return saida({"script": SCRIPT, "versao": VERSAO}, EXIT_OK)
    try:
        if args.entrada:
            with open(args.entrada, encoding="utf-8") as fh:
                bruto = fh.read()
        else:
            if sys.stdin.isatty():
                raise EntradaInvalida(["sem entrada: use --entrada <arquivo.json> ou a entrada padrao"])
            bruto = sys.stdin.read()
        try:
            dados = json.loads(bruto)
        except json.JSONDecodeError as e:
            raise EntradaInvalida([f"JSON invalido: {e}"])
        obj, codigo = calcular(dados)
        return saida(obj, codigo)
    except EntradaInvalida as e:
        return saida({"script": SCRIPT, "versao": VERSAO, "erro": "entrada invalida", "erros": e.erros}, EXIT_ENTRADA)
    except Exception as e:  # noqa: BLE001 - contrato: toda excecao nao prevista sai como exit 2
        return saida({"script": SCRIPT, "versao": VERSAO, "erro": "falha nao prevista", "detalhe": repr(e)},
                     EXIT_ENTRADA)


if __name__ == "__main__":
    sys.exit(main())
