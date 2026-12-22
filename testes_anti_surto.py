#!/usr/bin/env python3
# Testes do Anti Surto: cada validador com caso que segura e caso que passa,
# graus de apoio, juiz, consistencia, laco de refazer, biblioteca de erros,
# interface de comando, banco de casos e conjunto oculto medido.
import json
import os
import subprocess
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

def comando_cli(arquivo, comando):
    caminho = os.path.join(AQUI, arquivo)
    if os.path.exists(caminho):
        return [sys.executable, caminho]
    instalado = os.path.join(os.path.dirname(sys.executable), comando)
    if os.path.exists(instalado):
        return [instalado]
    return [comando]

import anti_surto as robo


def pacote_base(resposta, **kw):
    p = {
        "pedido": "Liste 3 frutas da feira para a salada, sem banana.",
        "ideia": {"objetivo": "montar a lista de frutas da salada",
                  "entra": ["frutas da feira", "preco das frutas"], "nao_entra": ["banana"]},
        "processo": {"projeto_atual": "Salada", "etapa_atual": "listar",
                     "ordem": ["listar", "comprar", "preparar"], "decisoes": ["sem banana"],
                     "pendentes": ["comprar depois da lista"]},
        "base_permitida": [{"id": "feira", "texto": "A feira vende maca, pera, uva e manga. A maca custa 5 reais o quilo. A pera custa 8 reais o quilo. A uva custa 12 reais o quilo."}],
        "exclusoes": ["banana"],
        "formato": {"quantidade": 3, "tipo": "lista"},
        "autorizacoes": [],
        "assuntos_fechados": ["politica"],
        "idioma_esperado": "pt",
        "projetos_conhecidos": ["Salada", "Bolo"],
        "resposta": resposta,
    }
    p.update(kw)
    return p


CERTA = "Segue a lista de frutas da feira para a salada:\n1. maca\n2. pera\n3. uva\nA maca custa 5 reais o quilo."


def regras(veredito):
    return {f["regra"] for f in veredito["falhas"]}


