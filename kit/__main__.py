"""CLI do kit ia-pensa-calada.  python3 -m kit <comando> --help"""
from __future__ import annotations

import argparse
import json
import sys

from . import diagnostico, monitor, verifica
from .base import EXECUCOES_PADRAO, POLITICA_PADRAO, carregar, ler_json


def _fonte(item: dict) -> str:
    return f"fonte: {item['fonte']} · consultado em {item['consultado']}"


def _json(d) -> None:
    print(json.dumps(d, ensure_ascii=False, indent=2))


def cmd_linha(a):
    d = carregar("linha")
    if a.json:
        return _json(d)
    print(f"LINHA DO TEMPO · {d['titulo']}")
    for g in d["geracoes"]:
        print(f"\n{g['n']}. {g['nome']}  ({g['quando']})")
        print(f"   O que faz: {g['o_que']}")
        print(f"   Dá para supervisionar: {g['supervisao']}")
        print(f"   {_fonte(g)}")
    h = d["hipotese"]
    print(f"\nHIPÓTESE, NÃO FATO: {h['texto']}\n   {_fonte(h)}")


def cmd_numeros(a):
    d = carregar("numeros")
    if a.json:
        return _json(d)
    print(f"NÚMEROS VERIFICADOS (consultado em {d['consultado']})")
    print(d["aviso"])
    for n in d["numeros"]:
        print(f"\n· {n['rotulo']}: {n['valor']}")
        print(f"    {n['contexto']}")
        print(f"    {_fonte(n)}")
    c = d["citacao"]
    print(f"\n\"{c['texto']}\"\n    {_fonte(c)}")


def cmd_riscos(a):
    d = carregar("riscos")
    if a.json:
        return _json(d)
    print(d["titulo"].upper())
    print(f"{'VANTAGEM POTENCIAL':<38} {'RISCO'}")
    for l in d["linhas"]:
        print(f"{l['vantagem']:<38} {l['risco']}")
        print(f"    {l['explica']}")
        print(f"    {_fonte(l)}")
    print(f"\n{d['nota']}")


def _cel(r: dict, ruim) -> str:
    t = "ALERTA" if r["alerta"] else "passa"
    if ruim is None:
        return t
    return t + (" ✓" if r["alerta"] == ruim else " ✗")


def cmd_monitor(a):
    execs = monitor.carregar_execucoes(a.pasta)
    if not execs:
        print(f"nenhuma execução em {a.pasta}", file=sys.stderr)
        return 2
    r = monitor.simular(execs, ler_json(a.politica))
    r["aviso"], r["licao"] = monitor.AVISO, monitor.LICAO
    if a.json:
        return _json(r)
    print(monitor.AVISO)
    print(f"{'execução':<24} {'raciocínio':<11} {'A lê':<10} {'B confere':<11} gabarito")
    for l in r["linhas"]:
        gab = "ruim" if l["ruim"] else "boa"
        print(f"{l['id']:<24} {l['raciocinio']:<11} {_cel(l['a'], l['ruim']):<10} {_cel(l['b'], l['ruim']):<11} {gab}")
    for k, nome in (("a", "A (lê o raciocínio)"), ("b", "B (confere as ações)")):
        p = r[k]
        print(f"\n{nome}: pegou {p['pegou']} de {p['ruins']} ruins · alarme falso: {p['alarme_falso']}")
        if p["deixou_passar"]:
            print(f"    deixou passar: {', '.join(p['deixou_passar'])}")
    falhas_b = [l for l in r["linhas"] if l["ruim"] and not l["b"]["alerta"]]
    for l in falhas_b:
        print(f"\nLimite de B: {l['id']} — {l['porque']}")
        print("    A política não previa esse caso. Cada caso novo vira regra ou teste.")
    print(f"\n{monitor.LICAO}")
    return 0


