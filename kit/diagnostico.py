"""Diagnóstico de 10 perguntas sim/não: sua supervisão depende de ler o raciocínio ou de conferir ações?"""
from __future__ import annotations

from .base import carregar

SIM = ("s", "sim", "y", "yes")
NAO = ("n", "nao", "não", "no")


def normalizar(resposta: str) -> str:
    r = resposta.strip().lower()
    if r in SIM:
        return "s"
    if r in NAO:
        return "n"
    raise ValueError(f"resposta inválida: {resposta!r} (use s ou n)")


def ler_respostas(texto: str, total: int) -> list[str]:
    partes = [p for p in texto.split(",") if p.strip()]
    if len(partes) != total:
        raise ValueError(f"são {total} respostas, vieram {len(partes)}")
    return [normalizar(p) for p in partes]


def avaliar(respostas: list[str], dados: dict | None = None) -> dict:
    d = dados or carregar("diagnostico")
    perg = d["perguntas"]
    if len(respostas) != len(perg):
        raise ValueError(f"são {len(perg)} respostas, vieram {len(respostas)}")
    pontos, faltam = 0, []
    for q, r in zip(perg, respostas):
        if r == q["bom"]:
            pontos += 1
        else:
            faltam.append(q)
    nivel = [n for n in d["niveis"] if pontos >= n["min"]][-1]
    passos = [q["passo"] for q in faltam[:3]]
    if not passos:
        passos = ["Revise a política a cada caso novo e mantenha os testes rodando."]
    return {"pontos": pontos, "de": len(perg), "nivel": nivel["nome"], "texto": nivel["texto"],
            "passos": passos, "faltam": [q["id"] for q in faltam]}