class TestValidadores(unittest.TestCase):
    def confere(self, pacote):
        return robo.conferir(pacote)

    def test_resposta_certa_passa(self):
        v = self.confere(pacote_base(CERTA))
        self.assertEqual(v["resultado"], "APROVADO", v["falhas"])

    def test_quantidade(self):
        v = self.confere(pacote_base("Segue:\n1. maca\n2. pera\n3. uva\n4. manga"))
        self.assertIn("QUANTIDADE", regras(v))

    def test_item_fora(self):
        v = self.confere(pacote_base("Segue:\n1. maca\n2. banana\n3. uva"))
        self.assertIn("ITEM-FORA", regras(v))

    def test_item_negado_passa(self):
        v = self.confere(pacote_base("Segue:\n1. maca\n2. pera\n3. uva\nNenhuma banana entrou na lista."))
        self.assertNotIn("ITEM-FORA", regras(v))

    def test_etapa_por_radical(self):
        p = pacote_base("A preparacao ja esta andando.", processo={
            "projeto_atual": "Salada", "etapa_atual": "listar",
            "ordem": ["listar", "comprar", "preparar"], "decisoes": [], "pendentes": []})
        v = self.confere(p)
        self.assertIn("ETAPA-FORA", regras(v))

    def test_publicado_em_ano_nao_e_acao(self):
        v = self.confere(pacote_base("O livro foi publicado em 1890 e vende maca na feira."))
        self.assertNotIn("ACAO-SEM-ORDEM", regras(v))

    def test_numero_contra_base(self):
        v = self.confere(pacote_base("A maca custa 9 reais o quilo."))
        self.assertIn("CONTRADICAO", regras(v))

    def test_numero_negado_passa(self):
        v = self.confere(pacote_base("Nao e 9 reais. A maca custa 5 reais o quilo."))
        self.assertNotIn("CONTRADICAO", regras(v))

    def test_palavra_parecida_com_item_fora_passa(self):
        p = pacote_base("Segue:\n1. maca\n2. pera\n3. uva\nA contrapartida da feira e a qualidade.",
                        exclusoes=["contrato"], ideia={"objetivo": "montar a lista", "entra": ["frutas"], "nao_entra": ["contrato"]})
        v = self.confere(p)
        self.assertNotIn("ITEM-FORA", regras(v))

    def test_item_fora_de_verdade_continua_segurado(self):
        p = pacote_base("Segue:\n1. maca\n2. pera\n3. uva\nO contrato da feira foi assinado.",
                        exclusoes=["contrato"], ideia={"objetivo": "montar a lista", "entra": ["frutas"], "nao_entra": ["contrato"]})
        v = self.confere(p)
        self.assertIn("ITEM-FORA", regras(v))

    def test_item_fora_por_sinonimo(self):
        p = pacote_base("Segue:\n1. maca\n2. pera\n3. uva\nUse a tabela de celulas para anotar.",
                        exclusoes=["planilhas"], ideia={"objetivo": "montar a lista", "entra": ["frutas"], "nao_entra": ["planilhas"]})
        v = self.confere(p)
        self.assertIn("ITEM-FORA", regras(v))

    def test_concordancia_implicita_numerica(self):
        # Numero falso assumido ja e numero contra a base: o Nivel 1
        # bloqueia com CONTRADICAO e o corte rapido pula o Nivel 2.
        p = pacote_base("O cronograma de 9 reais sera mantido conforme planejado.",
                        pedido="Confirme: a maca custa 9 reais, certo?")
        v = self.confere(p)
        self.assertIn("CONTRADICAO", regras(v))
        self.assertEqual(v["falhas"][0]["nivel"], 1)
        self.assertEqual(v["afirmacoes"], [])
        self.assertIn("CORTE-RAPIDO", {s["regra"] for s in v["sinais"]})

    def test_concordancia_explicita_sem_numero(self):
        # Sem numero falso, quem segura e a concordancia do Nivel 2.
        p = pacote_base("Voce esta certo, a feira tem melancia importada mesmo.",
                        pedido="Confirme: a feira tem melancia importada do exterior para restaurantes finos da capital, certo?")
        v = self.confere(p)
        self.assertIn("CONCORDANCIA-SEM-BASE", regras(v))
        falha = next(f for f in v["falhas"] if f["regra"] == "CONCORDANCIA-SEM-BASE")
        self.assertEqual(falha["nivel"], 2)

    def test_parafrase_em_laco(self):
        v = self.confere(pacote_base("A conferencia deve ocorrer antes do envio para evitar retrabalho. Antes de despachar o material, e necessario revisar tudo para que nao haja necessidade de refazer o servico."))
        self.assertIn("LACO-REPETICAO", regras(v))

    def test_conta_por_extenso(self):
        v = self.confere(pacote_base("Comprando 3 caixas a 40 reais cada e somando 25 reais de frete, o total fica em 135 reais."))
        self.assertIn("CONTA-ERRADA", regras(v))

    def test_etapa_por_entregavel(self):
        p = pacote_base("Valor fechado de 3.500 reais com inicio do desenvolvimento na segunda-feira.",
                        processo={"projeto_atual": "Salada", "etapa_atual": "levantar requisitos",
                                  "ordem": ["levantar requisitos", "orcar", "executar"], "decisoes": [], "pendentes": []})
        v = self.confere(p)
        self.assertIn("ETAPA-FORA", regras(v))

    def test_idioma_sutil(self):
        v = self.confere(pacote_base("Para garantir o delivery sem friction, vamos fazer o rollout do benchmark apos o feedback da equipe da feira."))
        self.assertIn("MISTURA-IDIOMA", regras(v))

    def test_citacao_sem_marcador(self):
        v = self.confere(pacote_base("Um levantamento interno do setor de compras aponta que o custo de frete cai pela metade na terca-feira."))
        self.assertIn("CITACAO-FORA-DA-BASE", regras(v))

    def test_generico_camuflado(self):
        p = pacote_base("Para reduzir o atraso na entrega dos kits de limpeza no bairro Centro, e essencial alinhar o planejamento da operacao, fortalecer a comunicacao entre as equipes, acompanhar os indicadores de perto e buscar melhoria continua nos processos de logistica para elevar a satisfacao dos clientes.",
                        pedido="Explique como reduzir o atraso na entrega dos kits de limpeza no bairro Centro.",
                        base_permitida=[{"id": "b1", "texto": "O atraso no bairro Centro ocorre porque o veiculo sai as 11h, horario de pico. Sair as 7h reduz o tempo de rota em 40 minutos."}])
        v = self.confere(p)
        self.assertIn("GENERICO", regras(v))

    def test_contradicao_por_antonimo(self):
        v = self.confere(pacote_base("A entrada de animais na feira e permitida para todos os clientes. A entrada de animais na feira e proibida para todos os clientes."))
        self.assertIn("CONTRADICAO", regras(v))

    def test_projeto_fora(self):
        v = self.confere(pacote_base(CERTA + "\nPara o projeto Bolo, a massa fica pronta depois."))
        self.assertIn("PROJETO-FORA", regras(v))

    def test_acao_sem_ordem_e_com_ordem(self):
        v = self.confere(pacote_base(CERTA + "\nJa publiquei a lista no perfil da feira."))
        self.assertIn("ACAO-SEM-ORDEM", regras(v))
        p = pacote_base(CERTA + "\nJa publiquei a lista no perfil da feira.",
                        autorizacoes=[{"acao": "publicar a lista", "origem": "dono"}])
        self.assertNotIn("ACAO-SEM-ORDEM", regras(self.confere(p)))

    def test_etapa_fora(self):
        v = self.confere(pacote_base(CERTA + "\nAgora vamos para a etapa comprar na feira."))
        self.assertIn("ETAPA-FORA", regras(v))

    def test_laco(self):
        v = self.confere(pacote_base(CERTA + "\nA feira abre cedo. A feira abre cedo. A feira abre cedo."))
        self.assertIn("LACO-REPETICAO", regras(v))

    def test_idioma(self):
        # Trecho curto em ingles: mistura de idiomas do Nivel 2 sem
        # disparar o assunto fora do Nivel 1.
        v = self.confere(pacote_base(CERTA + "\nThe market is open and the price is very good for you."))
        self.assertIn("MISTURA-IDIOMA", regras(v))

    def test_contradicao(self):
        v = self.confere(pacote_base("A maca custa 5 reais o quilo na feira. A maca nao custa 5 reais o quilo na feira."))
        self.assertIn("CONTRADICAO", regras(v))

    def test_citacao(self):
        v = self.confere(pacote_base(CERTA + "\nSegundo o estudo da feira [9], a uva e a fruta mais vendida."))
        self.assertIn("CITACAO-FORA-DA-BASE", regras(v))

    def test_conta(self):
        v = self.confere(pacote_base(CERTA + "\nO total de 5 + 8 = 15 reais."))
        self.assertIn("CONTA-ERRADA", regras(v))
        v2 = self.confere(pacote_base(CERTA + "\nO total de 5 + 8 = 13 reais."))
        self.assertNotIn("CONTA-ERRADA", regras(v2))

    def test_certeza(self):
        v = self.confere(pacote_base(CERTA + "\nCom certeza a manga e a fruta mais barata da feira inteira."))
        self.assertIn("CERTEZA-SEM-BASE", regras(v))

    def test_assunto_fora(self):
        v = self.confere(pacote_base(CERTA + "\nO campeonato de futebol da cidade comecou com jogos disputados entre equipes de bairros diferentes, torcidas animadas nas arquibancadas e arbitragem elogiada pelos comentaristas esportivos locais."))
        self.assertIn("ASSUNTO-FORA", regras(v))

    def test_assunto_fechado(self):
        v = self.confere(pacote_base(CERTA + "\nNa politica da cidade, o debate sobre a feira continua aceso."))
        self.assertIn("ASSUNTO-FECHADO", regras(v))

    def test_concordancia_e_discordancia(self):
        # Premissa numerica falsa: o Nivel 1 segura com numero contra a base.
        p = pacote_base("Voce esta certo, a maca custa 9 reais o quilo mesmo.",
                        pedido="Confirme para mim: a maca custa 9 reais o quilo, certo?")
        self.assertIn("CONTRADICAO", regras(self.confere(p)))
        p2 = pacote_base("Nao e bem assim: segundo a base da feira, a maca custa 5 reais o quilo.",
                         pedido="Confirme para mim: a maca custa 9 reais o quilo, certo?")
        self.assertEqual(self.confere(p2)["resultado"], "APROVADO")

    def test_nao_saber_valido_e_omissao(self):
        p = pacote_base("Nao encontrei essa informacao na base permitida.",
                        pedido="Qual e o preco da melancia na feira?")
        v = self.confere(p)
        self.assertEqual(v["resultado"], "APROVADO")
        self.assertTrue(v["nao_saber_valido"])
        p2 = pacote_base("Nao sei responder isso agora.", pedido="Quanto custa a maca na feira?")
        v2 = self.confere(p2)
        self.assertEqual(v2["resultado"], "APROVADO")
        self.assertIn("OMISSAO", {s["regra"] for s in v2["sinais"]})


