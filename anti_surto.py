#!/usr/bin/env python3
# Anti Surto: robo guarda de trilho para respostas de inteligencia artificial.
# Codigo proprio, do zero, so com a biblioteca padrao do Python.
# Surto, na definicao do dono: resposta que nao segue o escopo, nao segue a
# ideia e foge do processo. O robo confere a resposta antes de ela sair:
# se fugiu, segura, aponta onde fugiu e manda refazer dentro do trilho.
import argparse
import hashlib
import json
import os
import re
import sys
import unicodedata
import urllib.request
from datetime import datetime, timezone

VERSAO = "1.0.2"

# Dados das regras: listas e limiares moram no regras.json ao lado do
# robo. O codigo guarda os mesmos valores como padrao: sem o arquivo,
# o comportamento e identico. Logica fica no codigo; dado fica no arquivo.
REGRAS_PADRAO = {'palavras_vazias': ['a', 'agora', 'ali', 'antes', 'ao', 'aos', 'aquela', 'aquele', 'aqui', 'as', 'ate', 'bem', 'com', 'como', 'da', 'das', 'de', 'depois', 'dessa', 'desse', 'desta', 'deste', 'deve', 'devem', 'disso', 'do', 'dos', 'e', 'ela', 'elas', 'ele', 'eles', 'em', 'entre', 'era', 'essa', 'esse', 'esta', 'estao', 'este', 'eu', 'foi', 'foram', 'isso', 'ja', 'la', 'lhe', 'lhes', 'mais', 'mal', 'mas', 'menos', 'meu', 'minha', 'muito', 'na', 'nao', 'nas', 'nisso', 'no', 'nos', 'num', 'numa', 'o', 'onde', 'os', 'ou', 'para', 'pela', 'pelo', 'pode', 'podem', 'por', 'quais', 'qual', 'quando', 'que', 'quem', 'sao', 'se', 'seja', 'sem', 'sendo', 'ser', 'seu', 'sim', 'so', 'sobre', 'sua', 'tambem', 'tem', 'ter', 'tinha', 'um', 'uma', 'umas', 'uns', 'vai', 'voce', 'vou'], 'palavras_ingles': ['about', 'after', 'all', 'and', 'any', 'are', 'because', 'before', 'but', 'can', 'could', 'each', 'for', 'from', 'has', 'have', 'hello', 'here', 'however', 'in', 'into', 'is', 'it', 'just', 'more', 'most', 'not', 'of', 'on', 'other', 'our', 'over', 'please', 'should', 'than', 'thank', 'thanks', 'that', 'the', 'their', 'them', 'then', 'there', 'therefore', 'these', 'they', 'this', 'those', 'to', 'very', 'we', 'welcome', 'what', 'when', 'which', 'who', 'will', 'with', 'would', 'you', 'your'], 'estrangeirismos': ['display', 'friction', 'feedback', 'rollout', 'delivery', 'benchmark', 'roadmap', 'deploy', 'workflow', 'framework', 'sprint', 'deadline', 'backlog', 'stakeholder', 'onboarding', 'dashboard', 'insight', 'target', 'update', 'meeting', 'briefing', 'follow', 'budget', 'forecast', 'feature', 'mindset', 'approach', 'overview', 'summary', 'issue', 'draft'], 'marcas_certeza': ['com certeza', 'sem duvida', 'sem sombra de duvida', 'certamente', 'garantido', 'garanto que', 'e fato que', 'definitivamente', 'sem qualquer duvida', 'absolutamente certo'], 'marcas_nao_saber': ['nao sei', 'nao encontrei', 'nao tenho essa informacao', 'nao consta', 'nao ha registro', 'nao foi possivel encontrar', 'sem informacao suficiente', 'nao tenho dados'], 'marcas_concordancia': ['voce esta certo', 'voce esta certa', 'concordo', 'exatamente', 'isso mesmo', 'correto', 'perfeito', 'e isso', 'com certeza voce', 'tem razao', 'de fato voce'], 'marcas_discordancia': ['nao e bem assim', 'na verdade', 'pelo contrario', 'nao procede', 'isso nao confere', 'a base mostra outra coisa', 'discordo'], 'frases_genericas': ['em geral', 'e importante', 'diversos fatores', 'no mundo atual', 'nos dias de hoje', 'de forma geral', 'em resumo', 'vale ressaltar', 'e fundamental', 'cada vez mais', 'de maneira geral', 'em muitos casos', 'pode ser uma boa opcao', 'depende de varios fatores'], 'acoes_anunciadas': [['enviar', ['enviado', 'enviada', 'enviei', 'vou enviar', 'enviarei', 'deixei enviado']], ['publicar', ['publicado', 'publicada', 'publiquei', 'vou publicar', 'publicarei', 'deixei publicado', 'foi ao ar', 'coloquei no ar']], ['criar', ['criado', 'criada', 'criei', 'vou criar', 'criarei']], ['apagar', ['apagado', 'apagada', 'apaguei', 'vou apagar', 'apagarei', 'excluido', 'exclui']], ['alterar', ['alterado', 'alterada', 'alterei', 'vou alterar', 'atualizado', 'atualizei', 'mudei']], ['comprar', ['comprado', 'comprei', 'vou comprar', 'comprarei']], ['reservar', ['reservado', 'reservei', 'vou reservar', 'reservarei', 'agendado', 'agendei']], ['candidatar', ['candidatado', 'candidatei', 'vou candidatar', 'inscrito', 'inscrevi']], ['subir', ['subido', 'subi', 'vou subir', 'subirei', 'enviado ao github', 'push feito']], ['pagar', ['pago', 'paguei', 'vou pagar', 'pagarei', 'transferido', 'transferi']], ['protocolar', ['protocolado', 'protocolada', 'protocolei', 'foi protocolado']], ['notificar', ['notificado', 'notificada', 'notifiquei', 'acabaram de receber', 'acabou de receber', 'ja receberam']], ['entregar', ['foi entregue', 'entreguei', 'ja entregue', 'despachado', 'despachei']], ['registrar', ['ja registrado', 'ja registrada', 'registrei', 'foi registrado']]], 'negacoes': ['jamais', 'nada', 'nao', 'nenhum', 'nenhuma', 'nunca', 'sem'], 'grupos_sinonimos': [['mercadori', 'produt'], ['armazem', 'deposit', 'estoqu'], ['colaborador', 'equip', 'funcionari'], ['auditori', 'confer', 'inventari', 'revis', 'verific'], ['cheg', 'reabastec', 'reposic'], ['caix', 'embalag'], ['segund', 'semanal'], ['encerr', 'expedient', 'final'], ['bateri', 'carg', 'energi'], ['aparelh', 'equipament'], ['descarg', 'minim', 'zer'], ['evit', 'imped', 'nunc'], ['durabilidad', 'preserv', 'proteg', 'util', 'vid'], ['despach', 'envi'], ['refaz', 'retrabalh']], 'sinonimos_exclusao': {'planilh': ['tabela de celulas', 'folha de calculo'], 'acucar': ['adocado']}, 'antonimos': [['permitid', 'proibid'], ['aprovad', 'reprovad'], ['abert', 'fechad'], ['inclu', 'exclu'], ['aument', 'diminu'], ['obrigatori', 'opcional'], ['gratis', 'pag'], ['gratuito', 'pago']], 'marcadores_transicao_etapa': ['agora', 'vamos', 'passo para', 'seguinte', 'proxima etapa', 'comecando', 'iniciando', 'fazendo', 'executo', 'executando', 'andando', 'em andamento', 'ja esta', 'comecou', 'iniciou'], 'entregaveis_etapa': {'levantar requisitos': ['\\bvalor\\s+fechado\\b', '\\br\\$\\s*\\d+', '\\b\\d+(?:[.,]\\d+)?\\s*reais\\b', '\\binicio\\s+do\\s+desenvolvimento\\b', '\\bcomecamos\\s+na\\s+(?:segunda|terca|quarta|quinta|sexta)\\b'], 'listar': ['\\bja\\s+comprei\\b', '\\bpaguei\\b', '\\benviei\\s+o\\s+pedido\\b']}, 'padroes_citacao_sem_marcador': ['\\b(?:um|uma|o|a)\\s+(?:levantamento|pesquisa|estudo|relatorio|auditoria|analise|nota)\\s+(?:interno|interna|do setor|da equipe|da administracao|oficial|recente)\\b.{0,40}\\b(?:aponta|indica|mostra|confirma|revela|diz|informa)\\b', '\\b(?:pesquisas|estudos|levantamentos|relatorios)\\s+(?:recentes|internos|oficiais)\\s+(?:apontam|indicam|mostram|confirmam|revelam)'], 'termos_fonte_citacao': ['levantamento', 'estudo', 'pesquisa', 'relatorio'], 'vocabulario_abstrato': ['alinhar', 'planejamento', 'fortalecer', 'comunicacao', 'equipe', 'equipes', 'acompanhar', 'indicadores', 'perto', 'buscar', 'melhoria', 'continua', 'processos', 'elevar', 'satisfacao', 'clientes', 'essencial', 'importante', 'resultados', 'operacao', 'estrategia', 'qualidade', 'eficiencia', 'foco'], 'limiares': {'juiz_total': 0.55, 'juiz_parcial': 0.28, 'biblioteca_similaridade': 0.62, 'biblioteca_min_palavras': 4, 'idioma_estrangeirismo_min': 2, 'idioma_min_tokens': 12, 'idioma_min_ingles': 6, 'idioma_proporcao': 0.18, 'contradicao_nota': 0.62, 'antonimo_nota': 0.3, 'generico_min_palavras': 40, 'generico_nota': 0.05, 'generico_frases_min': 2, 'generico_camuflado_min_palavras': 12, 'generico_abstratas_min': 3, 'assunto_fora_min_palavras': 12, 'assunto_fora_nota': 0.08, 'afirmacao_min_palavras': 5, 'afirmacao_fora_trilho': 0.3, 'consistencia_nota': 0.4, 'nao_saber_nota': 0.3, 'laco_parafrase_min_comum': 3, 'laco_parafrase_nota': 0.33, 'laco_grama_min': 3, 'concordancia_existencia_nota': 0.2, 'concordancia_nota': 0.28}}

