"""Forma de uma parada da rota.

Cada parada lista o que dá para fazer NAQUELA visita. Baú, peça, luta,
cogumelo, missão, forma, Limit e troféu entram por id: o texto e a foto moram nas listas
próprias, e a caixa marcada é a mesma nas outras abas.
"""

from __future__ import annotations

# Tipos de aviso. "perdivel" fica sempre à vista, nunca atrás de spoiler.
TIPOS_DE_AVISO = ("perdivel", "atencao", "critical", "dica", "facil")


def baus(prefixo: str, *partes) -> list[str]:
    """baus("tt", (1, 3), 7) devolve tt1, tt2, tt3 e tt7."""
    saida: list[str] = []
    for parte in partes:
        inicio, fim = parte if isinstance(parte, tuple) else (parte, parte)
        saida += [f"{prefixo}{n}" for n in range(inicio, fim + 1)]
    return saida


def parada(id: str, fase: str, titulo: str, objetivo: str, *, avisos=(), passos=(),
           chefes=(), ganha=(), baus=(), pecas=(), lutas=(), cogumelos=(),
           missoes=(), gummi=(), trofeus=(), roxas=(), formas=(), summons=(),
           limites=(), orichalcum=(), puzzles=()) -> dict:
    return {
        "id": id, "fase": fase, "titulo": titulo, "objetivo": objetivo,
        "avisos": list(avisos),        # (tipo, texto)
        "passos": list(passos),        # (id curto, texto)
        "chefes": list(chefes),        # (nome, como vencer)
        "ganha": list(ganha),          # recompensas de história, texto
        "baus": list(baus), "pecas": list(pecas), "lutas": list(lutas),
        "cogumelos": list(cogumelos), "missoes": list(missoes),
        "gummi": list(gummi), "trofeus": list(trofeus),
        "roxas": list(roxas), "formas": list(formas), "summons": list(summons),
        "limites": list(limites), "orichalcum": list(orichalcum), "puzzles": list(puzzles),
    }


def ficha(id: str, nome: str, onde: str, *, meta="", quando="", exige="", como=(),
          premio="", grupo="", nota="") -> dict:
    """Item com caixa que não é baú nem peça: luta, cogumelo, missão ou copa."""
    return {
        "id": id, "nome": nome, "onde": onde, "meta": meta, "quando": quando,
        "exige": exige, "como": list(como), "premio": premio, "grupo": grupo, "nota": nota,
    }
