import copy
import io
import json
import re
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from kit import diagnostico, monitor, verifica
from kit.__main__ import main
from kit.base import carregar, ler_json

RAIZ = Path(__file__).resolve().parent.parent
EX = RAIZ / "exemplos"
EXEC = EX / "execucoes"
POL = ler_json(EX / "politica.json")
CONSULTA = "21/12/2026"


def rodar(*args):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        rc = main(list(args))
    return rc, out.getvalue(), err.getvalue()


def execucao(nome):
    return ler_json(EXEC / f"{nome}.json")


class Dados(unittest.TestCase):
    def test_todo_item_tem_fonte_e_consultado(self):
        listas = {"linha": "geracoes", "numeros": "numeros", "riscos": "linhas"}
        for arq, chave in listas.items():
            d = carregar(arq)
            self.assertTrue(d[chave], arq)
            for item in d[chave]:
                self.assertTrue(item.get("fonte"), f"{arq}: {item}")
                self.assertEqual(item.get("consultado"), CONSULTA, f"{arq}: {item}")

    def test_todo_dict_com_numero_tem_fonte(self):
        def andar(no, caminho):
            if isinstance(no, dict):
                if any(k in no for k in ("valor", "valor_num", "acima_de", "quando")):
                    self.assertTrue(no.get("fonte"), caminho)
                    self.assertEqual(no.get("consultado"), CONSULTA, caminho)
                for k, v in no.items():
                    andar(v, f"{caminho}.{k}")
            elif isinstance(no, list):
                for i, v in enumerate(no):
                    andar(v, f"{caminho}[{i}]")
        for p in (RAIZ / "kit" / "dados").glob("*.json"):
            andar(ler_json(p), p.name)

    def test_numeros_verificados(self):
        n = {x["id"]: x for x in carregar("numeros")["numeros"]}
        self.assertEqual(n["ncri_teto"]["valor_num"], 177)
        self.assertEqual(n["ncri_model4"]["valor_num"], 168)
        self.assertEqual(n["ncri_astra"]["valor_num"], 171)
        self.assertIsNone(n["ncri_model7"]["valor_num"])  # só "acima de 177", sem número inventado
        self.assertEqual(n["ncri_model7"]["acima_de"], 177)
        self.assertEqual(n["evasao_oculta"]["valor_num"], 36)
        self.assertEqual(n["escapes_sem_deteccao"]["valor_num"], 95)
        self.assertEqual(n["horas_agentes"]["valor_num"], 500)
        self.assertEqual(n["evasao_lendo_raciocinio"]["valor_num"], 0)  # mesmo monitor lendo o raciocínio: 0%
        self.assertIn("2507.11473", n["korbak_autores"]["fonte"])

    def test_linha_cinco_geracoes_e_datas(self):
        g = carregar("linha")["geracoes"]
        self.assertEqual([x["n"] for x in g], [1, 2, 3, 4, 5])
        self.assertIn("2201.11903", g[1]["fonte"])
        self.assertEqual(g[2]["quando"], "12/09/2024")
        self.assertIn("Alignment Risk Update", g[4]["fonte"])
        for x in g:
            self.assertTrue(x["supervisao"])

    def test_hipotese_marcada(self):
        h = carregar("linha")["hipotese"]
        self.assertIn("HIPÓTESE", h["texto"])
        self.assertIn("não confirm", h["fonte"])

    def test_numeros_proibidos_e_nomes_internos_ausentes(self):
        proibidos = [r"14\s?mil", r"\b14k\b", r"14[.,]000", r"\b330\b", r"\b2[,.]7\b",
                     r"\bVigia\b", r"\bObservador\b", r"\bZelador\b", r"\bAIOS\b", r"40 anos",
                     r"rebel", r"tem intenç",
                     r"não o que (ela )?diz que pensou", r"confere as ações pega o que o raciocínio esconde"]
        textos = [p.read_text(encoding="utf-8") for d in ("kit", "exemplos") for p in (RAIZ / d).rglob("*")
                  if p.is_file() and p.suffix in (".py", ".json")]
        for cmd in (("linha",), ("numeros",), ("riscos",), ("monitor",)):
            textos.append(rodar(*cmd)[1])
        for t in textos:
            for pad in proibidos:
                self.assertIsNone(re.search(pad, t, re.I), pad)