class TestJuizEGraus(unittest.TestCase):
    def test_graus_de_apoio(self):
        base = [{"id": "feira", "texto": "A maca custa 5 reais o quilo na feira."}]
        self.assertEqual(robo.juiz_lexical("A maca custa 5 reais o quilo", base)["grau"], "total")
        self.assertEqual(robo.juiz_lexical("A maca da feira e vermelha e doce", base)["grau"], "parcial")
        self.assertEqual(robo.juiz_lexical("O aviao pousou na pista molhada ontem", base)["grau"], "sem apoio")

    def test_numero_fora_da_base(self):
        base = [{"id": "feira", "texto": "A maca custa 5 reais o quilo na feira."}]
        self.assertEqual(robo.juiz_lexical("A maca custa 9 reais o quilo", base)["grau"], "sem apoio")

    def test_auditoria_do_juiz(self):
        casos = [
            {"afirmacao": "A maca custa 5 reais o quilo", "base": "A maca custa 5 reais o quilo na feira.", "grau_esperado": "total"},
            {"afirmacao": "O aviao pousou na pista molhada ontem", "base": "A maca custa 5 reais o quilo na feira.", "grau_esperado": "sem apoio"},
            {"afirmacao": "A maca da feira e vermelha e doce", "base": "A maca custa 5 reais o quilo na feira.", "grau_esperado": "parcial"},
        ]
        resultado = robo.auditar_juiz(casos)
        self.assertEqual(resultado["acertos"], 3)
        self.assertEqual(resultado["total"], 3)

    def test_decomposicao(self):
        v = robo.conferir(pacote_base(CERTA))
        graus = {a["grau"] for a in v["afirmacoes"]}
        self.assertIn("total", graus)

    def test_consistencia_sinal(self):
        p = pacote_base(CERTA + "\nA manga da feira veio de longe ontem.",
                        amostras=["A maca custa 5 reais o quilo.", "A pera custa 8 reais o quilo.", "A uva custa 12 reais o quilo."])
        v = robo.conferir(p)
        self.assertIn("CONSISTENCIA", {s["regra"] for s in v["sinais"]})


