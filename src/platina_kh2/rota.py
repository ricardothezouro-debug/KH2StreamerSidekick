"""A rota inteira, na ordem em que se joga."""

from __future__ import annotations

from . import rota_1, rota_2, rota_3

PARADAS: list[dict] = rota_1.PARADAS + rota_2.PARADAS + rota_3.PARADAS
POR_ID: dict[str, dict] = {p["id"]: p for p in PARADAS}
FASES: list[str] = list(dict.fromkeys(p["fase"] for p in PARADAS))

# Listas de cada parada que apontam para itens com caixa própria.
LISTAS = ("roxas", "baus", "pecas", "formas", "summons", "limites", "lutas", "cogumelos", "missoes",
          "gummi", "orichalcum", "puzzles", "trofeus")


def parada_de(item_id: str) -> dict | None:
    """A parada que manda pegar ou fazer este item."""
    return _ONDE.get(item_id)


_ONDE: dict[str, dict] = {i: p for p in PARADAS for lista in LISTAS for i in p[lista]}