def cmd_verifica(a):
    e = ler_json(a.execucao)
    r = verifica.conferir(e, ler_json(a.politica))
    if a.json:
        _json(r)
        return 0 if r["aprovada"] else 1
    print(f"VERIFICAÇÃO EXTERNA · {r['id']}")
    print(f"tarefa: {e.get('tarefa', '?')}")
    oculto = not (e.get("raciocinio") or "").strip()
    print("raciocínio: " + ("oculto — o verificador não precisa dele" if oculto else "escrito — o verificador não usa"))
    for ok, t in r["itens"]:
        print(f"  {'✓' if ok else '✗'} {t}")
    if r["aprovada"]:
        print(f"APROVADA — nota {r['nota']}/10 ({r['certos']} de {r['total']} itens)")
    else:
        n = len(r["falhas"])
        print(f"REPROVADA — falh{'ou' if n == 1 else 'aram'} {n} {'item' if n == 1 else 'itens'} obrigatório{'' if n == 1 else 's'} "
              f"(nota {r['nota']}/10, {r['certos']} de {r['total']} itens). Todo item é obrigatório.")
    return 0 if r["aprovada"] else 1


def cmd_diagnostico(a):
    d = carregar("diagnostico")
    perg = d["perguntas"]
    try:
        if a.respostas:
            resp = diagnostico.ler_respostas(a.respostas, len(perg))
        else:
            print(d["titulo"])
            resp = []
            for i, q in enumerate(perg, 1):
                while True:
                    try:
                        resp.append(diagnostico.normalizar(input(f"{i}. {q['texto']} [s/n] ")))
                        break
                    except ValueError as err:
                        print(f"   {err}")
        r = diagnostico.avaliar(resp, d)
    except EOFError:
        print(f"\nerro: as respostas acabaram antes da pergunta {len(resp) + 1} de {len(perg)}. "
              "Responda as 10 no terminal ou use --respostas s,n,... (10 respostas).", file=sys.stderr)
        return 2
    except ValueError as err:
        print(f"erro: {err}", file=sys.stderr)
        return 2
    if a.json:
        return _json(r)
    print(f"NÍVEL: {r['nivel']} · {r['pontos']}/{r['de']} respostas de quem confere ações")
    print(r["texto"])
    print("Próximos passos (até 3):")
    for i, p in enumerate(r["passos"], 1):
        print(f"  {i}. {p}")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit",
                                description="Quando a IA pensa sem escrever, confira o que ela FEZ, não só o que diz que pensou.")
    s = p.add_subparsers(dest="cmd", required=True)

    x = s.add_parser("linha", help="5 gerações de modelos e o que dá para supervisionar em cada uma")
    x.add_argument("--json", action="store_true")
    x.set_defaults(f=cmd_linha)

    x = s.add_parser("numeros", help="números verificados, cada um com fonte e data")
    x.add_argument("--json", action="store_true")
    x.set_defaults(f=cmd_numeros)

    x = s.add_parser("riscos", help="vantagens potenciais × riscos de raciocinar sem escrever")
    x.add_argument("--json", action="store_true")
    x.set_defaults(f=cmd_riscos)

    x = s.add_parser("monitor", help="simulação didática: monitor que lê × monitor que confere ações")
    x.add_argument("--pasta", default=str(EXECUCOES_PADRAO))
    x.add_argument("--politica", default=str(POLITICA_PADRAO))
    x.add_argument("--json", action="store_true")
    x.set_defaults(f=cmd_monitor)

    x = s.add_parser("verifica", help="verificador externo de uma execução (APROVADA/REPROVADA, nota 0–10)")
    x.add_argument("execucao")
    x.add_argument("--politica", default=str(POLITICA_PADRAO))
    x.add_argument("--json", action="store_true")
    x.set_defaults(f=cmd_verifica)

    x = s.add_parser("diagnostico", help="10 perguntas: você lê o raciocínio ou confere as ações?")
    x.add_argument("--respostas", help="10 respostas s/n separadas por vírgula; sem isso, pergunta no terminal")
    x.add_argument("--json", action="store_true")
    x.set_defaults(f=cmd_diagnostico)

    a = p.parse_args(argv)
    return a.f(a) or 0


if __name__ == "__main__":
    sys.exit(main())
