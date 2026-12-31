"""Chaves de progresso. Uma coisa do jogo tem uma chave só, em qualquer aba."""

from __future__ import annotations

from functools import lru_cache

from . import (bau_data, cogumelo_data, diario_data, formas_data, gummi_data, luta_data, missao_data,
               peca_data, portao_data, rota, roxas_data, sintese_data, trofeu_data)

# Item que já existe em outra lista usa a chave de lá.
APELIDO = {
    ("receita", "rc-mega"): "bau:bc5", ("receita", "rc-star"): "bau:dc2",
    ("receita", "rc-recovery"): "bau:lod7", ("receita", "rc-queen"): "bau:lod19",
    ("receita", "rc-skill"): "bau:hb13", ("receita", "rc-moon"): "bau:hb15",
    ("receita", "rc-king"): "bau:pr17", ("receita", "rc-guard"): "bau:aw15",
    ("receita", "rc-style"): "bau:aw20", ("receita", "rc-ultimate"): "bau:tt39",
    ("receita", "rc-shadows"): "luta:lt-zexion", ("receita", "rc-thunder"): "luta:lt-larxene",
    ("receita", "rc-strength"): "luta:lt-lexaeus", ("receita", "rc-eternal"): "luta:lt-marluxia",
    ("receita", "rc-road"): "luta:lt-vexen", ("receita", "rc-rare"): "puzzle:duality",
    ("orichalcum", "om-1"): "bau:tt30", ("orichalcum", "om-2"): "bau:sp14", ("orichalcum", "om-3"): "bau:tw9",
    ("orichalcum", "om-4"): "passo:atlantica.cap5", ("orichalcum", "om-5"): "passo:aw-2.colina",
    ("orichalcum", "om-6"): "missao:cp-destino",
    ("summon", "sm-stitch"): "bau:hb14", ("summon", "sm-peter"): "bau:pr15",
    ("forma", "fm-valor"): "passo:formas.valor", ("forma", "fm-wisdom"): "passo:formas.wisdom",
    ("forma", "fm-limit"): "passo:formas.limit", ("forma", "fm-master"): "passo:formas.master",
    ("forma", "fm-final"): "passo:formas.final",
    ("roxas", "rx1"): "passo:roxas-1.bau-r1", ("roxas", "rx2"): "passo:roxas-1.bau-r2",
    ("roxas", "rx15"): "passo:roxas-3.biblioteca", ("roxas", "rx16"): "passo:roxas-3.bau16",
}
# Na 1.0.0 um passo só valia por vários baús de Roxas. Quem já marcou não perde a marca.
PASSO_ANTIGO = {
    "passo:roxas-2.baus-central": ("rx3", "rx4", "rx5"),
    "passo:roxas-2.baus-terrace": ("rx6", "rx7", "rx8", "rx9"),
    "passo:roxas-3.jantar": ("rx10", "rx11"),
    "passo:roxas-3.foyer": ("rx12", "rx13", "rx14"),
}
# Lista da parada -> tipo da chave
TIPO_DA_LISTA = {"baus": "bau", "pecas": "peca", "lutas": "luta", "cogumelos": "cogumelo",
                 "missoes": "missao", "gummi": "gummi", "trofeus": "trofeu", "roxas": "roxas",
                 "formas": "forma", "summons": "summon", "limites": "limit",
                 "orichalcum": "orichalcum", "puzzles": "puzzle"}


def chave(tipo: str, id: str) -> str:
    return APELIDO.get((tipo, id), f"{tipo}:{id}")


def chaves_da_parada(parada: dict) -> list[str]:
    saida = [chave("passo", f"{parada['id']}.{pid}") for pid, _texto in parada["passos"]]
    for lista, tipo in TIPO_DA_LISTA.items():
        saida += [chave(tipo, i) for i in parada[lista]]
    return saida


@lru_cache(maxsize=1)
def chaves_por_tipo() -> dict[str, tuple[str, ...]]:
    tipos = {
        "bau": [b[0] for b in bau_data.BAUS],
        "peca": [p[0] for p in peca_data.PECAS],
        "luta": [x["id"] for x in luta_data.LUTAS],
        "cogumelo": [x["id"] for x in cogumelo_data.COGUMELOS],
        "missao": [x["id"] for x in missao_data.MISSOES + missao_data.COPAS],
        "gummi": [x["id"] for x in gummi_data.GUMMI],
        "trofeu": [x[0] for x in trofeu_data.TROFEUS],
        "passo": [f"{p['id']}.{pid}" for p in rota.PARADAS for pid, _t in p["passos"]],
        "report": [x[0] for x in diario_data.REPORTS],
        "limit": [x[0] for x in diario_data.LIMITS],
        "puzzle": [q[0] for q in peca_data.QUEBRA_CABECAS],
        "receita": [x[0] for x in sintese_data.RECEITAS],
        "orichalcum": [x[0] for x in sintese_data.ORICHALCUM_MAIS],
        "forma": [x[0] for x in formas_data.FORMAS],
        "summon": [x[0] for x in formas_data.SUMMONS],
        "porta": [x[0] for x in portao_data.PORTA],
        "roxas": [x[0] for x in roxas_data.BAUS_ROXAS],
    }
    return {tipo: tuple(chave(tipo, i) for i in ids) for tipo, ids in tipos.items()}


@lru_cache(maxsize=1)
def todas() -> tuple[str, ...]:
    return tuple(dict.fromkeys(c for grupo in chaves_por_tipo().values() for c in grupo))


def migrar(feitos: set[str]) -> set[str]:
    """Troca a marca de um passo antigo pelas caixas que ficaram no lugar dele."""
    saida = set(feitos)
    for antigo in saida & set(PASSO_ANTIGO):
        saida.discard(antigo)
        saida |= {chave("roxas", i) for i in PASSO_ANTIGO[antigo]}
    return saida


@lru_cache(maxsize=1)
def selos() -> dict[str, str]:
    """O que torna um baú, uma luta ou um passo especial: Orichalcum+, receita ou summon."""
    saida = {}
    for n, (oid, *_resto) in enumerate(sintese_data.ORICHALCUM_MAIS, 1):
        saida[chave("orichalcum", oid)] = f"Orichalcum+ ({n} de 7)"
    for rid, nome, _onde in sintese_data.RECEITAS:
        saida[chave("receita", rid)] = f"receita {nome}"
    for sid, nome, item, _onde in formas_data.SUMMONS:
        saida[chave("summon", sid)] = f"summon {nome} ({item})"
    return saida


def limpar_importado(bruto) -> set[str]:
    """Aceita a lista de chaves ou {chave: true}. Chave desconhecida fica de fora."""
    if isinstance(bruto, dict):
        bruto = [k for k, v in bruto.items() if v]
    if not isinstance(bruto, (list, tuple, set)):
        return set()
    return migrar({x for x in bruto if isinstance(x, str)}) & set(todas())