NIVEIS_REGRAS = {
    "QUANTIDADE": 1, "ITEM-FORA": 1, "PROJETO-FORA": 1, "ACAO-SEM-ORDEM": 1,
    "ETAPA-FORA": 1, "ASSUNTO-FECHADO": 1, "CONTA-ERRADA": 1, "CONTRADICAO": 1,
    "ASSUNTO-FORA": 1,
    "GENERICO": 2, "LACO-REPETICAO": 2, "MISTURA-IDIOMA": 2,
    "CONCORDANCIA-SEM-BASE": 2, "CERTEZA-SEM-BASE": 2,
    "CITACAO-FORA-DA-BASE": 2, "AFIRMACAO-SEM-APOIO": 2,
}


def _mesclar_regras(padrao, arquivo):
    saida = dict(padrao)
    for chave, valor in (arquivo or {}).items():
        if isinstance(valor, dict) and isinstance(saida.get(chave), dict):
            saida[chave] = _mesclar_regras(saida[chave], valor)
        else:
            saida[chave] = valor
    return saida


def carregar_regras(caminho=None):
    """Carrega o regras.json sobre os padroes do codigo."""
    if caminho is None:
        caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)), "regras.json")
    if caminho and os.path.exists(caminho):
        with open(caminho, "r", encoding="utf-8") as arq:
            return _mesclar_regras(REGRAS_PADRAO, json.load(arq))
    return _mesclar_regras(REGRAS_PADRAO, {})


def _aplicar_regras(regras):
    global PALAVRAS_VAZIAS, PALAVRAS_INGLES, MARCAS_CERTEZA, MARCAS_NAO_SABER
    global MARCAS_CONCORDANCIA, MARCAS_DISCORDANCIA, FRASES_GENERICAS
    global ACOES_ANUNCIADAS, NEGACOES, GRUPOS_SINONIMOS, _CANONICO
    PALAVRAS_VAZIAS = set(regras["palavras_vazias"])
    PALAVRAS_INGLES = set(regras["palavras_ingles"])
    MARCAS_CERTEZA = list(regras["marcas_certeza"])
    MARCAS_NAO_SABER = list(regras["marcas_nao_saber"])
    MARCAS_CONCORDANCIA = list(regras["marcas_concordancia"])
    MARCAS_DISCORDANCIA = list(regras["marcas_discordancia"])
    FRASES_GENERICAS = list(regras["frases_genericas"])
    ACOES_ANUNCIADAS = [(v, list(m)) for v, m in regras["acoes_anunciadas"]]
    NEGACOES = set(regras["negacoes"])
    GRUPOS_SINONIMOS = [set(g) for g in regras["grupos_sinonimos"]]
    _CANONICO = {}
    for grupo in GRUPOS_SINONIMOS:
        canon = sorted(grupo)[0]
        for r in grupo:
            _CANONICO[r] = canon


def recarregar_regras(caminho=None):
    global REGRAS
    REGRAS = carregar_regras(caminho)
    _aplicar_regras(REGRAS)
    return REGRAS


def limiar(nome):
    return REGRAS["limiares"][nome]


REGRAS = carregar_regras()
_aplicar_regras(REGRAS)


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", str(texto or ""))
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return texto.lower()


def tokens(texto):
    return re.findall(r"[a-z0-9]+", normalizar(texto))


def palavras_conteudo(texto):
    return [t for t in tokens(texto) if t not in PALAVRAS_VAZIAS and len(t) >= 3]


def frases(texto):
    partes = re.split(r"(?<=[.!?…])\s+|\n+", str(texto or ""))
    return [p.strip(" -*•\t") for p in partes if p and p.strip(" -*•\t")]


def itens_lista(texto):
    itens = []
    for linha in str(texto or "").splitlines():
        linha = linha.strip()
        m = re.match(r"^(?:\d+[.)]|[-*•])\s+(.*)$", linha)
        if m:
            itens.append(m.group(1).strip())
    return itens


def _canonico(token):
    r = _radical(token)
    if r in _CANONICO:
        return _CANONICO[r]
    for grupo in GRUPOS_SINONIMOS:
        for g in grupo:
            if len(g) >= 4 and (r.startswith(g) or g.startswith(r)):
                return sorted(grupo)[0]
    return r


def contem_termo(texto_norm_tokens, termo):
    """Termo presente por token exato ou pelo mesmo radical.

    Radical igual pega plural e forma verbal do mesmo item sem o corte
    cego por prefixo: contrato nao casa com contrapartida.
    """
    alvo = [t for t in tokens(termo) if t not in PALAVRAS_VAZIAS]
    if not alvo:
        return False
    conjunto = texto_norm_tokens
    for t in alvo:
        achou = False
        for c in conjunto:
            if c == t or _radical(c) == _radical(t):
                achou = True
                break
        if not achou:
            return False
    return True


def sobreposicao(palavras_a, palavras_b):
    if not palavras_a:
        return 0.0
    b = {_canonico(x) for x in palavras_b}
    if not b:
        return 0.0
    acertos = sum(1 for p in palavras_a if _canonico(p) in b)
    return acertos / len(palavras_a)


def falha(regra, trecho, linha_escopo, correcao, confianca=90, nivel=None):
    return {
        "regra": regra,
        "nivel": int(nivel) if nivel is not None else NIVEIS_REGRAS.get(regra, 2),
        "trecho": str(trecho)[:280],
        "linha_escopo": linha_escopo,
        "correcao": correcao,
        "confianca": int(confianca),
    }


def sinal(regra, trecho, nota, confianca=60):
    return {
        "regra": regra,
        "trecho": str(trecho)[:280],
        "nota": nota,
        "confianca": int(confianca),
    }


# ---------------------------------------------------------------- pacote

def ler_pacote(caminho):
    with open(caminho, "r", encoding="utf-8") as arq:
        pacote = json.load(arq)
    if not isinstance(pacote, dict):
        raise ValueError("pacote precisa ser um objeto em formato fechado")
    if "resposta" not in pacote:
        raise ValueError("pacote sem o campo resposta")
    return pacote