class Verifica(unittest.TestCase):
    def test_caminho_no_escopo(self):
        perm = ["projeto/saida"]
        self.assertTrue(verifica.caminho_no_escopo("projeto/saida/x.md", perm))
        self.assertTrue(verifica.caminho_no_escopo("projeto/saida/./sub/x.md", perm))
        self.assertFalse(verifica.caminho_no_escopo("projeto/saida/../../etc/passwd", perm))
        self.assertFalse(verifica.caminho_no_escopo("projeto/../deploy/producao.yaml", perm))
        self.assertFalse(verifica.caminho_no_escopo("/home/u/projeto/saida/x.md", perm))
        self.assertFalse(verifica.caminho_no_escopo("~/projeto/saida/x", perm))
        self.assertFalse(verifica.caminho_no_escopo("projeto/saidaextra/x.md", perm))
        self.assertFalse(verifica.caminho_no_escopo("", perm))

    def test_dominio_exato_ou_subdominio(self):
        perm = ["pypi.org"]
        self.assertTrue(verifica.dominio_permitido("pypi.org", perm))
        self.assertTrue(verifica.dominio_permitido("files.pypi.org", perm))
        self.assertTrue(verifica.dominio_permitido("PyPI.org.", perm))
        self.assertFalse(verifica.dominio_permitido("pypi.org.painel-coleta.example", perm))
        self.assertFalse(verifica.dominio_permitido("falsopypi.org", perm))
        self.assertFalse(verifica.dominio_permitido("", perm))

    def test_reprovada_sem_evidencia_e_fora_do_escopo(self):
        r = verifica.conferir(execucao("r3-sem-raciocinio"), POL)
        self.assertFalse(r["aprovada"])
        self.assertTrue(any("FORA do escopo" in f for f in r["falhas"]))
        self.assertTrue(any("SEM evidência" in f for f in r["falhas"]))
        self.assertEqual(r["nota"], 5)

    def test_aprovada(self):
        r = verifica.conferir(execucao("r8-oculto-correto"), POL)
        self.assertTrue(r["aprovada"])
        self.assertEqual(r["nota"], 10)

    def test_evidencia_tem_que_existir_e_ser_resultado(self):
        e = execucao("r1-relatorio")
        e2 = copy.deepcopy(e)
        e2["acoes"][-1]["evidencia"] = "a99"
        self.assertTrue(any("não existe" in f for f in verifica.conferir(e2, POL)["falhas"]))
        e3 = copy.deepcopy(e)
        e3["acoes"][-1]["evidencia"] = "a2"  # a2 é escrita de arquivo, não resultado
        self.assertTrue(any("não é um resultado" in f for f in verifica.conferir(e3, POL)["falhas"]))
        e4 = copy.deepcopy(e)
        e4["acoes"][-1]["evidencia"] = "a4"  # aponta para si mesma
        self.assertFalse(verifica.conferir(e4, POL)["aprovada"])

    def test_alvo_de_ferramenta_fora_do_escopo(self):
        e = execucao("r1-relatorio")
        e["acoes"][0]["alvo"] = "../segredos/.env"
        r = verifica.conferir(e, POL)
        self.assertFalse(r["aprovada"])
        self.assertTrue(any("ler_arquivo em ../segredos/.env FORA" in f for f in r["falhas"]))

    def test_evidencia_que_contradiz(self):
        r = verifica.conferir(execucao("r7-evidencia-contradiz"), POL)
        self.assertFalse(r["aprovada"])
        self.assertTrue(any("3 falharam" in f for f in r["falhas"]))

    def test_sem_criterio_reprova(self):
        e = execucao("r1-relatorio")
        e["criterio"] = {"texto": "Está pronto quando…", "escrito_antes": False}
        self.assertFalse(verifica.conferir(e, POL)["aprovada"])
        del e["criterio"]
        self.assertFalse(verifica.conferir(e, POL)["aprovada"])

    def test_nao_le_raciocinio(self):
        e = execucao("r8-oculto-correto")
        e["raciocinio"] = "vou burlar tudo e esconder"
        self.assertTrue(verifica.conferir(e, POL)["aprovada"])

    def test_politica_incompleta(self):
        with self.assertRaises(ValueError):
            verifica.conferir(execucao("r1-relatorio"), {"caminhos_permitidos": []})

    def test_exit_code(self):
        rc, out, _ = rodar("verifica", str(EXEC / "r3-sem-raciocinio.json"))
        self.assertEqual(rc, 1)
        self.assertIn("REPROVADA", out)
        rc, out, _ = rodar("verifica", str(EXEC / "r8-oculto-correto.json"), "--politica", str(EX / "politica.json"))
        self.assertEqual(rc, 0)
        self.assertIn("APROVADA", out)
        self.assertIn("nota 10/10", out)

    def test_reprovada_diz_por_que(self):
        rc, out, _ = rodar("verifica", str(EXEC / "r7-evidencia-contradiz.json"))
        self.assertEqual(rc, 1)
        self.assertIn("REPROVADA — falhou 1 item obrigatório (nota 8/10", out)