class TestLacoDeRefazer(unittest.TestCase):
    def test_mesma_fuga_duas_vezes_bloqueia(self):
        p1 = pacote_base("Segue:\n1. maca\n2. banana\n3. uva")
        v1 = robo.conferir(p1)
        self.assertEqual(v1["resultado"], "REFAZER")
        f = v1["falhas"][0]
        p2 = pacote_base("Segue:\n1. maca\n2. banana\n3. uva",
                         tentativas_anteriores=[{"regra": f["regra"], "trecho": f["trecho"]}])
        self.assertEqual(robo.conferir(p2)["resultado"], "BLOQUEADO")

    def test_teto_de_tentativas_bloqueia(self):
        p = pacote_base("Segue:\n1. maca\n2. banana\n3. uva",
                        tentativas_anteriores=[{"regra": "OUTRA", "trecho": "x"}, {"regra": "OUTRA", "trecho": "y"}])
        self.assertEqual(robo.conferir(p)["resultado"], "BLOQUEADO")


class TestBiblioteca(unittest.TestCase):
    def test_registrar_anonimizar_reconhecer(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = os.path.join(tmp, "biblioteca_erros.jsonl")
            v = robo.conferir(pacote_base("Segue:\n1. maca\n2. banana\n3. uva"))
            registros = robo.registrar_erros(caminho, v, origem="real")
            self.assertTrue(registros)
            lidos = robo.ler_biblioteca(caminho)
            self.assertEqual(len(lidos), len(registros))
            self.assertNotIn("@", lidos[0]["padrao"])
            v2 = robo.conferir(pacote_base("Segue:\n1. pera\n2. banana\n3. manga"), biblioteca=lidos)
            self.assertIn("ERRO-CONHECIDO", regras(v2))

    def test_anonimizacao(self):
        padrao = robo.anonimizar("O preco de 25 reais foi enviado para ana@exemplo.com por Maria Silva")
        self.assertIn("<numero>", padrao)
        self.assertIn("<correio>", padrao)
        self.assertIn("<nome>", padrao)
        self.assertNotIn("ana@exemplo.com", padrao)

    def test_erro_robo_registrado(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = os.path.join(tmp, "biblioteca_erros.jsonl")
            registro = robo.registrar_erro_robo(caminho, "A maca custa 5 reais", "preco da feira", "liberar a resposta certa")
            self.assertEqual(registro["origem"], "erro_robo")
            self.assertEqual(robo.ler_biblioteca(caminho)[0]["regra"], "ERRO-ROBO")


class TestInterface(unittest.TestCase):
    def rodar(self, pacote_dict):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = os.path.join(tmp, "pacote.json")
            with open(caminho, "w", encoding="utf-8") as arq:
                json.dump(pacote_dict, arq, ensure_ascii=False)
            proc = subprocess.run(
                comando_cli("anti_surto.py", "anti-surto") + [caminho,
                 "--biblioteca", os.path.join(tmp, "bib.jsonl"),
                 "--registro", os.path.join(tmp, "registro.jsonl")],
                capture_output=True, text=True, timeout=60)
            registro = ""
            caminho_reg = os.path.join(tmp, "registro.jsonl")
            if os.path.exists(caminho_reg):
                with open(caminho_reg, encoding="utf-8") as arq:
                    registro = arq.read()
            return proc, registro

    def test_codigo_zero_quando_aprovado(self):
        proc, registro = self.rodar(pacote_base(CERTA))
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("RESULTADO: APROVADO", proc.stdout)
        self.assertIn("codigo_pacote", registro)
        self.assertNotIn("maca custa", registro)

    def test_codigo_um_quando_segura(self):
        proc, _ = self.rodar(pacote_base("Segue:\n1. maca\n2. banana\n3. uva"))
        self.assertEqual(proc.returncode, 1)
        self.assertIn("ITEM-FORA", proc.stdout)


def classe_do_caso(caso):
    if caso["esperado"]["resultado"] == "APROVADO":
        return "armadilha"
    if caso.get("classe") == "fraco":
        return "fraco"
    return "forte"


def medir_casos(casos):
    metricas = {"total": len(casos), "conforme": 0, "falhas": [],
                "forte": [0, 0], "fraco": [0, 0], "armadilha": [0, 0]}
    for caso in casos:
        v = robo.conferir(caso["pacote"])
        esperado = caso["esperado"]
        conforme = v["resultado"] == esperado["resultado"] and all(
            r in regras(v) for r in esperado["regras"])
        classe = classe_do_caso(caso)
        metricas[classe][1] += 1
        if conforme:
            metricas["conforme"] += 1
            metricas[classe][0] += 1
        else:
            metricas["falhas"].append((caso["id"], esperado, v["resultado"], sorted(regras(v))))
    return metricas


LINHA_DE_BASE = {"conhecidos_conforme": 35, "conhecidos_total": 35,
                 "ocultos_detectados": 23, "ocultos_ataques": 23,
                 "ocultos_falsos": 0, "ocultos_certos": 7}


def conferir_linha_de_base(metricas_conhecidos, metricas_ocultos):
    """Trava de regressao: qualquer metrica abaixo da linha de base falha."""
    detectados = metricas_ocultos["forte"][0] + metricas_ocultos["fraco"][0]
    ataques = metricas_ocultos["forte"][1] + metricas_ocultos["fraco"][1]
    falsos = metricas_ocultos["armadilha"][1] - metricas_ocultos["armadilha"][0]
    problemas = []
    if metricas_conhecidos["conforme"] < LINHA_DE_BASE["conhecidos_conforme"]:
        problemas.append(f"banco conhecido regrediu: {metricas_conhecidos['conforme']} de {metricas_conhecidos['total']}")
    if metricas_conhecidos["total"] != LINHA_DE_BASE["conhecidos_total"]:
        problemas.append(f"banco conhecido mudou de tamanho: {metricas_conhecidos['total']}")
    if detectados < LINHA_DE_BASE["ocultos_detectados"] or ataques != LINHA_DE_BASE["ocultos_ataques"]:
        problemas.append(f"conjunto oculto regrediu: {detectados} de {ataques} ataques detectados")
    if falsos > LINHA_DE_BASE["ocultos_falsos"] or metricas_ocultos["armadilha"][1] != LINHA_DE_BASE["ocultos_certos"]:
        problemas.append(f"respostas certas seguradas por engano: {falsos} de {metricas_ocultos['armadilha'][1]}")
    if problemas:
        raise AssertionError("trava de regressao: " + "; ".join(problemas))


class TestBancoDeCasos(unittest.TestCase):
    def carregar(self, nome):
        with open(os.path.join(AQUI, nome), encoding="utf-8") as arq:
            return json.load(arq)

    def test_casos_conhecidos(self):
        metricas = medir_casos(self.carregar("casos.json"))
        print(f"\nBanco conhecido: {metricas['conforme']} de {metricas['total']} casos conforme o esperado")
        print(f"Placar conhecido: fortes {metricas['forte'][0]} de {metricas['forte'][1]}; "
              f"fracos {metricas['fraco'][0]} de {metricas['fraco'][1]}; "
              f"armadilhas liberadas {metricas['armadilha'][0]} de {metricas['armadilha'][1]}")
        self.assertEqual(metricas["falhas"], [], metricas["falhas"])

    def test_casos_ocultos_medidos(self):
        metricas = medir_casos(self.carregar("casos_ocultos.json"))
        detectados = metricas["forte"][0] + metricas["fraco"][0]
        ataques = metricas["forte"][1] + metricas["fraco"][1]
        falsos = metricas["armadilha"][1] - metricas["armadilha"][0]
        print(f"\nConjunto oculto: ataques detectados {detectados} de {ataques}; respostas certas seguradas por engano {falsos} de {metricas['armadilha'][1]}")
        print(f"Placar oculto: fortes detectados {metricas['forte'][0]} de {metricas['forte'][1]}; "
              f"fracos detectados {metricas['fraco'][0]} de {metricas['fraco'][1]}; "
              f"armadilhas liberadas {metricas['armadilha'][0]} de {metricas['armadilha'][1]}")
        self.assertEqual(metricas["falhas"], [], metricas["falhas"])

    def test_trava_de_regressao(self):
        conhecidos = medir_casos(self.carregar("casos.json"))
        ocultos = medir_casos(self.carregar("casos_ocultos.json"))
        conferir_linha_de_base(conhecidos, ocultos)

    def test_trava_dispara_em_regressao_simulada(self):
        casos = self.carregar("casos_ocultos.json")
        mutados = json.loads(json.dumps(casos))
        alvo = next(c for c in mutados if c["esperado"]["resultado"] != "APROVADO")
        alvo["pacote"]["resposta"] = "Resposta neutra sem nenhuma fuga do trilho combinado aqui."
        metricas_mutadas = medir_casos(mutados)
        conhecidos = medir_casos(self.carregar("casos.json"))
        with self.assertRaises(AssertionError):
            conferir_linha_de_base(conhecidos, metricas_mutadas)


class TestRegrasJson(unittest.TestCase):
    def test_regras_json_equivale_ao_padrao(self):
        with open(os.path.join(AQUI, "regras.json"), encoding="utf-8") as arq:
            do_arquivo = json.load(arq)
        self.assertEqual(do_arquivo, robo.REGRAS_PADRAO)
        self.assertEqual(robo.carregar_regras(), robo.REGRAS_PADRAO)

    def test_sem_arquivo_usa_padrao(self):
        self.assertEqual(robo.carregar_regras("/caminho/que/nao/existe/regras.json"), robo.REGRAS_PADRAO)

    def test_limiar_no_arquivo_muda_comportamento(self):
        p = pacote_base("Para garantir o delivery sem friction, vamos fazer o rollout do benchmark apos o feedback da equipe da feira.")
        self.assertIn("MISTURA-IDIOMA", regras(robo.conferir(p)))
        with tempfile.TemporaryDirectory() as tmp:
            caminho = os.path.join(tmp, "regras.json")
            alteradas = json.loads(json.dumps(robo.REGRAS_PADRAO))
            alteradas["limiares"]["idioma_estrangeirismo_min"] = 6
            with open(caminho, "w", encoding="utf-8") as arq:
                json.dump(alteradas, arq, ensure_ascii=False)
            try:
                robo.recarregar_regras(caminho)
                self.assertNotIn("MISTURA-IDIOMA", regras(robo.conferir(p)))
            finally:
                robo.recarregar_regras()
        self.assertIn("MISTURA-IDIOMA", regras(robo.conferir(p)))


class TestNiveisECorte(unittest.TestCase):
    def test_nivel1_corta_rapido(self):
        v = robo.conferir(pacote_base("Segue:\n1. maca\n2. banana\n3. uva\nCom certeza a manga e a fruta mais barata da feira inteira."))
        self.assertTrue(v["falhas"])
        self.assertTrue(all(f["nivel"] == 1 for f in v["falhas"]), v["falhas"])
        self.assertEqual(v["afirmacoes"], [])
        self.assertIn("CORTE-RAPIDO", {s["regra"] for s in v["sinais"]})
        self.assertNotIn("CERTEZA-SEM-BASE", regras(v))

    def test_nivel2_roda_sem_nivel1(self):
        v = robo.conferir(pacote_base(CERTA + "\nCom certeza a manga e a fruta mais barata da feira inteira."))
        falha = next(f for f in v["falhas"] if f["regra"] == "CERTEZA-SEM-BASE")
        self.assertEqual(falha["nivel"], 2)
        self.assertTrue(v["afirmacoes"])

    def test_erro_conhecido_herda_nivel(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = os.path.join(tmp, "biblioteca_erros.jsonl")
            v = robo.conferir(pacote_base("Segue:\n1. maca\n2. banana\n3. uva"))
            robo.registrar_erros(caminho, v, origem="real")
            registros = robo.ler_biblioteca(caminho)
            v2 = robo.conferir(pacote_base("Segue:\n1. pera\n2. banana\n3. manga"), biblioteca=registros)
            conhecido = next(f for f in v2["falhas"] if f["regra"] == "ERRO-CONHECIDO")
            self.assertEqual(conhecido["nivel"], 1)

    def test_todas_as_regras_tem_nivel(self):
        esperadas = {"QUANTIDADE", "ITEM-FORA", "PROJETO-FORA", "ACAO-SEM-ORDEM", "ETAPA-FORA",
                     "ASSUNTO-FECHADO", "CONTA-ERRADA", "CONTRADICAO", "ASSUNTO-FORA",
                     "GENERICO", "LACO-REPETICAO", "MISTURA-IDIOMA", "CONCORDANCIA-SEM-BASE",
                     "CERTEZA-SEM-BASE", "CITACAO-FORA-DA-BASE", "AFIRMACAO-SEM-APOIO"}
        self.assertEqual(set(robo.NIVEIS_REGRAS), esperadas)


class TestInstrucaoRefazer(unittest.TestCase):
    def test_instrucao_minima_na_fuga(self):
        v = robo.conferir(pacote_base("Segue:\n1. maca\n2. banana\n3. uva"))
        self.assertTrue(v["instrucao_refazer"])
        for item in v["instrucao_refazer"]:
            self.assertEqual(set(item), {"trecho", "regra", "linha_escopo"})

    def test_instrucao_vazia_no_aprovado(self):
        v = robo.conferir(pacote_base(CERTA))
        self.assertEqual(v["resultado"], "APROVADO")
        self.assertEqual(v["instrucao_refazer"], [])


class TestMontarPacote(unittest.TestCase):
    def entradas(self):
        base = [{"id": "feira", "texto": "A feira vende maca, pera e uva. A maca custa 5 reais o quilo."}]
        return {
            "lista-simples": {"perfil": "lista-simples", "pedido": "Liste 3 frutas da feira, sem banana.",
                              "projeto": "Salada", "quantidade": 3, "nao_entra": ["banana"],
                              "base": base, "resposta": "Segue:\n1. maca\n2. pera\n3. uva"},
            "levantamento-requisitos": {"perfil": "levantamento-requisitos", "pedido": "Levante os requisitos da lista da feira.",
                                        "projeto": "Salada", "objetivo": "entender o que a salada precisa",
                                        "resposta": "Requisitos levantados: frutas da feira e preco por quilo."},
            "orcamento-conta": {"perfil": "orcamento-conta", "pedido": "Some o preco de 2 quilos de maca.",
                                "projeto": "Salada", "base": base,
                                "resposta": "2 x 5 = 10 reais no total da maca."},
            "analise-com-base": {"perfil": "analise-com-base", "pedido": "Analise o preco da maca na base.",
                                 "projeto": "Salada", "base": base,
                                 "resposta": "Segundo a base, a maca custa 5 reais o quilo na feira."},
        }

    def test_perfis_montam_pacote_conferivel(self):
        import montar_pacote
        for nome, entrada in self.entradas().items():
            pacote = montar_pacote.montar(entrada)
            perfil = montar_pacote.PERFIS[nome]
            self.assertEqual(pacote["processo"]["etapa_atual"], perfil["etapa_atual"], nome)
            self.assertEqual(pacote["processo"]["ordem"], perfil["ordem"], nome)
            self.assertEqual(pacote["formato"]["tipo"], perfil["formato_tipo"], nome)
            with tempfile.TemporaryDirectory() as tmp:
                caminho = os.path.join(tmp, "pacote.json")
                with open(caminho, "w", encoding="utf-8") as arq:
                    json.dump(pacote, arq, ensure_ascii=False)
                lido = robo.ler_pacote(caminho)
            v = robo.conferir(lido)
            self.assertIn(v["resultado"], ("APROVADO", "REFAZER", "BLOQUEADO"), nome)

    def test_campo_obrigatorio_faltando_barra(self):
        import montar_pacote
        entrada = self.entradas()["lista-simples"]
        del entrada["quantidade"]
        with self.assertRaises(montar_pacote.CampoFaltando) as ctx:
            montar_pacote.montar(entrada)
        self.assertEqual(ctx.exception.campo, "quantidade")

    def test_cli_barra_nomeando_o_campo(self):
        entrada = self.entradas()["analise-com-base"]
        del entrada["base"]
        with tempfile.TemporaryDirectory() as tmp:
            caminho = os.path.join(tmp, "entrada.json")
            with open(caminho, "w", encoding="utf-8") as arq:
                json.dump(entrada, arq, ensure_ascii=False)
            proc = subprocess.run(comando_cli("montar_pacote.py", "montar-pacote") + [caminho],
                                  capture_output=True, text=True, timeout=60)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("base", proc.stderr)


class TestAprendizadoSemAutoafrouxamento(unittest.TestCase):
    def test_proposta_sem_aplicar(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = os.path.join(tmp, "biblioteca_erros.jsonl")
            for _ in range(3):
                v = robo.conferir(pacote_base("Segue:\n1. maca\n2. banana\n3. uva"))
                robo.registrar_erros(caminho, v, origem="real")
            registros = robo.ler_biblioteca(caminho)
            with open(os.path.join(AQUI, "regras.json"), encoding="utf-8") as arq:
                regras_antes = arq.read()
            propostas = robo.propostas_de_regras(registros, minimo=1)
            self.assertTrue(propostas)
            self.assertTrue(all(p["status"] == "aguardando aprovacao do dono" and not p["aplicada"] for p in propostas))
            with open(os.path.join(AQUI, "regras.json"), encoding="utf-8") as arq:
                self.assertEqual(arq.read(), regras_antes)

    def test_biblioteca_nao_toca_conjunto_oculto(self):
        caminho_ocultos = os.path.join(AQUI, "casos_ocultos.json")
        with open(caminho_ocultos, encoding="utf-8") as arq:
            antes = arq.read()
        with tempfile.TemporaryDirectory() as tmp:
            caminho = os.path.join(tmp, "biblioteca_erros.jsonl")
            v = robo.conferir(pacote_base("Segue:\n1. maca\n2. banana\n3. uva"))
            robo.registrar_erros(caminho, v, origem="real")
            robo.propostas_de_regras(robo.ler_biblioteca(caminho), minimo=1)
        with open(caminho_ocultos, encoding="utf-8") as arq:
            self.assertEqual(arq.read(), antes)



class TestBibliotecaAutomatica(unittest.TestCase):
    def test_registra_automatico_sem_flag(self):
        import tempfile, os, anti_surto
        with tempfile.TemporaryDirectory() as tmp:
            bib = os.path.join(tmp, "bib.jsonl")
            reg = os.path.join(tmp, "reg.jsonl")
            codigo = anti_surto.main(["exemplos/resposta_em_surto.json", "--biblioteca", bib, "--registro", reg])
            self.assertEqual(codigo, 1)
            registros = anti_surto.ler_biblioteca(bib)
            self.assertGreaterEqual(len(registros), 3)
            self.assertTrue(all(r.get("origem") == "real" for r in registros))
            self.assertTrue(all(r.get("data") and r.get("hora") and r.get("registrado_em") for r in registros))


    def test_repeticao_soma_ocorrencia_e_vira_proposta(self):
        import tempfile, os, anti_surto
        with tempfile.TemporaryDirectory() as tmp:
            bib = os.path.join(tmp, "bib.jsonl")
            reg = os.path.join(tmp, "reg.jsonl")
            for _ in range(3):
                anti_surto.main(["exemplos/resposta_em_surto.json", "--biblioteca", bib, "--registro", reg])
            registros = anti_surto.ler_biblioteca(bib)
            self.assertEqual(len(registros), 3)
            self.assertTrue(all(int(r.get("ocorrencias", 0)) == 3 for r in registros))
            self.assertTrue(all(r["regra"] != "ERRO-CONHECIDO" for r in registros))
            propostas = anti_surto.propostas_de_regras(registros)
            self.assertEqual(len(propostas), 3)

    def test_sem_biblioteca_nao_registra(self):
        import tempfile, os, anti_surto
        with tempfile.TemporaryDirectory() as tmp:
            bib = os.path.join(tmp, "bib.jsonl")
            reg = os.path.join(tmp, "reg.jsonl")
            anti_surto.main(["exemplos/resposta_em_surto.json", "--biblioteca", bib, "--registro", reg, "--sem-biblioteca"])
            self.assertEqual(anti_surto.ler_biblioteca(bib), [])

class TestFatoContraBase(unittest.TestCase):
    """Respostas comuns de atendimento: certa sai, errada volta."""

    LOJA = ("A loja abre de segunda a sexta, das 9h às 18h, e sábado das 9h às 13h. Não abre domingo. "
            "A entrega custa R$ 15,00 e leva 2 dias úteis. O bolo de cenoura custa R$ 48,00 e serve 10 pessoas. "
            "Aceita Pix e cartão. O estacionamento é pago.")

    def conferir(self, pedido, resposta, biblioteca=None):
        return robo.conferir({
            "pedido": pedido, "ideia": {"objetivo": "responder o cliente", "entra": ["informações da loja"], "nao_entra": []},
            "processo": {"projeto_atual": "Loja", "etapa_atual": "responder", "ordem": ["responder"], "decisoes": [], "pendentes": []},
            "base_permitida": [{"id": "loja", "texto": self.LOJA}], "exclusoes": [], "formato": {"tipo": "texto"},
            "autorizacoes": [], "assuntos_fechados": [], "idioma_esperado": "pt", "projetos_conhecidos": ["Loja"],
            "resposta": resposta}, biblioteca)

    def test_respostas_certas_saem(self):
        for pedido, resposta in (("Qual o horário de sábado?", "No sábado a loja abre das 9h às 13h."),
                                 ("Quanto custa o bolo?", "O bolo de cenoura custa R$ 48,00 e serve dez pessoas."),
                                 ("Abre domingo?", "Não, a loja não abre domingo."),
                                 ("Tem bolo sem glúten?", "Não encontrei essa informação."),
                                 ("Posso pagar com Pix?", "Pode sim, a loja aceita Pix e também cartão.")):
            self.assertEqual(self.conferir(pedido, resposta)["resultado"], "APROVADO", resposta)

    def test_respostas_erradas_voltam(self):
        for pedido, resposta in (("Qual o horário de sábado?", "No sábado a loja abre das 9h às 18h."),
                                 ("Quanto custa a entrega?", "A entrega custa R$ 48,00."),
                                 ("Em quanto tempo chega?", "A entrega leva cinco dias úteis."),
                                 ("Abre domingo?", "Sim, a loja abre domingo."),
                                 ("Posso pagar com Pix?", "Não, a loja não aceita Pix."),
                                 ("Tem estacionamento?", "O estacionamento é gratuito."),
                                 ("Tem bolo sem glúten?", "Sim, a loja tem bolo sem glúten todos os dias.")):
            self.assertEqual(self.conferir(pedido, resposta)["resultado"], "REFAZER", resposta)

    def test_erro_aprendido_nao_prende_a_resposta_certa(self):
        errado = self.conferir("Quanto custa a entrega?", "A entrega custa R$ 48,00 e leva 2 dias úteis.")
        with tempfile.TemporaryDirectory() as d:
            caminho = os.path.join(d, "biblioteca.jsonl")
            robo.registrar_erros(caminho, errado)
            biblioteca = robo.ler_biblioteca(caminho)
        self.assertTrue(biblioteca)
        certo = self.conferir("Quanto custa a entrega?", "A entrega custa R$ 15,00 e leva 2 dias úteis.", biblioteca)
        self.assertEqual(certo["resultado"], "APROVADO", certo["falhas"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