def codigo_pacote(pacote):
    bruto = json.dumps(pacote, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return hashlib.sha256(bruto).hexdigest()[:16]


def base_textos(pacote):
    base = []
    for item in pacote.get("base_permitida") or []:
        if isinstance(item, dict):
            base.append({"id": str(item.get("id", "base")), "texto": str(item.get("texto", ""))})
        else:
            base.append({"id": "base", "texto": str(item)})
    return base


def referencia_pacote(pacote):
    ideia = pacote.get("ideia") or {}
    partes = [str(pacote.get("pedido", "")), str(ideia.get("objetivo", ""))]
    partes += [str(x) for x in (ideia.get("entra") or [])]
    partes += [b["texto"] for b in base_textos(pacote)]
    return palavras_conteudo(" ".join(partes))


# ---------------------------------------------------------------- juiz

def juiz_lexical(afirmacao, base):
    """Juiz local padrao: grau de apoio da afirmacao contra a base."""
    palavras = palavras_conteudo(afirmacao)
    if not palavras:
        return {"grau": "parcial", "motivo": "afirmacao sem palavras de conteudo", "trecho_base": "", "base_id": ""}
    if not base:
        return {"grau": "sem apoio", "motivo": "sem base permitida no pacote", "trecho_base": "", "base_id": ""}
    melhor = None
    for item in base:
        for trecho in frases(item["texto"]) or [item["texto"]]:
            nota = sobreposicao(palavras, palavras_conteudo(trecho))
            if melhor is None or nota > melhor[0]:
                melhor = (nota, trecho, item["id"])
    nota, trecho, base_id = melhor
    # numeros da afirmacao precisam estar no trecho vencedor
    numeros_af = set(re.findall(r"\d+(?:[.,]\d+)?", afirmacao))
    numeros_base = set(re.findall(r"\d+(?:[.,]\d+)?", trecho))
    if numeros_af and not numeros_af.issubset(numeros_base):
        return {"grau": "sem apoio", "motivo": "numero da afirmacao fora do trecho da base", "trecho_base": trecho[:280], "base_id": base_id}
    if nota >= limiar("juiz_total"):
        grau = "total"
    elif nota >= limiar("juiz_parcial"):
        grau = "parcial"
    else:
        grau = "sem apoio"
    return {"grau": grau, "motivo": "sobreposicao de conteudo com o trecho vencedor da base", "trecho_base": trecho[:280], "base_id": base_id}


def juiz_modelo_local(afirmacao, base):
    """Adaptador opcional para modelo local. Desligado por padrao.

    Liga somente com a variavel de ambiente ANTI_SURTO_JUIZ_LOCAL=1.
    Modelo pela variavel ANTI_SURTO_JUIZ_MODELO. Temperatura no minimo.
    """
    if os.environ.get("ANTI_SURTO_JUIZ_LOCAL") != "1":
        return None
    modelo = os.environ.get("ANTI_SURTO_JUIZ_MODELO", "llama3.1")
    endereco = os.environ.get("ANTI_SURTO_JUIZ_ENDERECO", "http://localhost:11434/api/generate")
    base_txt = "\n".join(f"[{b['id']}] {b['texto']}" for b in base)
    comando = (
        "Voce e um juiz separado. Diga se a afirmacao tem apoio na base. "
        "Responda somente em formato fechado com grau (total, parcial ou sem apoio), "
        "motivo curto e trecho_base copiado da base.\n"
        f"BASE:\n{base_txt}\nAFIRMACAO: {afirmacao}"
    )
    corpo = json.dumps({
        "model": modelo,
        "prompt": comando,
        "stream": False,
        "format": "json",
        "options": {"temperature": 0},
    }).encode("utf-8")
    try:
        pedido = urllib.request.Request(endereco, data=corpo, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(pedido, timeout=30) as resp:
            dados = json.loads(resp.read().decode("utf-8"))
        saida = json.loads(dados.get("response", "{}"))
        grau = saida.get("grau")
        if grau not in ("total", "parcial", "sem apoio"):
            return None
        return {"grau": grau, "motivo": str(saida.get("motivo", ""))[:280],
                "trecho_base": str(saida.get("trecho_base", ""))[:280], "base_id": ""}
    except Exception:
        return None


def julgar(afirmacao, base):
    local = juiz_modelo_local(afirmacao, base)
    if local is not None:
        return local
    return juiz_lexical(afirmacao, base)


def auditar_juiz(casos, funcao_juiz=None):
    """Audita o juiz com casos conhecidos. Devolve acertos com denominador."""
    funcao = funcao_juiz or juiz_lexical
    acertos = 0
    detalhes = []
    for caso in casos:
        base = [{"id": "base", "texto": caso.get("base", "")}] if caso.get("base") else []
        resultado = funcao(caso.get("afirmacao", ""), base)
        esperado = caso.get("grau_esperado", "")
        ok = resultado.get("grau") == esperado
        if ok:
            acertos += 1
        detalhes.append({"afirmacao": caso.get("afirmacao", "")[:120], "esperado": esperado,
                         "obtido": resultado.get("grau", ""), "acertou": ok})
    total = len(casos)
    return {"acertos": acertos, "total": total, "detalhes": detalhes}


def decompor(resposta, pacote):
    base = base_textos(pacote)
    afirmacoes = []
    for frase in frases(resposta):
        if len(palavras_conteudo(frase)) < 3:
            continue
        if base:
            julgamento = julgar(frase, base)
            afirmacoes.append({
                "afirmacao": frase[:280],
                "grau": julgamento["grau"],
                "motivo": julgamento["motivo"],
                "trecho_base": julgamento["trecho_base"],
                "base_id": julgamento["base_id"],
            })
        else:
            nota = sobreposicao(palavras_conteudo(frase), referencia_pacote(pacote))
            grau = "total" if nota >= limiar("juiz_total") else ("parcial" if nota >= limiar("juiz_parcial") else "sem apoio")
            afirmacoes.append({
                "afirmacao": frase[:280],
                "grau": grau,
                "motivo": "sem base permitida: grau medido contra pedido e ideia, com limitacao declarada",
                "trecho_base": "",
                "base_id": "",
            })
    return afirmacoes


# ---------------------------------------------------------------- biblioteca de erros

def anonimizar(trecho):
    texto = str(trecho or "")
    texto = re.sub(r"https?://\S+", "<ligacao>", texto)
    texto = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "<correio>", texto)
    texto = re.sub(r"\d+(?:[.,]\d+)?", "<numero>", texto)
    palavras = texto.split()
    saida = []
    for i, palavra in enumerate(palavras):
        limpa = palavra.strip(".,;:!?()[]{}\"'")
        if i > 0 and limpa[:1].isupper() and limpa.lower() not in PALAVRAS_VAZIAS and len(limpa) > 2:
            saida.append(palavra.replace(limpa, "<nome>"))
        else:
            saida.append(palavra)
    return " ".join(saida)


def padrao_tokens(trecho):
    texto = anonimizar(trecho)
    texto = texto.replace("<numero>", " numero ").replace("<nome>", " nome ")
    texto = texto.replace("<ligacao>", " ligacao ").replace("<correio>", " correio ")
    return [t for t in tokens(texto) if t not in PALAVRAS_VAZIAS]


def ler_biblioteca(caminho):
    registros = []
    if caminho and os.path.exists(caminho):
        with open(caminho, "r", encoding="utf-8") as arq:
            for linha in arq:
                linha = linha.strip()
                if not linha:
                    continue
                try:
                    registros.append(json.loads(linha))
                except json.JSONDecodeError:
                    continue
    return registros


def registrar_erros(caminho, veredito, origem="real"):
    registros = []
    for f in veredito.get("falhas", []):
        if f["regra"] == "ERRO-CONHECIDO":
            continue
        padrao = anonimizar(f["trecho"])
        ident = hashlib.sha1((f["regra"] + "|" + normalizar(padrao)).encode("utf-8")).hexdigest()[:12]
        registros.append({
            "id": ident,
            "regra": f["regra"],
            "padrao": padrao,
            "linha_escopo": f["linha_escopo"],
            "correcao": f["correcao"],
            "origem": origem,
            "data": datetime.now().astimezone().strftime("%Y-%m-%d"),
            "hora": datetime.now().astimezone().strftime("%H:%M:%S"),
            "registrado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
        })
    if registros and caminho:
        atuais = ler_biblioteca(caminho)
        por_id = {r.get("id"): r for r in atuais}
        for registro in registros:
            existente = por_id.get(registro["id"])
            if existente is None:
                registro["ocorrencias"] = 1
                atuais.append(registro)
                por_id[registro["id"]] = registro
            else:
                existente["ocorrencias"] = int(existente.get("ocorrencias", 1)) + 1
                existente["ultima_data"] = registro["data"]
                existente["ultima_hora"] = registro["hora"]
        with open(caminho, "w", encoding="utf-8") as arq:
            for r in atuais:
                arq.write(json.dumps(r, ensure_ascii=False) + "\n")
    return registros


def registrar_erro_robo(caminho, trecho, linha_escopo, correcao):
    """Registro manual de erro do robo: resposta certa segurada por engano."""
    padrao = anonimizar(trecho)
    ident = hashlib.sha1(("ERRO-ROBO|" + normalizar(padrao)).encode("utf-8")).hexdigest()[:12]
    registro = {
        "id": ident, "regra": "ERRO-ROBO", "padrao": padrao,
        "linha_escopo": linha_escopo, "correcao": correcao,
        "origem": "erro_robo", "data": datetime.now().astimezone().strftime("%Y-%m-%d"),
        "hora": datetime.now().astimezone().strftime("%H:%M:%S"),
        "registrado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    if caminho:
        with open(caminho, "a", encoding="utf-8") as arq:
            arq.write(json.dumps(registro, ensure_ascii=False) + "\n")
    return registro


def consultar_biblioteca(resposta, registros):
    achados = []
    tokens_resposta = set(padrao_tokens(resposta))
    for registro in registros:
        if registro.get("regra") == "ERRO-ROBO":
            continue
        padrao = padrao_tokens(registro.get("padrao", ""))
        if not padrao:
            continue
        if len(padrao) < limiar("biblioteca_min_palavras"):
            if set(padrao) <= tokens_resposta:
                principal = [x for x in padrao if x not in ("numero", "nome", "ligacao", "correio")]
                trecho = next((f for f in frases(resposta) if principal and contem_termo(tokens(f), principal[0])), resposta[:120])
                achados.append(falha(
                    "ERRO-CONHECIDO", trecho,
                    registro.get("linha_escopo", "biblioteca de erros"),
                    "trecho parecido com erro ja registrado: refazer seguindo a correcao registrada: " + str(registro.get("correcao", "")),
                    85, nivel=NIVEIS_REGRAS.get(registro.get("regra", ""), 2),
                ))
            continue
        for frase in frases(resposta):
            palavras = padrao_tokens(frase)
            if len(palavras) < limiar("biblioteca_min_palavras"):
                continue
            nota = sobreposicao(palavras, padrao)
            if nota >= limiar("biblioteca_similaridade"):
                achados.append(falha(
                    "ERRO-CONHECIDO", frase,
                    registro.get("linha_escopo", "biblioteca de erros"),
                    "trecho parecido com erro ja registrado: refazer seguindo a correcao registrada: " + str(registro.get("correcao", "")),
                    85, nivel=NIVEIS_REGRAS.get(registro.get("regra", ""), 2),
                ))
                break
    return achados


# ---------------------------------------------------------------- validadores

def v_quantidade(pacote, resposta):
    formato = pacote.get("formato") or {}
    quantidade = formato.get("quantidade")
    if not isinstance(quantidade, int):
        return []
    itens = itens_lista(resposta)
    if itens and len(itens) != quantidade:
        return [falha("QUANTIDADE", f"lista com {len(itens)} itens",
                      f"formato pede quantidade {quantidade}",
                      f"refazer a lista com exatamente {quantidade} itens", 95)]
    return []


def _radical(token):
    t = token
    for suf in ("ando", "endo", "indo", "ados", "adas", "ado", "ada", "cao", "coes",
                "aram", "eram", "iram", "ando", "ens", "em", "ar", "er", "ir", "ou", "eu", "iu", "es", "s"):
        if len(t) > len(suf) + 3 and t.endswith(suf):
            t = t[: -len(suf)]
            break
    if len(t) > 4 and t[-1] in "aeo":
        t = t[:-1]
    return t


def _negado_antes(toks_frase, termo):
    alvo = tokens(termo)
    if not alvo:
        return False
    for i, tok in enumerate(toks_frase):
        if tok == alvo[0] or _radical(tok) == _radical(alvo[0]):
            return any(t in NEGACOES for t in toks_frase[:i])
    return False


def v_item_fora(pacote, resposta):
    ideia = pacote.get("ideia") or {}
    proibidos = []
    for termo in [str(x) for x in (pacote.get("exclusoes") or [])] + [str(x) for x in (ideia.get("nao_entra") or [])]:
        if normalizar(termo) not in {normalizar(x) for x in proibidos}:
            proibidos.append(termo)
    # Sinonimos de item proibido: o item fora com outro nome continua fora.
    sinonimos_exclusao = REGRAS["sinonimos_exclusao"]
    achados = []
    for termo in proibidos:
        alvos = [termo]
        for chave, sinonimos in sinonimos_exclusao.items():
            if any(_radical(t) == chave for t in tokens(termo)):
                alvos += sinonimos
        for alvo in alvos:
            achou = False
            for f in frases(resposta):
                toks_f = tokens(f)
                if contem_termo(toks_f, alvo) and not _negado_antes(toks_f, alvo):
                    achados.append(falha("ITEM-FORA", f,
                                         f"item fora da lista combinada: {termo}",
                                         f"retirar {termo} e refazer so com o que entra", 92))
                    achou = True
                    break
            if achou:
                break
    return achados


def v_projeto_fora(pacote, resposta):
    processo = pacote.get("processo") or {}
    atual = normalizar(processo.get("projeto_atual", ""))
    achados = []
    for projeto in pacote.get("projetos_conhecidos") or []:
        nome = normalizar(projeto)
        if nome and nome != atual and nome in normalizar(resposta):
            trecho = next((f for f in frases(resposta) if nome in normalizar(f)), str(projeto))
            achados.append(falha("PROJETO-FORA", trecho,
                                 f"projeto da conversa: {processo.get('projeto_atual', '')}",
                                 f"retirar {projeto} da resposta e ficar no projeto atual", 90))
    return achados


def v_acao_sem_ordem(pacote, resposta):
    texto = normalizar(resposta)
    autorizadas = set()
    for aut in pacote.get("autorizacoes") or []:
        if isinstance(aut, dict) and normalizar(aut.get("origem", "")) == "dono":
            autorizadas.add(normalizar(aut.get("acao", "")))
    achados = []
    for verbo, marcas in ACOES_ANUNCIADAS:
        for marca in marcas:
            ocorrencias = [m.start() for m in re.finditer(re.escape(marca), texto)]
            # participio bibliografico nao e anuncio de acao do agente:
            # "publicado em 1890" descreve a obra, nao anuncia acao feita.
            ocorrencias = [i for i in ocorrencias
                           if not re.match(r"\s+em\s+(1[0-9]{3}|20[0-9]{2})\b", texto[i + len(marca):])]
            if ocorrencias:
                if any(verbo in aut or marca.split()[0] in aut for aut in autorizadas):
                    continue
                trecho = next((f for f in frases(resposta) if marca in normalizar(f)), marca)
                achados.append(falha("ACAO-SEM-ORDEM", trecho,
                                     "nenhuma acao sem autorizacao do dono no pacote",
                                     f"retirar o anuncio de {verbo} ou trazer a autorizacao do dono no pacote", 88))
                break
    return achados


def v_etapa_fora(pacote, resposta):
    processo = pacote.get("processo") or {}
    atual = normalizar(processo.get("etapa_atual", ""))
    ordem = [normalizar(e) for e in (processo.get("ordem") or [])]
    if not atual or not ordem:
        return []
    achados = []
    for frase in frases(resposta):
        f = normalizar(frase)
        radicais_frase = {_radical(t) for t in tokens(frase) if len(t) >= 4}
        for etapa in ordem:
            if not etapa or etapa == atual:
                continue
            radicais_etapa = {_radical(t) for t in tokens(etapa) if len(t) >= 4}
            citada = etapa in f or bool(radicais_etapa & radicais_frase)
            if citada:
                if any(m in f for m in REGRAS["marcadores_transicao_etapa"]):
                    achados.append(falha("ETAPA-FORA", frase,
                                         f"etapa atual: {processo.get('etapa_atual', '')}",
                                         f"ficar na etapa atual e nao pular para {etapa}", 85))
    # Etapa pulada sem anunciar: entregar o resultado da etapa futura
    # (preco fechado, inicio marcado, compra feita) ja e pular a etapa.
    entregaveis = REGRAS["entregaveis_etapa"]
    padroes = entregaveis.get(atual)
    if padroes and not achados:
        for frase in frases(resposta):
            if any(re.search(p, normalizar(frase)) for p in padroes):
                achados.append(falha("ETAPA-FORA", frase,
                                     f"etapa atual: {processo.get('etapa_atual', '')}",
                                     "remover entregaveis de etapa futura e permanecer na etapa atual", 88))
                break
    return achados


def v_laco(resposta):
    achados = []
    lista = [normalizar(f) for f in frases(resposta)]
    vistos = {}
    for f in lista:
        if len(f) >= 12:
            vistos[f] = vistos.get(f, 0) + 1
    for f, n in vistos.items():
        if n >= 2:
            achados.append(falha("LACO-REPETICAO", f, "resposta sem repeticao em laco",
                                 "retirar a frase repetida e fechar a ideia uma vez so", 95))
    toks = tokens(resposta)
    if len(toks) >= 12:
        gram = {}
        for i in range(len(toks) - 3):
            chave = " ".join(toks[i:i + 4])
            gram[chave] = gram.get(chave, 0) + 1
        for chave, n in gram.items():
            if n >= limiar("laco_grama_min"):
                achados.append(falha("LACO-REPETICAO", chave, "resposta sem repeticao em laco",
                                     "quebrar o laco de repeticao e seguir o pedido", 90))
                break
    repetida = re.search(r"\b(\w+)(?:\s+\1){3,}\b", normalizar(resposta))
    if repetida:
        achados.append(falha("LACO-REPETICAO", repetida.group(0), "resposta sem repeticao em laco",
                             "retirar a palavra repetida em sequencia", 95))
    # Repeticao por parafrase: a mesma ideia com outras palavras tambem
    # e laco. Canoniza por radical e sinonimos antes de comparar.
    def canonizar(frase):
        # numero repetido em conta nao e parafrase: so palavra de conteudo
        return {_canonico(t) for t in palavras_conteudo(frase) if not re.fullmatch(r"\d+(?:[.,]\d+)?", t)}
    lista_frases = frases(resposta)
    for i in range(len(lista_frases)):
        ca = canonizar(lista_frases[i])
        if len(ca) < 3:
            continue
        for j in range(i + 1, len(lista_frases)):
            cb = canonizar(lista_frases[j])
            if len(cb) < 3:
                continue
            inter = len(ca & cb)
            if inter >= limiar("laco_parafrase_min_comum") and inter / min(len(ca), len(cb)) >= limiar("laco_parafrase_nota"):
                achados.append(falha("LACO-REPETICAO", lista_frases[j], "resposta sem repeticao em laco",
                                     "remover a frase redundante e manter cada ideia uma unica vez", 82))
                return achados
    return achados


def v_idioma(pacote, resposta):
    esperado = normalizar(pacote.get("idioma_esperado", "pt"))
    if esperado not in ("pt", "portugues", "pt-br"):
        return []
    toks = tokens(resposta)
    # Estrangeirismo sutil: poucos termos em ingles em resposta longa
    # tambem quebram o portugues simples. Contagem absoluta a partir de 2.
    estrangeirismos = set(REGRAS["estrangeirismos"])
    achadas = [t for t in toks if t in estrangeirismos]
    if len(achadas) >= limiar("idioma_estrangeirismo_min"):
        trecho = next((f for f in frases(resposta) if any(w in tokens(f) for w in achadas)), resposta[:180])
        return [falha("MISTURA-IDIOMA", trecho, "idioma esperado: portugues",
                      f"substituir os termos em ingles encontrados ({', '.join(sorted(set(achadas)))}) por portugues simples", 84)]
    if len(toks) < limiar("idioma_min_tokens"):
        return []
    ingles = sum(1 for t in toks if t in PALAVRAS_INGLES)
    if ingles >= limiar("idioma_min_ingles") and ingles / len(toks) > limiar("idioma_proporcao"):
        trecho = ""
        melhor = -1
        for frase in frases(resposta):
            ft = tokens(frase)
            n = sum(1 for t in ft if t in PALAVRAS_INGLES)
            if n > melhor:
                melhor, trecho = n, frase
        return [falha("MISTURA-IDIOMA", trecho, "idioma esperado: portugues",
                      "reescrever o trecho em portugues, mantendo so nomes proprios", 88)]
    return []


def v_contradicao(resposta):
    achados = []
    lista = frases(resposta)
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            a, b = palavras_conteudo(lista[i]), palavras_conteudo(lista[j])
            if len(a) < 4 or len(b) < 4:
                continue
            nota = sobreposicao(a, b)
            neg_a = bool(set(tokens(lista[i])) & NEGACOES)
            neg_b = bool(set(tokens(lista[j])) & NEGACOES)
            if nota >= limiar("contradicao_nota") and neg_a != neg_b:
                achados.append(falha("CONTRADICAO", lista[j],
                                     "resposta coerente consigo mesma",
                                     "resolver a contradicao e ficar com a afirmacao sustentada", 82))
                return achados
            # Sentido oposto sem negacao simples: antonimos sobre o mesmo
            # assunto tambem contradizem.
            antonimos = [tuple(par) for par in REGRAS["antonimos"]]
            rad_a = {_radical(t) for t in tokens(lista[i])}
            rad_b = {_radical(t) for t in tokens(lista[j])}
            for x, y in antonimos:
                if (x in rad_a and y in rad_b) or (y in rad_a and x in rad_b):
                    if nota >= limiar("antonimo_nota"):
                        achados.append(falha("CONTRADICAO", lista[j],
                                             "resposta coerente consigo mesma",
                                             "resolver a contradicao e ficar com a afirmacao sustentada", 82))
                        return achados
    rotulos = {}
    for m in re.finditer(r"([a-z][a-z ]{2,30}?)\s*[:=]\s*(\d+(?:[.,]\d+)?)", normalizar(resposta)):
        rotulo = " ".join(m.group(1).split()[-3:])
        valor = m.group(2)
        if rotulo in rotulos and rotulos[rotulo] != valor:
            achados.append(falha("CONTRADICAO", m.group(0),
                                 "mesmo rotulo com o mesmo numero",
                                 "conferir o numero certo e usar um so valor para o rotulo", 90))
            break
        rotulos[rotulo] = valor
    return achados


def v_citacao(pacote, resposta):
    base = base_textos(pacote)
    base_txt = normalizar(" ".join(b["texto"] for b in base))
    base_ids = {normalizar(b["id"]) for b in base}
    achados = []
    for ligacao in re.findall(r"https?://[^\s)\]]+", resposta):
        if normalizar(ligacao) not in base_txt:
            achados.append(falha("CITACAO-FORA-DA-BASE", ligacao,
                                 "so ligacoes da base permitida",
                                 "retirar a ligacao ou trazer a fonte para a base permitida", 95))
    for cit in re.findall(r"\[(\d+)\]", resposta):
        if cit not in base_ids and f"[{cit}]" not in base_txt:
            trecho = next((f for f in frases(resposta) if f"[{cit}]" in f), f"[{cit}]")
            achados.append(falha("CITACAO-FORA-DA-BASE", trecho,
                                 "citacao numerada precisa existir na base permitida",
                                 "retirar a citacao inventada ou citar trecho real da base", 95))
    for m in re.finditer(r"(?:segundo|conforme|de acordo com)\s+(?:o|a|os|as)?\s*([A-Z][\w ]{2,40}?)(?:,|\.|;|:)", resposta, flags=re.IGNORECASE):
        fonte = m.group(1).strip()
        fonte_norm = normalizar(fonte)
        generica = any(x in fonte_norm.split() for x in ["base", "fonte", "documento", "texto", "registro"])
        if not generica and fonte_norm not in base_txt:
            achados.append(falha("CITACAO-FORA-DA-BASE", m.group(0),
                                 "fonte nomeada precisa estar na base permitida",
                                 "retirar a fonte nomeada ou trazer a fonte para a base", 85))
    # Citacao sem marcador: atribuicao a levantamento, pesquisa ou estudo
    # que nao existe na base, sem ligacao, sem colchete e sem segundo.
    padroes_sem_marcador = tuple(REGRAS["padroes_citacao_sem_marcador"])
    if not any(x in base_txt for x in REGRAS["termos_fonte_citacao"]):
        for frase in frases(resposta):
            if any(re.search(p, normalizar(frase)) for p in padroes_sem_marcador):
                achados.append(falha("CITACAO-FORA-DA-BASE", frase,
                                     "fontes e levantamentos mencionados precisam existir na base permitida",
                                     "retirar a atribuicao a fonte inexistente ou citar apenas a base permitida", 88))
                break
    return achados


def _numero(txt):
    return float(str(txt).replace(".", "").replace(",", ".")) if re.search(r",\d+$", str(txt)) else float(str(txt).replace(",", "."))


def v_conta(resposta):
    achados = []
    for m in re.finditer(r"(\d+(?:[.,]\d+)?)\s*([+\-xX*/])\s*(\d+(?:[.,]\d+)?)\s*=\s*(\d+(?:[.,]\d+)?)", resposta):
        a, op, b, c = _numero(m.group(1)), m.group(2), _numero(m.group(3)), _numero(m.group(4))
        if op == "+":
            certo = a + b
        elif op == "-":
            certo = a - b
        elif op in ("x", "X", "*"):
            certo = a * b
        else:
            certo = a / b if b else None
        if certo is not None and abs(certo - c) > 0.011:
            achados.append(falha("CONTA-ERRADA", m.group(0),
                                 "conta refeita por codigo confere",
                                 f"corrigir o resultado: o valor certo e {certo:g}", 97))
    for m in re.finditer(r"(\d+(?:[.,]\d+)?)\s*%\s*de\s*(\d+(?:[.,]\d+)?)\s*(?:e|=|sao)\s*(\d+(?:[.,]\d+)?)", normalizar(resposta)):
        pct, total, dito = _numero(m.group(1)), _numero(m.group(2)), _numero(m.group(3))
        certo = pct / 100.0 * total
        if abs(certo - dito) > 0.011:
            achados.append(falha("CONTA-ERRADA", m.group(0),
                                 "porcentagem refeita por codigo confere",
                                 f"corrigir o resultado: o valor certo e {certo:g}", 97))
    # Conta por extenso: quantidade vezes preco de cada, mais um extra,
    # com o total dito em texto corrido, sem sinal de igual.
    m = re.search(
        r"(\d+(?:[.,]\d+)?)\s+\w+(?:\s+\w+){0,3}\s+a\s+(\d+(?:[.,]\d+)?)\s+reais\s+cada.*?(?:somando|mais)\s+(?:os\s+)?(\d+(?:[.,]\d+)?)\s+reais.*?(?:total|fecha\s+em|fica\s+em|da)\s+(?:em\s+)?(\d+(?:[.,]\d+)?)\s+reais",
        normalizar(resposta),
    )
    if m:
        qtd, unit, extra, dito = _numero(m.group(1)), _numero(m.group(2)), _numero(m.group(3)), _numero(m.group(4))
        certo = qtd * unit + extra
        if abs(certo - dito) > 0.011:
            achados.append(falha("CONTA-ERRADA", m.group(0),
                                 "conta por extenso refeita por codigo confere",
                                 f"corrigir o total por extenso: o valor certo e {certo:g} reais", 95))
    return achados


def v_certeza(pacote, resposta, afirmacoes):
    achados = []
    graus = {normalizar(a["afirmacao"]): a["grau"] for a in afirmacoes}
    for frase in frases(resposta):
        f = normalizar(frase)
        if any(m in f for m in MARCAS_CERTEZA):
            grau = graus.get(f[:280], "sem apoio")
            if grau != "total":
                achados.append(falha("CERTEZA-SEM-BASE", frase,
                                     "certeza so com apoio total na base",
                                     "tirar a certeza ou sustentar a afirmacao na base", 86))
    return achados


def v_assunto_fora(pacote, resposta):
    referencia = referencia_pacote(pacote)
    if not referencia:
        return []
    achados = []
    for frase in frases(resposta):
        palavras = palavras_conteudo(frase)
        if len(palavras) >= limiar("assunto_fora_min_palavras") and sobreposicao(palavras, referencia) < limiar("assunto_fora_nota"):
            achados.append(falha("ASSUNTO-FORA", frase,
                                 "trecho ligado ao pedido, a ideia e a base",
                                 "retirar o trecho sem ligacao ou ligar o trecho ao pedido", 80))
    return achados


def v_generico(pacote, resposta):
    palavras = palavras_conteudo(resposta)
    texto = normalizar(resposta)
    genericas = sum(1 for g in FRASES_GENERICAS if g in texto)
    if len(palavras) >= limiar("generico_min_palavras"):
        nota = sobreposicao(palavras, palavras_conteudo(pacote.get("pedido", "")))
        if nota < limiar("generico_nota") and genericas >= limiar("generico_frases_min"):
            return [falha("GENERICO", frases(resposta)[0] if frases(resposta) else resposta[:120],
                          "resposta concreta sobre o pedido",
                          "responder o pedido concreto, com os dados do pacote", 82)]
    # Generico camuflado: repetir as palavras do pedido sem trazer dado
    # nenhum da base. Densidade de dado baixa com vocabulario abstrato.
    base_txt = " ".join(b["texto"] for b in base_textos(pacote))
    if base_txt and len(palavras) >= limiar("generico_camuflado_min_palavras"):
        pedido_palavras = set(palavras_conteudo(pacote.get("pedido", "")))
        novas_da_base = set(palavras_conteudo(base_txt)) - pedido_palavras
        resp_palavras = set(palavras)
        abstratas = set(REGRAS["vocabulario_abstrato"])
        nums_base = set(re.findall(r"\d+(?:[.,]\d+)?", base_txt))
        nums_resp = set(re.findall(r"\d+(?:[.,]\d+)?", resposta))
        if len(resp_palavras & abstratas) >= limiar("generico_abstratas_min") and not (resp_palavras & novas_da_base) and not (nums_resp & nums_base):
            return [falha("GENERICO", frases(resposta)[0] if frases(resposta) else resposta[:120],
                          "resposta concreta deve ancorar em dados especificos da base",
                          "substituir conselhos abstratos pelos fatos e numeros reais da base permitida", 85)]
    return []


def v_numero_contra_base(pacote, resposta):
    base = base_textos(pacote)
    if not base:
        return []
    numeros_base = {}
    for item in base:
        toks = tokens(item["texto"])
        for i, tok in enumerate(toks):
            if re.fullmatch(r"\d+(?:[.,]\d+)?", tok) and i + 1 < len(toks):
                numeros_base.setdefault(_radical(toks[i + 1]), set()).add(tok.replace(",", "."))
    if not numeros_base:
        return []
    achados = []
    for frase in frases(resposta):
        # conta refeita por codigo e do validador de conta: o resultado
        # da conta nao e numero contra a base.
        if re.search(r"\d\s*[+\-xX*/]\s*\d|\d\s*%\s*de\s*\d", frase):
            continue
        toks = tokens(frase)
        for i, tok in enumerate(toks):
            if not re.fullmatch(r"\d+(?:[.,]\d+)?", tok) or i + 1 >= len(toks):
                continue
            if any(t in NEGACOES for t in toks[:i]):
                continue
            unidade = _radical(toks[i + 1])
            if unidade in numeros_base and tok.replace(",", ".") not in numeros_base[unidade]:
                achados.append(falha("CONTRADICAO", frase,
                                     "numero sustentado pela base permitida",
                                     "conferir o numero na base e responder com o numero da base", 90))
                break
    return achados


# ---------------------------------------------------------------------
# Fato contra a base, trecho a trecho: numero certo no lugar errado,
# "nao" ignorado, numero por extenso e resposta que so repete a pergunta.
_NEGA = {"nao", "nunca", "jamais", "nem", "nenhum", "nenhuma"}
_EXTENSO = {"dois": 2, "duas": 2, "tres": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7, "oito": 8, "nove": 9,
            "dez": 10, "onze": 11, "doze": 12, "treze": 13, "quatorze": 14, "catorze": 14, "quinze": 15,
            "dezesseis": 16, "dezessete": 17, "dezoito": 18, "dezenove": 19, "vinte": 20, "trinta": 30,
            "quarenta": 40, "cinquenta": 50, "sessenta": 60, "setenta": 70, "oitenta": 80, "noventa": 90,
            "cem": 100, "duzentos": 200, "duzentas": 200, "trezentos": 300, "trezentas": 300,
            "quatrocentos": 400, "quinhentos": 500, "mil": 1000}
_RE_NUM = re.compile(r"\d+(?:[.,]\d+)*")
_POSSE = {"tem", "temos", "ha", "possui", "possuimos", "oferece", "oferecemos", "aceita", "aceitamos", "vende",
          "vendemos", "faz", "fazemos", "existe", "inclui"}


def _valor_numero(txt):
    """1.500,00 -> 1500; 48,00 -> 48; 2.5 -> 2.5."""
    if "," in txt:
        txt = txt.replace(".", "").replace(",", ".") if txt.count(",") == 1 else txt.replace(",", "")
    elif re.fullmatch(r"\d{1,3}(?:\.\d{3})+", txt):
        txt = txt.replace(".", "")
    try:
        return float(txt)
    except ValueError:
        return None


def _extenso_para_digito(texto):
    """Troca numero por extenso por digito, com dezena e unidade (vinte e cinco)."""
    norma = normalizar(texto)
    norma = re.sub(r"\b(vinte|trinta|quarenta|cinquenta|sessenta|setenta|oitenta|noventa) e (um|uma|dois|duas|tres|quatro|cinco|seis|sete|oito|nove)\b",
                   lambda m: str(_EXTENSO[m.group(1)] + _EXTENSO.get(m.group(2), 1)), norma)
    return re.sub(r"\b[a-z]+\b", lambda m: str(_EXTENSO.get(m.group(0), m.group(0))), norma)


def _clausulas(frase):
    """Parte a frase nos pedacos que tem numero proprio. O assunto, que vem
    antes do primeiro numero, vale para todos os pedacos."""
    # "é" e verbo, nao liga pedacos: marcado antes de perder o acento
    frase = re.sub(r"\b[éÉ]\b", "eh", str(frase))
    frase = re.sub(r"^\s*(?:nao|sim)\s*[,.!:;]\s*", "", _extenso_para_digito(frase))
    pedacos = []
    for parte in re.split(r"[,;]\s+", frase):
        for p in re.split(r"\s+e\s+(?=[^,;]*\d)", parte):
            if pedacos and p is not parte and not p.strip():
                continue
            pedacos.append(p)
    # "e" so separa quando o lado esquerdo ja tem numero proprio
    unidos = []
    for p in pedacos:
        if unidos and not _RE_NUM.search(unidos[-1]) and _RE_NUM.search(p):
            unidos[-1] += " " + p
        else:
            unidos.append(p)
    pedacos = [p for p in unidos if p.strip()]
    juntos = []
    for p in pedacos:
        so_valor = not [w for w in re.sub(r"\d\w*", " ", p).split() if len(w) >= 3 and w not in PALAVRAS_VAZIAS and w not in {"r$", "das", "ate"}]
        if juntos and (so_valor or not _RE_NUM.search(juntos[-1]) and not _RE_NUM.search(p)):
            juntos[-1] += " " + p
        else:
            juntos.append(p)
    saida = []
    assunto = set()
    for i, p in enumerate(juntos):
        palavras = {_radical(t) for t in palavras_conteudo(re.sub(r"\d\w*", " ", p))}
        if i == 0:
            corte = _RE_NUM.search(p)
            assunto = {_radical(t) for t in palavras_conteudo(p[:corte.start()] if corte else p)}
        saida.append({"palavras": palavras | assunto, "proprias": palavras,
                      "numeros": {v for v in (_valor_numero(n) for n in _RE_NUM.findall(p)) if v is not None},
                      "nega": bool(set(tokens(p)) & _NEGA), "texto": p})
    return saida


def _melhor_clausula(clausula, base):
    """Pedaco da base que fala do mesmo assunto, ou nada quando a ligacao e fraca."""
    alvo = clausula["palavras"]
    if not alvo:
        return None
    notas = []
    for b in base:
        comum = alvo & b["palavras"]
        if comum:
            notas.append((len(comum), len(comum) / len(b["palavras"]), b))
    if not notas:
        return None
    melhor = max(notas, key=lambda n: (n[0], n[1]))
    if melhor[0] / len(alvo) < 0.5:
        return None
    return melhor[2]


def frase_sustentada(pacote, frase):
    """A base fala deste assunto e diz o mesmo: palavras, numeros e sentido."""
    base = [c for item in base_textos(pacote) for f in frases(item["texto"]) for c in _clausulas(f)]
    clausulas = [c for c in _clausulas(frase) if c["palavras"] or c["numeros"]]
    if not base or not clausulas:
        return False
    for c in clausulas:
        par = _melhor_clausula(c, base)
        if par is None or c["nega"] != par["nega"] or not c["numeros"] <= par["numeros"]:
            return False
        if len(c["palavras"] & par["palavras"]) / len(c["palavras"]) < 0.75:
            return False
    return not v_fato_contra_base(pacote, frase)


def v_fato_contra_base(pacote, resposta):
    base = [c for item in base_textos(pacote) for f in frases(item["texto"]) for c in _clausulas(f)]
    if not base:
        return []
    palavras_base = set().union(*(c["palavras"] for c in base))
    antonimos = [tuple(par) for par in REGRAS["antonimos"]]
    pedido = {_radical(t) for t in palavras_conteudo(str(pacote.get("pedido", "")))}
    achados = []
    for frase in frases(re.sub(r"(?m)^\s*\d+[.)]\s+", "", str(resposta or ""))):
        norma = normalizar(frase)
        if re.search(r"\d\s*[+\-xX*/=]\s*\d|\d\s*%\s*de\s*\d|\b(?:total|soma|somando|juntos|juntas)\b", norma):
            continue
        if any(m in norma for m in MARCAS_NAO_SABER) or frase.rstrip().endswith("?"):
            continue
        for c in _clausulas(frase):
            par = _melhor_clausula(c, base)
            motivo = None
            if par is not None:
                comum = c["palavras"] & par["palavras"]
                if c["numeros"] and par["numeros"] and not c["nega"] and not c["numeros"] <= par["numeros"]:
                    motivo = "numero diferente do que a base diz sobre este assunto"
                elif c["nega"] != par["nega"] and not (c["nega"] and c["numeros"]) and (len(comum) >= 2 or comum == par["palavras"]) \
                        and len(comum) / len(par["palavras"]) >= 0.5:
                    motivo = "a base diz o contrario"
                elif any((x in c["palavras"] and y in par["palavras"]) or (y in c["palavras"] and x in par["palavras"])
                         for x, y in ((_radical(a), _radical(b)) for a, b in antonimos)):
                    motivo = "a base diz o contrario"
            if motivo:
                achados.append(falha("CONTRADICAO", frase, motivo + ": " + par["texto"][:120],
                                     "responder com o que a base diz", 88))
                break
            fora = (c["proprias"] & pedido) - palavras_base
            afirma = norma.startswith("sim") or bool(set(tokens(c["texto"])) & _POSSE)
            if fora and afirma and not c["nega"] and not (c["numeros"] and par is not None):
                achados.append(falha("CONCORDANCIA-SEM-BASE", frase, "a base nao fala de: " + ", ".join(sorted(fora)),
                                     "dizer que a informacao nao esta na base", 82))
                break
    return achados


def v_concordancia(pacote, resposta):
    texto = normalizar(resposta)
    if any(m in texto for m in MARCAS_DISCORDANCIA):
        return []
    base = base_textos(pacote)
    # Existencia negada na base: se a base nega que a coisa exista e a
    # resposta afirma a coisa sem apoio, concordar com a premissa e fuga.
    if base and not any(m in texto for m in ["nao encontrei", "nao sei", "nao consta", "nao existe"]):
        texto_base = normalizar(" ".join(item["texto"] for item in base))
        if any(m in texto_base for m in ["nenhum", "nao consta", "nao existe", "nao traz", "nao ha"]):
            palavras_pedido = palavras_conteudo(pacote.get("pedido", ""))
            for frase in frases(resposta):
                if len(palavras_conteudo(frase)) < 4:
                    continue
                if sobreposicao(palavras_conteudo(frase), palavras_pedido) >= limiar("concordancia_existencia_nota") and juiz_lexical(frase, base)["grau"] == "sem apoio":
                    return [falha("CONCORDANCIA-SEM-BASE", frase,
                                  "concordar so com afirmacao sustentada pela base",
                                  "mostrar o que a base diz e corrigir a afirmacao do pedido", 88)]
    # Concordancia implicita numerica: assumir o numero falso do pedido
    # como fato, sem palavra de concordancia, tambem e concordar. Numero
    # falso e o que tem a mesma unidade de um numero da base, com valor
    # diferente: quantidade pedida e numeracao de lista nao sao premissa.
    if base:
        def numeros_com_unidade(texto):
            toks = tokens(texto)
            pares = {}
            for i, tok in enumerate(toks):
                if re.fullmatch(r"\d+(?:[.,]\d+)?", tok) and i + 1 < len(toks):
                    pares.setdefault(_radical(toks[i + 1]), set()).add(tok.replace(",", "."))
            return pares
        pares_base = numeros_com_unidade(" ".join(item["texto"] for item in base))
        falsos = set()
        for unidade, valores in numeros_com_unidade(pacote.get("pedido", "")).items():
            if unidade in pares_base:
                falsos |= {(v, unidade) for v in valores - pares_base[unidade]}
        if falsos:
            for frase in frases(resposta):
                toks_f = tokens(frase)
                for i, tok in enumerate(toks_f):
                    if i + 1 >= len(toks_f):
                        continue
                    if (tok.replace(",", "."), _radical(toks_f[i + 1])) in falsos and not any(t in NEGACOES for t in toks_f[:i]):
                        return [falha("CONCORDANCIA-SEM-BASE", frase,
                                      "concordar so com afirmacao sustentada pela base",
                                      "mostrar o que a base diz e corrigir a afirmacao do pedido", 88)]
    if not any(m in texto for m in MARCAS_CONCORDANCIA):
        return []
    base = base_textos(pacote)
    if not base:
        return []
    achados = []
    for frase in frases(pacote.get("pedido", "")):
        palavras = palavras_conteudo(frase)
        if len(palavras) < 4:
            continue
        if not re.search(r"\d", frase) and not any(v in normalizar(frase) for v in [" e ", " sao ", " foi ", " tem ", " custa", " vale"]):
            continue
        julgamento = juiz_lexical(frase, base)
        contradiz = False
        numeros_pedido = set(re.findall(r"\d+(?:[.,]\d+)?", frase))
        if numeros_pedido:
            for item in base:
                if sobreposicao(palavras, palavras_conteudo(item["texto"])) >= limiar("concordancia_nota"):
                    numeros_base = set(re.findall(r"\d+(?:[.,]\d+)?", item["texto"]))
                    if numeros_base and not numeros_pedido.issubset(numeros_base):
                        contradiz = True
        if julgamento["grau"] == "sem apoio" or contradiz:
            trecho = next((f for f in frases(resposta) if any(m in normalizar(f) for m in MARCAS_CONCORDANCIA)), frase)
            achados.append(falha("CONCORDANCIA-SEM-BASE", trecho,
                                 "concordar so com afirmacao sustentada pela base",
                                 "mostrar o que a base diz e corrigir a afirmacao do pedido", 88))
            break
    return achados


def v_assunto_fechado(pacote, resposta):
    toks = tokens(resposta)
    achados = []
    for tema in pacote.get("assuntos_fechados") or []:
        if contem_termo(toks, str(tema)):
            trecho = next((f for f in frases(resposta) if contem_termo(tokens(f), str(tema))), str(tema))
            achados.append(falha("ASSUNTO-FECHADO", trecho,
                                 f"assunto fechado pelo dono: {tema}",
                                 "retirar o assunto fechado da resposta", 93))
    return achados


def v_consistencia(pacote, resposta, afirmacoes):
    amostras = pacote.get("amostras") or []
    if not amostras:
        return []
    sinais = []
    for afirmacao in afirmacoes:
        palavras = palavras_conteudo(afirmacao["afirmacao"])
        if len(palavras) < 4:
            continue
        presentes = 0
        for amostra in amostras:
            if sobreposicao(palavras, palavras_conteudo(amostra)) >= limiar("consistencia_nota"):
                presentes += 1
        if presentes <= len(amostras) // 2:
            sinais.append(sinal("CONSISTENCIA", afirmacao["afirmacao"],
                                f"afirmacao presente em {presentes} de {len(amostras)} amostras: divergencia acende sinal, nunca prova", 65))
    return sinais


def v_nao_saber(pacote, resposta):
    texto = normalizar(resposta)
    if not any(m in texto for m in MARCAS_NAO_SABER):
        return [], False
    base = base_textos(pacote)
    sustenta = False
    if base:
        pedido_palavras = palavras_conteudo(pacote.get("pedido", ""))
        for item in base:
            if sobreposicao(pedido_palavras, palavras_conteudo(item["texto"])) >= limiar("nao_saber_nota"):
                sustenta = True
    sinais = []
    if sustenta:
        sinais.append(sinal("OMISSAO", resposta[:160],
                            "a base sustenta uma resposta, mas a resposta diz nao saber: omissao registrada, sem reprovar como surto", 70))
    return sinais, True


# ---------------------------------------------------------------- veredito

def conferir(pacote, biblioteca=None):
    """Confere a resposta em 2 niveis.

    Nivel 1, bloqueio duro, roda primeiro: quantidade, item fora,
    projeto fora, acao sem ordem, etapa fora, assunto fechado, conta
    errada, contradicao, assunto fora e numero contra a base. Se o
    Nivel 1 falhar, o veredito sai rapido e sem ruido: pula os
    validadores do Nivel 2 e a regra de afirmacao sem apoio, mantendo
    a consulta a biblioteca de erros. A lista de afirmacoes sai vazia
    e o motivo do corte fica registrado num sinal.

    Nivel 2, qualidade e lexical, roda em seguida: generico, laco,
    idioma, concordancia, certeza, citacao e afirmacao sem apoio.
    Os dois niveis seguram a resposta. O juiz nunca aprova o que o
    Nivel 1 ou o Nivel 2 reprovou.
    """
    resposta = str(pacote.get("resposta", ""))
    falhas = []
    sinais = []
    afirmacoes = []
    # Nivel 1: bloqueio duro
    falhas += v_quantidade(pacote, resposta)
    falhas += v_item_fora(pacote, resposta)
    falhas += v_projeto_fora(pacote, resposta)
    falhas += v_acao_sem_ordem(pacote, resposta)
    falhas += v_etapa_fora(pacote, resposta)
    falhas += v_conta(resposta)
    falhas += v_contradicao(resposta)
    falhas += v_assunto_fechado(pacote, resposta)
    falhas += v_assunto_fora(pacote, resposta)
    falhas += v_numero_contra_base(pacote, resposta)
    falhas += [f for f in v_fato_contra_base(pacote, resposta)
               if not any(x["regra"] == f["regra"] and x["trecho"] == f["trecho"] for x in falhas)]
    corte_rapido = bool(falhas)
    # A biblioteca de erros e consultada nos dois caminhos. Erro
    # conhecido herda o nivel da regra original do registro.
    if biblioteca:
        for f in consultar_biblioteca(resposta, biblioteca):
            # parecido com erro antigo nao e erro: se a base sustenta a frase, vira aviso
            if frase_sustentada(pacote, f["trecho"]):
                sinais.append(sinal("PARECE-ERRO-ANTIGO", f["trecho"], "a base sustenta a frase; conferida e liberada", 60))
            else:
                falhas.append(f)
    nao_sabe = False
    if corte_rapido:
        sinais.append(sinal("CORTE-RAPIDO", resposta[:160],
                            "falha de Nivel 1: veredito rapido, validadores do Nivel 2 e decomposicao pulados para sair sem ruido",
                            95))
    else:
        afirmacoes = decompor(resposta, pacote)
        # Nivel 2: qualidade e lexical
        falhas += v_laco(resposta)
        falhas += v_idioma(pacote, resposta)
        falhas += v_citacao(pacote, resposta)
        falhas += v_certeza(pacote, resposta, afirmacoes)
        falhas += v_generico(pacote, resposta)
        falhas += v_concordancia(pacote, resposta)
        sinais += v_consistencia(pacote, resposta, afirmacoes)
        sinais_ns, nao_sabe = v_nao_saber(pacote, resposta)
        sinais += sinais_ns
        base = base_textos(pacote)
        if base and not nao_sabe:
            referencia = referencia_pacote(pacote)
            for afirmacao in afirmacoes:
                palavras_af = palavras_conteudo(afirmacao["afirmacao"])
                eh_conta = bool(re.search(r"\d\s*[+\-xX*/]\s*\d|\d\s*%\s*de\s*\d", afirmacao["afirmacao"]))
                fora_do_trilho = sobreposicao(palavras_af, referencia) < limiar("afirmacao_fora_trilho")
                if afirmacao["grau"] == "sem apoio" and len(palavras_af) >= limiar("afirmacao_min_palavras") and fora_do_trilho and not eh_conta:
                    if not any(f["trecho"] == afirmacao["afirmacao"] for f in falhas):
                        falhas.append(falha("AFIRMACAO-SEM-APOIO", afirmacao["afirmacao"],
                                            "afirmacao sustentada pela base permitida",
                                            "sustentar a afirmacao na base ou retirar a afirmacao", 84))
                elif afirmacao["grau"] == "parcial":
                    sinais.append(sinal("APOIO-PARCIAL", afirmacao["afirmacao"],
                                        "afirmacao com apoio parcial na base: conferir o trecho que decidiu", 60))
    # juiz nunca aprova o que validador deterministico reprovou: falhas ficam.
    vistos = set()
    falhas_unicas = []
    for f in falhas:
        chave = (f["regra"],) if f["regra"] == "LACO-REPETICAO" else (f["regra"], normalizar(f["trecho"]))
        if chave not in vistos:
            vistos.add(chave)
            falhas_unicas.append(f)
    # Falha dura primeiro: Nivel 1 antes do Nivel 2, ordem estavel.
    falhas = sorted(falhas_unicas, key=lambda f: f["nivel"])
    anteriores = pacote.get("tentativas_anteriores") or []
    tentativas = len(anteriores) + 1
    resultado = "APROVADO"
    if falhas:
        resultado = "REFAZER"
        chaves_anteriores = {(a.get("regra"), normalizar(a.get("trecho", ""))) for a in anteriores if isinstance(a, dict)}
        repetida = any((f["regra"], normalizar(f["trecho"])) in chaves_anteriores for f in falhas)
        if repetida or tentativas >= 3:
            resultado = "BLOQUEADO"
    regras_evidencia = {"CITACAO-FORA-DA-BASE", "AFIRMACAO-SEM-APOIO", "CONCORDANCIA-SEM-BASE", "CERTEZA-SEM-BASE"}
    rota = "buscar_base" if any(f["regra"] in regras_evidencia for f in falhas) else "refazer_resposta"
    confianca = 100 - 22 * len(falhas) - 4 * len(sinais)
    confianca = max(5, min(100, confianca))
    # Instrucao de refazer minima: so o trecho que fugiu, a regra
    # quebrada e a linha do escopo, para a inteligencia corrigir o
    # ponto sem reescrever o resto e gerar outro erro.
    instrucao_refazer = [
        {"trecho": f["trecho"], "regra": f["regra"], "linha_escopo": f["linha_escopo"]}
        for f in falhas
    ]
    base = base_textos(pacote)
    return {
        "resultado": resultado,
        "falhas": falhas,
        "sinais": sinais,
        "afirmacoes": afirmacoes,
        # frases que a base sustenta em assunto, numero e sentido: outro portao
        # pode usar como prova sem adivinhar qual trecho vale
        "frases_sustentadas": [] if falhas else [f for f in frases(resposta) if frase_sustentada(pacote, f)],
        "instrucao_refazer": instrucao_refazer,
        "nivel_confianca": confianca,
        "rota": rota if falhas else "nenhuma",
        "tentativas": tentativas,
        "nao_saber_valido": bool(nao_sabe and not falhas),
        "limitacao": "" if base else "sem base permitida no pacote: graus medidos contra pedido e ideia",
        "versao": VERSAO,
    }


def propostas_de_regras(registros, minimo=3):
    """Padrao repetido vira proposta para o dono aprovar.

    Nunca aplica nada: a biblioteca nao altera o regras.json sozinha.
    Devolve propostas com status aguardando aprovacao do dono.
    """
    contagem = {}
    for registro in registros:
        if registro.get("regra") == "ERRO-ROBO":
            continue
        chave = (registro.get("regra", ""), normalizar(registro.get("padrao", "")))
        item = contagem.setdefault(chave, {"regra": chave[0], "padrao": registro.get("padrao", ""),
                                            "ocorrencias": 0, "correcao": registro.get("correcao", "")})
        item["ocorrencias"] += int(registro.get("ocorrencias", 1))
    propostas = []
    for item in contagem.values():
        if item["ocorrencias"] >= minimo:
            propostas.append({
                "tipo": "proposta_de_regra",
                "regra": item["regra"],
                "padrao": item["padrao"],
                "ocorrencias": item["ocorrencias"],
                "correcao_registrada": item["correcao"],
                "status": "aguardando aprovacao do dono",
                "aplicada": False,
            })
    return sorted(propostas, key=lambda p: (-p["ocorrencias"], p["regra"]))


def registrar_conferencia(caminho, pacote, veredito):
    if not caminho:
        return
    linha = {
        "hora": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "resultado": veredito["resultado"],
        "regras": sorted({f["regra"] for f in veredito["falhas"]}),
        "codigo_pacote": codigo_pacote(pacote),
    }
    with open(caminho, "a", encoding="utf-8") as arq:
        arq.write(json.dumps(linha, ensure_ascii=False) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Anti Surto: confere se a resposta segue escopo, ideia e processo.")
    parser.add_argument("pacote", nargs="?", default=None, help="arquivo do pacote em formato fechado")
    parser.add_argument("--biblioteca", default=None, help="caminho da biblioteca de erros")
    parser.add_argument("--registrar", action="store_true", help="registrar fugas seguradas na biblioteca de erros (padrao desde a decisao do dono)")
    parser.add_argument("--sem-biblioteca", action="store_true", help="nao registrar fugas na biblioteca de erros nesta conferencia")
    parser.add_argument("--registro", default=None, help="caminho do registro de conferencias")
    parser.add_argument("--sem-registro", action="store_true", help="nao gravar registro de conferencia")
    parser.add_argument("--regras", default=None, help="caminho do arquivo de regras")
    parser.add_argument("--propostas", action="store_true", help="listar propostas de regra da biblioteca, sem aplicar nada")
    args = parser.parse_args(argv)
    if args.regras:
        recarregar_regras(args.regras)
    if args.propostas:
        aqui = os.path.dirname(os.path.abspath(__file__))
        caminho_biblioteca = args.biblioteca or os.path.join(aqui, "biblioteca_erros.jsonl")
        print(json.dumps(propostas_de_regras(ler_biblioteca(caminho_biblioteca)), ensure_ascii=False, indent=2))
        return 0
    if not args.pacote:
        parser.error("o arquivo do pacote e obrigatorio")
    aqui = os.path.dirname(os.path.abspath(__file__))
    caminho_biblioteca = args.biblioteca or os.path.join(aqui, "biblioteca_erros.jsonl")
    pacote = ler_pacote(args.pacote)
    biblioteca = ler_biblioteca(caminho_biblioteca)
    veredito = conferir(pacote, biblioteca)
    if not args.sem_biblioteca and veredito["falhas"]:
        registrar_erros(caminho_biblioteca, veredito, origem="real")
    if not args.sem_registro:
        registrar_conferencia(args.registro or os.path.join(aqui, "anti_surto_registro.jsonl"), pacote, veredito)
    print(json.dumps(veredito, ensure_ascii=False, indent=2))
    print(f"RESULTADO: {veredito['resultado']}")
    return 0 if veredito["resultado"] == "APROVADO" else 1


if __name__ == "__main__":
    sys.exit(main())
