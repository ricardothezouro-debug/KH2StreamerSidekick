"""Entrada do plugin para o Streamer Sidekick."""

from __future__ import annotations

from dataclasses import dataclass

from . import guide_data


@dataclass(frozen=True)
class ModuleInfo:
    module_id: str
    title: str
    subtitle: str
    status: str
    accent: str


def module_info():
    from .progress import chaves_por_tipo
    from .storage import load_progress

    trofeus = chaves_por_tipo()["trofeu"]
    feitos = load_progress()
    dados = dict(
        module_id=guide_data.GUIDE_ID, title=guide_data.GAME_NAME, subtitle=guide_data.GAME_SUBTITLE,
        status=f"{sum(c in feitos for c in trofeus)}/{len(trofeus)} troféus", accent=guide_data.ACCENT)
    try:
        from streamer_sidekick.core.modules import ModuleInfo as DoSidekick  # type: ignore

        return DoSidekick(**dados)
    except (ImportError, TypeError):
        return ModuleInfo(**dados)


def help_text() -> str:
    from .paths import guide_dir_label

    return (
        "Guia de platina de KINGDOM HEARTS II FINAL MIX, versão de PS4, em português.\n\n"
        "A rota é uma lista só, na ordem em que você joga, em um save no Critical Mode. Abra a parada "
        "que vai jogar: ela mostra os passos, os baús e as peças daquela visita, com foto quando existe.\n\n"
        "Nenhum troféu é perdível no PS4. O que some no prólogo aparece com a marca PERDÍVEL. "
        "Antes do chefe final, abra a aba Porta final e confira a lista.\n\n"
        "Não vai jogar no Critical? A aba Mais fácil tem a ordem com duas zeradas.\n\n"
        f"O progresso fica em {guide_dir_label()}, fora da pasta do guia."
    )


def build_page(config=None):
    from .page import GuidePage

    return GuidePage()
