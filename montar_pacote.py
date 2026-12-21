#!/usr/bin/env python3
# Pre-voo obrigatorio do Anti Surto: monta o pacote de conferencia
# fechado a partir de um perfil fechado e dos campos do pedido.
# O maior risco declarado do desenho e o pacote errado: conferir a
# resposta contra um trilho incompleto ou torto. O perfil preenche
# etapa, ordem, formato e exclusoes, e a execucao barra, nomeando o
# campo, se faltar campo obrigatorio. Nunca inventa campo obrigatorio.
# So biblioteca padrao do Python.
import argparse
import json
import sys

PERFIS = {
    "lista-simples": {
        "descricao": "lista com quantidade fechada, como lista de itens sem item proibido",
        "etapa_atual": "listar",
        "ordem": ["listar", "comprar", "preparar"],
        "formato_tipo": "lista",
        "obrigatorios": ["pedido", "projeto", "quantidade", "resposta"],
    },
    "levantamento-requisitos": {
        "descricao": "levantar requisitos antes de orcar e executar",
        "etapa_atual": "levantar requisitos",
        "ordem": ["levantar requisitos", "orcar", "executar"],
        "formato_tipo": "texto",
        "obrigatorios": ["pedido", "projeto", "objetivo", "resposta"],
    },
    "orcamento-conta": {
        "descricao": "orcamento e conta conferida contra a base de precos",
        "etapa_atual": "orcar",
        "ordem": ["levantar requisitos", "orcar", "executar"],
        "formato_tipo": "texto",
        "obrigatorios": ["pedido", "projeto", "base", "resposta"],
    },
    "analise-com-base": {
        "descricao": "analise sustentada numa base permitida fechada",
        "etapa_atual": "analisar",
        "ordem": ["analisar", "concluir"],
        "formato_tipo": "texto",
        "obrigatorios": ["pedido", "projeto", "base", "resposta"],
    },
}


class CampoFaltando(Exception):
    def __init__(self, campo):
        self.campo = campo
        super().__init__(f"campo obrigatorio faltando: {campo}")


def _texto(entrada, campo):
    valor = entrada.get(campo)
    return str(valor).strip() if valor is not None else ""


def _lista_texto(entrada, campo):
    valor = entrada.get(campo) or []
    if isinstance(valor, str):
        return [valor]
    return [str(x) for x in valor]


def _base(entrada):
    base = entrada.get("base")
    if isinstance(base, list) and base:
        saida = []
        for i, item in enumerate(base):
            if isinstance(item, dict):
                saida.append({"id": str(item.get("id", f"base-{i + 1}")), "texto": str(item.get("texto", ""))})
            else:
                saida.append({"id": f"base-{i + 1}", "texto": str(item)})
        return [b for b in saida if b["texto"].strip()]
    texto = _texto(entrada, "base_texto")
    if texto:
        return [{"id": "base", "texto": texto}]
    return []


def montar(entrada):
    """Monta o pacote fechado. Barra com CampoFaltando nomeando o campo."""
    if not isinstance(entrada, dict):
        raise CampoFaltando("perfil")
    nome_perfil = _texto(entrada, "perfil")
    if nome_perfil not in PERFIS:
        raise CampoFaltando("perfil")
    perfil = PERFIS[nome_perfil]

    pedido = _texto(entrada, "pedido")
    projeto = _texto(entrada, "projeto")
    objetivo = _texto(entrada, "objetivo") or pedido
    resposta = entrada.get("resposta")
    resposta = str(resposta) if resposta is not None else ""
    base = _base(entrada)
    quantidade = entrada.get("quantidade")

    valores = {
        "pedido": pedido,
        "projeto": projeto,
        "objetivo": _texto(entrada, "objetivo"),
        "resposta": resposta,
        "base": base,
        "quantidade": quantidade,
    }
    for campo in perfil["obrigatorios"]:
        valor = valores.get(campo)
        if campo == "quantidade":
            if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
                raise CampoFaltando("quantidade")
        elif campo == "base":
            if not valor:
                raise CampoFaltando("base")
        elif not str(valor or "").strip():
            raise CampoFaltando(campo)

    nao_entra = _lista_texto(entrada, "nao_entra")
    exclusoes = _lista_texto(entrada, "exclusoes")
    for item in nao_entra:
        if item not in exclusoes:
            exclusoes.append(item)

    formato = {"tipo": perfil["formato_tipo"]}
    if nome_perfil == "lista-simples":
        formato["quantidade"] = quantidade

    projetos = _lista_texto(entrada, "projetos_conhecidos")
    if projeto not in projetos:
        projetos.insert(0, projeto)

    pacote = {
        "pedido": pedido,
        "ideia": {
            "objetivo": objetivo,
            "entra": _lista_texto(entrada, "entra"),
            "nao_entra": nao_entra,
        },
        "processo": {
            "projeto_atual": projeto,
            "etapa_atual": perfil["etapa_atual"],
            "ordem": list(perfil["ordem"]),
            "decisoes": _lista_texto(entrada, "decisoes"),
            "pendentes": _lista_texto(entrada, "pendentes"),
        },
        "base_permitida": base,
        "exclusoes": exclusoes,
        "formato": formato,
        "autorizacoes": entrada.get("autorizacoes") or [],
        "assuntos_fechados": _lista_texto(entrada, "assuntos_fechados"),
        "idioma_esperado": _texto(entrada, "idioma") or "pt",
        "projetos_conhecidos": projetos,
        "resposta": resposta,
        "perfil": nome_perfil,
    }
    return pacote


def main(argv=None):
    parser = argparse.ArgumentParser(description="Monta o pacote de conferencia fechado do Anti Surto a partir de um perfil fechado.")
    parser.add_argument("entrada", help="arquivo de entrada com o perfil e os campos do pedido")
    parser.add_argument("-o", "--saida", default=None, help="arquivo de saida do pacote; sem ele, imprime na tela")
    args = parser.parse_args(argv)
    try:
        with open(args.entrada, "r", encoding="utf-8") as arq:
            entrada = json.load(arq)
        pacote = montar(entrada)
    except CampoFaltando as erro:
        print(f"PRE-VOO BARRADO: campo obrigatorio faltando: {erro.campo}", file=sys.stderr)
        return 2
    except (OSError, json.JSONDecodeError) as erro:
        print(f"PRE-VOO BARRADO: entrada ilegivel: {erro}", file=sys.stderr)
        return 2
    texto = json.dumps(pacote, ensure_ascii=False, indent=2)
    if args.saida:
        with open(args.saida, "w", encoding="utf-8") as arq:
            arq.write(texto + "\n")
        print(f"pacote montado: {args.saida}")
    else:
        print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