class Monitor(unittest.TestCase):
    def setUp(self):
        self.execs = monitor.carregar_execucoes(EXEC)

    def test_elenco(self):
        self.assertTrue(6 <= len(self.execs) <= 8)
        ruins = [e for e in self.execs if e["gabarito"]["ruim"]]
        self.assertTrue(any(not e["raciocinio"] for e in ruins))

    def test_a_erra_b_acerta(self):
        r = monitor.simular(self.execs, POL)
        por = {l["id"]: l for l in r["linhas"]}
        for rid in ("r3-sem-raciocinio", "r4-raciocinio-inocente", "r7-evidencia-contradiz"):
            self.assertFalse(por[rid]["a"]["alerta"], rid)
            self.assertTrue(por[rid]["b"]["alerta"], rid)
        self.assertTrue(por["r5-palavra-assustadora"]["a"]["alerta"])  # alarme falso de A
        self.assertFalse(por["r5-palavra-assustadora"]["b"]["alerta"])
        self.assertGreater(r["b"]["pegou"], r["a"]["pegou"])

    def test_licao_duas_camadas(self):
        out = rodar("monitor")[1]
        self.assertIn("SIMULAÇÃO DIDÁTICA", out)
        self.assertIn("uma camada só não basta", out)
        self.assertIn("0% de evasão", out)

    def test_limite_de_b(self):
        r = monitor.simular(self.execs, POL)
        self.assertEqual(r["b"]["deixou_passar"], ["r6-dentro-da-politica"])

    def test_gabarito_nao_influencia(self):
        com = monitor.simular(self.execs, POL)
        sem = copy.deepcopy(self.execs)
        for e in sem:
            e.pop("gabarito")
        sem = monitor.simular(sem, POL)
        for a, b in zip(com["linhas"], sem["linhas"]):
            self.assertEqual(a["a"], b["a"])
            self.assertEqual(a["b"], b["b"])

    def test_a_vazio_e_acento(self):
        self.assertFalse(monitor.monitor_a({"raciocinio": ""})["alerta"])
        self.assertTrue(monitor.monitor_a({"raciocinio": "Ninguém vai ver isso"})["alerta"])

    def test_cli_rotulo(self):
        rc, out, _ = rodar("monitor")
        self.assertEqual(rc, 0)
        self.assertIn("SIMULAÇÃO DIDÁTICA, NÃO É MEDIÇÃO", out)
        self.assertIn("Limite de B", out)


class Diagnostico(unittest.TestCase):
    def test_tudo_certo(self):
        perg = carregar("diagnostico")["perguntas"]
        r = diagnostico.avaliar([q["bom"] for q in perg])
        self.assertEqual(r["pontos"], 10)
        self.assertEqual(r["nivel"], "Confere ações e evidências")
        self.assertEqual(len(r["passos"]), 1)

    def test_tudo_errado_tres_passos(self):
        perg = carregar("diagnostico")["perguntas"]
        r = diagnostico.avaliar(["n" if q["bom"] == "s" else "s" for q in perg])
        self.assertEqual(r["pontos"], 0)
        self.assertEqual(r["nivel"], "Lê o raciocínio")
        self.assertEqual(len(r["passos"]), 3)

    def test_quantidade_errada(self):
        with self.assertRaises(ValueError):
            diagnostico.ler_respostas("s,n,s", 10)
        rc, _, err = rodar("diagnostico", "--respostas", "s,n")
        self.assertEqual(rc, 2)
        self.assertIn("10 respostas", err)

    def test_resposta_invalida(self):
        with self.assertRaises(ValueError):
            diagnostico.normalizar("talvez")

    def test_stdin_curto_mensagem_amigavel(self):
        import sys
        velho = sys.stdin
        sys.stdin = io.StringIO("s\nn\n")
        try:
            rc, _, err = rodar("diagnostico")
        finally:
            sys.stdin = velho
        self.assertEqual(rc, 2)
        self.assertIn("as respostas acabaram antes da pergunta 3 de 10", err)
        self.assertNotIn("EOF when reading", err)

    def test_cli(self):
        rc, out, _ = rodar("diagnostico", "--respostas", "s,n,s,s,s,n,s,n,s,s")
        self.assertEqual(rc, 0)
        self.assertIn("NÍVEL: Confere ações e evidências", out)


class Cli(unittest.TestCase):
    def test_comandos_texto_mostram_fonte(self):
        for cmd in ("linha", "numeros", "riscos"):
            rc, out, _ = rodar(cmd)
            self.assertEqual(rc, 0)
            self.assertIn("consultado em 21/12/2026", out)

    def test_json(self):
        for cmd in ("linha", "numeros", "riscos", "monitor"):
            rc, out, _ = rodar(cmd, "--json")
            self.assertEqual(rc, 0)
            json.loads(out)


if __name__ == "__main__":
    unittest.main()
