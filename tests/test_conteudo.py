"""Travas de conteúdo: contagem, id único, referência válida e aviso antes do corte."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

import pytest

from platina_kh2 import (bau_data, cogumelo_data, diario_data, formas_data, fotos, guide_data, gummi_data,
                         luta_data, missao_data, peca_data, portao_data, progress, rota, rota_base,
                         roxas_data, sintese_data, trofeu_data)

RAIZ = Path(__file__).resolve().parents[1]
PACOTE = RAIZ / "src" / "platina_kh2"

COM_FOTO = 142  # peças com foto
FONTE_DA_LISTA = {
    "baus": [b[0] for b in bau_data.BAUS],
    "pecas": [p[0] for p in peca_data.PECAS],
    "lutas": [x["id"] for x in luta_data.LUTAS],
    "cogumelos": [x["id"] for x in cogumelo_data.COGUMELOS],
    "missoes": [x["id"] for x in missao_data.MISSOES + missao_data.COPAS],
    "gummi": [x["id"] for x in gummi_data.GUMMI],
    "trofeus": [t[0] for t in trofeu_data.TROFEUS],
    "roxas": [b[0] for b in roxas_data.BAUS_ROXAS],
    "formas": [f[0] for f in formas_data.FORMAS],
    "limites": [x[0] for x in diario_data.LIMITS],
    "puzzles": [q[0] for q in peca_data.QUEBRA_CABECAS],
}


@pytest.mark.parametrize("lista,total", [("baus", 301), ("pecas", 144), ("lutas", 20), ("cogumelos", 13),
                                         ("missoes", 39), ("trofeus", 51), ("roxas", 16), ("formas", 5),
                                         ("limites", 21), ("puzzles", 6)])
def test_totais_do_jogo(lista, total):
    assert len(FONTE_DA_LISTA[lista]) == total


@pytest.mark.parametrize("lista", list(FONTE_DA_LISTA))
def test_cada_item_aparece_uma_vez_na_rota(lista):
    na_rota = Counter(i for p in rota.PARADAS for i in p[lista])
    assert set(na_rota) == set(FONTE_DA_LISTA[lista])
    assert [i for i, n in na_rota.items() if n > 1] == []
    assert len(set(FONTE_DA_LISTA[lista])) == len(FONTE_DA_LISTA[lista])


@pytest.mark.parametrize("tipo,itens,total", [
    ("orichalcum", sintese_data.ORICHALCUM_MAIS, 7), ("receita", sintese_data.RECEITAS, 16),
    ("summon", formas_data.SUMMONS, 4)])
def test_so_a_rota_ja_leva_a_tudo(tipo, itens, total):
    """Orichalcum+, receita e summon: cada um sai de uma parada só, com caixa nela."""
    assert len(itens) == total
    for iid, *_ in itens:
        chave = progress.chave(tipo, iid)
        donas = [p["id"] for p in rota.PARADAS if chave in progress.chaves_da_parada(p)]
        assert len(donas) == 1, (iid, donas)
        assert chave in progress.selos()


def test_orichalcum_mais_numerado_na_ordem_da_rota():
    caminho = [c for p in rota.PARADAS for c in progress.chaves_da_parada(p)]
    onde = [caminho.index(progress.chave("orichalcum", o[0])) for o in sintese_data.ORICHALCUM_MAIS]
    assert onde == sorted(onde)


def test_cada_caixa_da_rota_mora_em_uma_parada_so():
    todas = Counter(c for p in rota.PARADAS for c in progress.chaves_da_parada(p))
    assert [c for c, n in todas.items() if n > 1] == []


def test_formas_prontas_antes_das_pecas_que_pedem_o_pulo():
    """Uma volta por mundo só funciona se a forma vier antes de quem depende dela."""
    ordem = [p["id"] for p in rota.PARADAS]
    da_forma = {"High Jump": "fm-valor", "Aerial Dodge": "fm-master", "Glide": "fm-final", "Quick Run": "fm-wisdom"}
    pedidos = [(p[0], p[4], "pecas") for p in peca_data.PECAS]
    pedidos += [(m["id"], m["exige"], "missoes") for m in missao_data.MISSOES]
    for iid, exige, lista in pedidos:
        if "Valor Form" in exige:
            continue  # o pulo da própria forma já basta
        parada = next(i for i, p in enumerate(rota.PARADAS) if iid in p[lista])
        for habilidade, forma in da_forma.items():
            if habilidade in exige:
                pronta = next(i for i, p in enumerate(rota.PARADAS) if forma in p["formas"])
                assert pronta <= parada, (iid, exige, ordem[parada])


def test_cada_mundo_tem_uma_volta_so():
    assert len({p["id"] for p in rota.PARADAS if p["id"].startswith("volta-")}) == 11
    ordem = [p["id"] for p in rota.PARADAS]
    # quatro paradas dentro de Hollow Bastion em seguida: uma viagem só
    i = ordem.index("volta-hb")
    assert ordem[i:i + 4] == ["volta-hb", "volta-aw", "volta-sp", "cor"]
    assert ordem.index("copas-1") == ordem.index("volta-oc") + 1


def test_magnega_nao_e_pedida_antes_de_luxord():
    """No Final Mix ela só vem de Luxord, na parada tw-2."""
    ordem = [p["id"] for p in rota.PARADAS]
    for missao in missao_data.MISSOES:
        if "Magnega" in missao["exige"]:
            assert ordem.index(rota.parada_de(missao["id"])["id"]) > ordem.index("tw-2"), missao["id"]


def test_marcas_da_versao_1_0_0_continuam():
    antigas = {"passo:roxas-1.bau-r1", "passo:roxas-2.baus-terrace", "passo:formas.valor", "bau:tt30"}
    novas = progress.limpar_importado(sorted(antigas))
    assert novas == {"passo:roxas-1.bau-r1", "passo:formas.valor", "bau:tt30",
                     "roxas:rx6", "roxas:rx7", "roxas:rx8", "roxas:rx9"}
    assert progress.migrar(novas) == novas
    assert {i for ids in progress.PASSO_ANTIGO.values() for i in ids} == {f"rx{n}" for n in range(3, 15)}


def test_toda_forma_tem_lugar_para_subir():
    assert set(formas_data.FARM) == {f[0] for f in formas_data.FORMAS}
    for linhas in formas_data.FARM.values():
        for comeco in ("Melhor lugar:", "Como:", "Equipe:"):
            assert any(x.startswith(comeco) for x in linhas)


def test_trofeus_por_tier():
    assert Counter(t[2] for t in trofeu_data.TROFEUS) == trofeu_data.TOTAIS == {
        "platina": 1, "ouro": 2, "prata": 8, "bronze": 40}


def test_baus_e_mapas_por_mundo():
    por_mundo = Counter(b[0].rstrip("0123456789") for b in bau_data.BAUS)
    assert por_mundo == {sigla: n for sigla, _nome, n in bau_data.MUNDOS_BAUS}
    assert sum("Map" in b[1] for b in bau_data.BAUS) == diario_data.MAPAS_EM_BAU


def test_pecas_por_quebra_cabeca():
    por_puzzle = Counter(p[0].rsplit("-", 1)[0] for p in peca_data.PECAS)
    assert por_puzzle == {pid: n for pid, _nome, n, _premio in peca_data.QUEBRA_CABECAS}


def test_diario():
    assert (len(diario_data.REPORTS), len(diario_data.LIMITS), len(diario_data.LINKS)) == (13, 21, 25)


def test_blueprints_somam_40():
    grupos = sum(x["id"].endswith("-lv") for x in gummi_data.GUMMI) * 3
    premios = sum("Blueprint " in x["premio"] for x in gummi_data.GUMMI)
    tesouro = sum(x["nome"] == "Blueprint Kingdom" for x in gummi_data.GUMMI)
    assert 1 + grupos + premios + tesouro == gummi_data.BLUEPRINTS_TOTAL == 40  # 1 é a Highwind inicial


def test_todo_perdivel_tem_aviso_na_parada_ou_antes_do_corte():
    ordem = [p["id"] for p in rota.PARADAS]
    for _pid, nome, _quando, parada, _fazer, afeta_trofeu in portao_data.PERDIVEIS:
        assert parada in ordem, nome
        assert any(t == "perdivel" for t, _x in rota.POR_ID[parada]["avisos"]), nome
        assert afeta_trofeu is False, "O veredito diz que nenhum troféu é perdível no PS4"
    com_aviso = {p["id"] for p in rota.PARADAS if any(t == "perdivel" for t, _x in p["avisos"])}
    assert com_aviso == {x[3] for x in portao_data.PERDIVEIS}


def test_orichalcum_mais_antes_da_ultima():
    """A Ultima Weapon gasta os sete, então todos têm de sair até a parada da síntese."""
    ordem = [p["id"] for p in rota.PARADAS]
    sintese = ordem.index("pos-sintese")
    for oid, *_ in sintese_data.ORICHALCUM_MAIS:
        tipo, _s, alvo = progress.chave("orichalcum", oid).partition(":")
        lista = {"bau": "baus", "missao": "missoes"}.get(tipo)
        if lista:
            assert ordem.index(next(p["id"] for p in rota.PARADAS if alvo in p[lista])) < sintese, oid


def test_porta_final_avisada_antes():
    ordem = [p["id"] for p in rota.PARADAS]
    antes = " ".join(x for _t, x in rota.POR_ID["tw-2"]["avisos"])
    assert "Porta final" in antes and ordem.index("tw-2") + 1 == ordem.index("final")
    assert any("TODOS os mundos" in x for _t, x in rota.POR_ID["final"]["avisos"])
    # todos os mundos fecham antes do final
    fim = ordem.index("final")
    for parada in ("aw-2", "sp-2", "tt-3", "atlantica", "pl-2", "ht-2", "ag-2", "pr-2", "oc-2", "bc-2", "lod-2"):
        assert ordem.index(parada) < fim
    texto = " ".join(t for _i, t, _p in portao_data.PORTA)
    for mundo in ("Atlantica", "100 Acre Wood", "Space Paranoids", "Agrabah", "Pride Lands", "Port Royal"):
        assert mundo in texto


def test_ids_e_chaves():
    assert len(rota.POR_ID) == len(rota.PARADAS)
    for parada in rota.PARADAS:
        passos = [pid for pid, _t in parada["passos"]]
        assert len(set(passos)) == len(passos), parada["id"]
        for tipo, _texto in parada["avisos"]:
            assert tipo in rota_base.TIPOS_DE_AVISO
        for chave in passos + [parada["id"]]:
            assert re.fullmatch(r"[a-z0-9-]+", chave), chave
    conhecidas = set(progress.todas())
    # apelido de baú, luta, missão e quebra-cabeça tem de apontar para item que existe
    proprias = {f"{tipo}:{i}" for tipo, chaves in progress.chaves_por_tipo().items() for i in
                [c.split(":", 1)[1] for c in chaves if c.startswith(tipo + ":")]}
    herdadas = {v for (tipo, _i), v in progress.APELIDO.items() if tipo in ("forma", "roxas")}
    assert set(progress.APELIDO.values()) - herdadas <= proprias <= conhecidas
    assert len(set(progress.APELIDO.values())) == len(progress.APELIDO)
    passos = {f"passo:{p['id']}.{pid}" for p in rota.PARADAS for pid, _t in p["passos"]}
    assert not herdadas & passos and not set(progress.PASSO_ANTIGO) & passos


def test_apelidos_apontam_para_a_mesma_coisa():
    baus = {b[0]: b for b in bau_data.BAUS}
    for rid, nome, _onde in sintese_data.RECEITAS:
        chave = progress.chave("receita", rid)
        if chave.startswith("bau:"):
            assert baus[chave[4:]][1] == nome
        elif chave.startswith("luta:"):
            ficha = next(x for x in luta_data.LUTAS if x["id"] == chave[5:])
            assert nome in ficha["premio"]
    for oid, *_ in sintese_data.ORICHALCUM_MAIS:
        chave = progress.chave("orichalcum", oid)
        if chave.startswith("bau:"):
            assert baus[chave[4:]][1] == "Orichalcum+"
    assert len(sintese_data.ORICHALCUM_MAIS) == 7
    assert [f[0] for f in formas_data.FORMAS] == ["fm-valor", "fm-wisdom", "fm-limit", "fm-master", "fm-final"]


def test_fotos():
    sem_foto = [i for i in FONTE_DA_LISTA["baus"] if not fotos.foto_de(i)[0]]
    assert sem_foto == ["hb46"]  # só aparece depois das 13 lutas de dados
    todos = set(FONTE_DA_LISTA["baus"] + FONTE_DA_LISTA["pecas"])
    assert set(fotos.ARQUIVOS) | set(fotos.KHGUIDES) | set(fotos.KHDATABASE) | set(fotos.FOTO_VIZINHA) <= todos
    donos = [i for d in (fotos.ARQUIVOS, fotos.KHGUIDES, fotos.KHDATABASE, fotos.FOTO_VIZINHA) for i in d]
    assert len(set(donos)) == len(donos), "Cada item tem uma foto só"
    # número travado: foto que some da lista derruba o teste
    assert sum(bool(fotos.foto_de(i)[0]) for i in FONTE_DA_LISTA["pecas"]) == COM_FOTO
    assert all(fotos.foto_de(b[0])[0] for b in roxas_data.BAUS_ROXAS)
    for item in fotos.EXTRAS:
        url, legenda = fotos.foto_de(item)
        assert url and legenda, item


def test_abas_citadas_existem():
    nomes = {nome for _c, nome in guide_data.ABAS}
    for arquivo in PACOTE.glob("*_data.py"):
        _conferir_abas(arquivo, nomes)
    for arquivo in PACOTE.glob("rota*.py"):
        _conferir_abas(arquivo, nomes)


def _conferir_abas(arquivo: Path, nomes: set[str]) -> None:
    for trecho in re.findall(r"\baba ([A-ZÀ-Ú][^\"]{0,20})", arquivo.read_text(encoding="utf-8")):
        assert any(trecho.startswith(n) for n in nomes), f"{arquivo.name}: aba {trecho}"


def test_sem_travessao_em_nada_que_se_le():
    arquivos = [p for p in PACOTE.glob("*.py") if p.name != "topbar.py"]
    arquivos += [RAIZ / "README.md", RAIZ / "SOURCES.md", RAIZ / "platinas-entry.json"]
    for arquivo in arquivos:
        texto = arquivo.read_text(encoding="utf-8")
        assert "\u2014" not in texto and "\u2013" not in texto, arquivo.name


def test_so_pyside_e_biblioteca_padrao():
    import sys

    livres = set(sys.stdlib_module_names) | {"PySide6", "streamer_sidekick", "certifi"}
    for arquivo in PACOTE.glob("*.py"):
        for modulo in re.findall(r"^\s*(?:from|import) ([A-Za-z_]\w*)", arquivo.read_text(encoding="utf-8"), re.M):
            assert modulo in livres, f"{arquivo.name}: {modulo}"


def test_importar_progresso():
    assert progress.limpar_importado({"bau:tt1": True, "bau:tt2": False, "xx": True}) == {"bau:tt1"}
    assert progress.limpar_importado(["bau:tt1", 3, "nada"]) == {"bau:tt1"}
    assert progress.limpar_importado("bau:tt1") == set()
