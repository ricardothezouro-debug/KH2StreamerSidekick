"""A página abre, monta tudo, marca nos dois lugares e avisa quando a foto falha."""

from __future__ import annotations

import json

import pytest
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QLabel

from platina_kh2 import guide_data, image_loader, module, page, paths, portao_data, progress, rota, storage


@pytest.fixture
def pagina(monkeypatch):
    app = QApplication.instance() or QApplication([])

    def sem_rede(self, url, ok, falha):
        falha("sem rede no teste")

    monkeypatch.setattr(image_loader.ImageLoader, "carregar", sem_rede)
    storage.save_progress(set())
    storage.save_ui({})
    p = page.GuidePage()
    p.resize(1100, 860)
    p.show()
    for _ in range(3):  # a aba é montada num ciclo e o Qt a mostra no seguinte
        app.processEvents()
    yield p
    p.encerrar()
    p.deleteLater()
    app.processEvents()


def _abrir_tudo(p):
    for i in range(len(guide_data.ABAS)):
        p.abrir_aba(i)
    for dobra in p.findChildren(page.Dobra):
        dobra.abrir()
    QApplication.processEvents()


def test_pasta_de_dados_isolada():
    assert "kh2-guia-testes-" in paths.guide_dir_label()


def test_toda_aba_e_toda_dobra_abrem(pagina):
    _abrir_tudo(pagina)
    assert set(progress.todas()) == set(pagina._caixas), "Toda chave tem caixa em algum lugar"


def test_nenhum_texto_mostra_codigo(pagina):
    _abrir_tudo(pagina)
    for r in pagina.findChildren(QLabel):
        if "&#" in r.text() or "&amp;" in r.text() or "&quot;" in r.text():
            assert r.textFormat() == Qt.TextFormat.RichText, r.text()


def test_nao_saia_sem_visivel_com_a_parada_fechada(pagina):
    for parada, item in (("tt-3", "Orichalcum+ (3 de 7)"), ("aw-2", "Orichalcum+ (1 de 7)"), ("hb-2", "Skill Recipe")):
        cartao = pagina._paradas[parada]
        cartao.dobra.abrir(False)
        visiveis = [r.text() for r in cartao.quadro.findChildren(QLabel) if r.isVisibleTo(pagina)]
        assert any("NÃO SAIA SEM" in t and item in t for t in visiveis), parada


def test_marcar_em_um_lugar_marca_no_outro(pagina):
    _abrir_tudo(pagina)
    for chave in ("bau:tt30", "peca:sunset-22", "missao:cp-destino", "trofeu:rookie", "passo:formas.valor", "limit:lm-pride",
                  "luta:lt-zexion"):
        caixas = pagina._caixas[chave]
        assert len(caixas) >= 2, chave
        caixas[0].setChecked(True)
        assert all(c.isChecked() for c in caixas), chave
    gravado = json.loads((paths.guide_dir() / "progress.json").read_text(encoding="utf-8"))
    assert isinstance(gravado, list) and "bau:tt30" in gravado
    assert module.module_info().status == "1/51 troféus"
    caixas[0].setChecked(False)
    assert "luta:lt-zexion" not in storage.load_progress()


def test_perdivel_visivel_com_tudo_fechado(pagina):
    for _pid, _nome, _quando, parada, _fazer, _t in portao_data.PERDIVEIS:
        cartao = pagina._paradas[parada]
        cartao.dobra.abrir(False)
        visiveis = [r.text() for r in cartao.quadro.findChildren(QLabel) if r.isVisibleTo(pagina)]
        assert any("PERDÍVEL" in t for t in visiveis), parada


def test_continuar_abre_a_primeira_incompleta(pagina):
    pagina._trocar_tudo(set(progress.chaves_da_parada(rota.PARADAS[0])) | set(progress.chaves_da_parada(rota.PARADAS[1])))
    assert pagina._parada_atual() == rota.PARADAS[2]["id"]
    pagina.continuar()
    assert pagina._paradas[rota.PARADAS[2]["id"]].dobra.aberta


def test_busca(pagina):
    pagina.busca.setText("ultimate recipe")
    pagina._buscar()
    assert len(pagina._caixas["bau:tt39"]) == 1
    pagina.busca.setText("nada com esse nome")
    pagina._buscar()
    assert pagina._caixas["bau:tt39"] == []
    pagina.ir_para("tt-3")
    assert pagina._lista_rota.isVisibleTo(pagina) and not pagina._resultados.isVisibleTo(pagina)


def test_foto_que_falha_avisa(pagina):
    pagina.ir_para("tt-1")
    foto = pagina.findChildren(page.Foto)[0]
    assert foto.estado == "falhou" and "não carregou" in foto.text()


def test_spoilers_ficam_lembrados(pagina):
    pagina.botao_spoiler.click()
    assert storage.load_ui()["spoilers"] is True


def test_filtro_de_trofeu(pagina):
    pagina.abrir_aba([c for c, _n in guide_data.ABAS].index("trofeus"))
    pagina.filtro_trofeu.setCurrentIndex(pagina.filtro_trofeu.findData("Copas"))
    assert sum(not q.isHidden() for q, *_ in pagina._linhas_trofeu) == 8


def test_janela_estreita_nao_corta(pagina):
    pagina.resize(760, 700)
    pagina.ir_para("tt-1")
    QApplication.processEvents()
    grade = pagina.findChildren(page.Grade)[0]
    assert grade._colunas == 1


def test_modulo():
    info = module.module_info()
    assert info.module_id == guide_data.GUIDE_ID and info.accent == guide_data.ACCENT
    assert "PERDÍVEL" in module.help_text()
    tela = module.build_page()
    tela.encerrar()
