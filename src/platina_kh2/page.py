"""A página do guia."""

from __future__ import annotations

import html
import json
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QFileDialog, QFrame, QHBoxLayout, QLabel, QLineEdit, QMessageBox,
    QProgressBar, QPushButton, QScrollArea, QStackedWidget, QVBoxLayout, QWidget,
)

from . import (bau_data, cogumelo_data, diario_data, facil_data, formas_data, guide_data, gummi_data,
               luta_data, missao_data, peca_data, portao_data, progress, rota, roxas_data, sintese_data, trofeu_data)
from .cores import TIER, cor
from .fotos import foto_de
from .image_loader import ImageLoader
from .paths import guide_dir_label
from .storage import load_progress, load_ui, save_progress, save_ui
from .topbar import InfoCorner, TopBar
from .widgets import CaixaMarcar, Dobra, Foto, Grade, Lupa, etiqueta, painel, rotulo

BAU = {b[0]: b for b in bau_data.BAUS}
PECA = {p[0]: p for p in peca_data.PECAS}
PUZZLE = {q[0]: q for q in peca_data.QUEBRA_CABECAS}
FICHA = {x["id"]: x for x in luta_data.LUTAS + cogumelo_data.COGUMELOS + missao_data.MISSOES
         + missao_data.COPAS + gummi_data.GUMMI}
TROFEU = {t[0]: t for t in trofeu_data.TROFEUS}
ROXAS = {b[0]: b for b in roxas_data.BAUS_ROXAS}
FORMA = {f[0]: f for f in formas_data.FORMAS}
SUMMON = {s[0]: s for s in formas_data.SUMMONS}
LIMIT = {x[0]: x for x in diario_data.LIMITS}
ORICHALCUM = {o[0]: o for o in sintese_data.ORICHALCUM_MAIS}
MUNDO_DO_BAU = {sigla: nome for sigla, nome, _n in bau_data.MUNDOS_BAUS}

AVISO = {"perdivel": ("PERDÍVEL", "warning"), "atencao": ("ATENÇÃO", "danger"),
         "critical": ("NO CRITICAL", "primary"), "dica": ("DICA", "ink-muted"),
         "facil": ("MAIS FÁCIL", "success")}
MAX_RESULTADOS = 40


def esc(texto) -> str:
    return html.escape(str(texto or ""))


def sem_acento(texto: str) -> str:
    partes = unicodedata.normalize("NFD", texto)
    return "".join(c for c in partes if not unicodedata.combining(c)).lower()


def nome_da_peca(pid: str) -> str:
    puzzle, numero = pid.rsplit("-", 1)
    return f"{PUZZLE[puzzle][1]} {numero}"


def selo_de(tipo: str, id: str) -> list[str]:
    selo = progress.selos().get(progress.chave(tipo, id))
    return [f"Importante: {selo}"] if selo else []


def descrever(tipo: str, id: str) -> tuple[str, list[str]]:
    """(nome, linhas) de qualquer item que a rota manda pegar."""
    if tipo == "bau":
        _id, item, sala, onde = BAU[id]
        return f"{item}", [sala, onde] + selo_de(tipo, id)
    if tipo == "roxas":
        _id, item, sala, onde = ROXAS[id]
        return f"Baú de Roxas {id[2:]}: {item}", [sala, onde]
    if tipo == "forma":
        _id, nome, onde, como, exp, dom, drive = FORMA[id]
        return f"{nome} no LV7", [
            f"Ganha em: {onde}", f"Sobe com: {como}. Total até o LV7: {exp} pontos.",
            f"Sora aprende: {dom}. Gasta {drive} barras de Drive.", *formas_data.FARM[id]]
    if tipo == "summon":
        _id, nome, item, onde = SUMMON[id]
        return f"Summon {nome}", [f"{item}. {onde}"]
    if tipo == "limit":
        _id, nome, onde = LIMIT[id]
        return f"Limit {nome}", [onde]
    if tipo == "orichalcum":
        _id, nome, onde = ORICHALCUM[id]
        numero = list(ORICHALCUM).index(id) + 1
        return f"Orichalcum+ {numero} de 7: {nome}", [onde]
    if tipo == "puzzle":
        _id, nome, total, premio = PUZZLE[id]
        return f"{nome} montado", [f"{total} peças. Prêmio: {premio}"]
    if tipo == "peca":
        _id, _mundo, sala, onde, exige = PECA[id]
        return f"Peça {nome_da_peca(id)}", [sala, onde] + ([f"Precisa de: {exige}"] if exige else [])
    if tipo == "trofeu":
        _id, nome, tier, _grupo, pede = TROFEU[id]
        return f"Troféu {nome}", [f"{tier.capitalize()}. {pede}"]
    f = FICHA[id]
    linhas = [f["onde"]]
    for rot, campo in (("Meta", "meta"), ("Quando", "quando"), ("Precisa de", "exige")):
        if f[campo]:
            linhas.append(f"{rot}: {f[campo]}")
    linhas += f["como"]
    if f["premio"]:
        linhas.append(f"Prêmio: {f['premio']}")
    if f["nota"]:
        linhas.append(f"Fontes: {f['nota']}")
    return f["nome"], linhas


class Parada:
    """Cartão de uma parada. Aviso de perdível fica visível mesmo fechado."""

    def __init__(self, pagina: "GuidePage", numero: int, dados: dict) -> None:
        # O tema do Sidekick só pinta QFrame puro com este nome, não subclasse.
        self.quadro, caixa = painel()
        self.dados = dados
        self.chaves = progress.chaves_da_parada(dados)
        caixa.setSpacing(6)
        self.dobra = Dobra(f"{numero}. {dados['titulo']}", lambda c: pagina._montar_parada(self, c))
        caixa.addWidget(self.dobra.botao)
        objetivo = rotulo(esc(dados["objetivo"]), "Muted")
        objetivo.setContentsMargins(26, 0, 0, 0)
        caixa.addWidget(objetivo)
        levar = [progress.selos()[c] for c in self.chaves if c in progress.selos()]
        if levar:
            linha = rotulo(f"<span style='color:{cor('primary')};font-weight:700'>NÃO SAIA SEM</span>  "
                           f"{esc(', '.join(levar))}.")
            linha.setContentsMargins(26, 2, 0, 2)
            caixa.addWidget(linha)
        for tipo, texto in dados["avisos"]:
            if tipo == "perdivel":
                caixa.addWidget(pagina._aviso(tipo, texto))
        caixa.addWidget(self.dobra)


class GuidePage(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._feitos = load_progress()
        self._ui = load_ui()
        self._caixas: dict[str, list[CaixaMarcar]] = {}
        self._contas: list[tuple[QLabel, list[str]]] = []
        self._paradas: dict[str, Parada] = {}
        self._dobras_spoiler: list[Dobra] = []
        self._linhas_trofeu: list[tuple[QWidget, str, str, str]] = []
        self._montadas: set[int] = set()
        self._spoilers = bool(self._ui.get("spoilers", False))
        self.fotos = ImageLoader(self)

        fora = QVBoxLayout(self)
        fora.setContentsMargins(0, 0, 22, 0)
        fora.setSpacing(12)
        self._montar_topo()
        self.top = TopBar(self, title=self._titulo, header=self._cabecalho, progress=self._progresso,
                          nav=self._abas, bar=self.barra, pills=self._pilulas,
                          load_ui=lambda: self._ui, save_ui=self._guardar_ui)
        fora.addWidget(self.top.widget)
        self.pilha = QStackedWidget()
        for _aba in guide_data.ABAS:
            vazio = QWidget()
            QVBoxLayout(vazio).setContentsMargins(0, 0, 0, 0)
            self.pilha.addWidget(vazio)
        fora.addWidget(self.pilha, 1)
        fora.addWidget(InfoCorner(f"{guide_data.RODAPE} Progresso salvo em {guide_dir_label()}"))
        self.lupa = Lupa(self)
        self._atualizar()
        QTimer.singleShot(0, self, lambda: self.abrir_aba(self.pilha.currentIndex()))

    # ------------------------------------------------------------------ vida
    def encerrar(self) -> None:
        """O Sidekick chama antes de destruir a página."""
        self.fotos.encerrar()

    def closeEvent(self, evento) -> None:  # noqa: N802
        self.encerrar()
        super().closeEvent(evento)

    def _guardar_ui(self, prefs: dict) -> None:
        self._ui = dict(prefs)
        save_ui(self._ui)

    # ------------------------------------------------------------------ topo
    def _montar_topo(self) -> None:
        self._titulo = rotulo(guide_data.GAME_NAME, "PageTitle")

        self._cabecalho = QWidget()
        coluna = QVBoxLayout(self._cabecalho)
        coluna.setContentsMargins(0, 0, 0, 0)
        coluna.setSpacing(10)
        coluna.addWidget(rotulo(guide_data.INTRO, "Muted"))
        coluna.addWidget(rotulo("  ·  ".join(guide_data.HERO), "Muted"))
        linha = QHBoxLayout()
        linha.setSpacing(8)
        self.botao_spoiler = QPushButton()
        self.botao_spoiler.setObjectName("GhostButton")
        self.botao_spoiler.clicked.connect(self._virar_spoilers)
        linha.addWidget(self.botao_spoiler)
        for texto, nome, acao in (("Exportar progresso", "GhostButton", self._exportar),
                                  ("Importar progresso", "GhostButton", self._importar),
                                  ("Apagar marcações", "DangerButton", self._apagar)):
            botao = QPushButton(texto)
            botao.setObjectName(nome)
            botao.clicked.connect(acao)
            linha.addWidget(botao)
        linha.addStretch(1)
        coluna.addLayout(linha)
        self._texto_spoiler()

        self._progresso = QWidget()
        linha = QHBoxLayout(self._progresso)
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(8)
        self.barra = QProgressBar()
        self.barra.setTextVisible(False)
        self.barra.setStyleSheet(
            f"QProgressBar{{background:{cor('sunken')};border:1px solid {cor('hairline-strong')};"
            "border-radius:2px;min-height:14px;max-height:14px}"
            f"QProgressBar::chunk{{background:{cor('primary')}}}")
        linha.addWidget(self.barra, 1)
        self._pilulas = []
        for _ in range(4):
            pilula = rotulo("", "StatusPill", quebra=False)
            self._pilulas.append(pilula)
            linha.addWidget(pilula, 0)

        self._abas = QWidget()
        linha = QHBoxLayout(self._abas)
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(4)
        self._abas.setStyleSheet(
            f"QPushButton#AbaDoGuia{{background:transparent;border:0;border-bottom:2px solid {cor('hairline')};"
            f"border-radius:0;padding:8px 4px;color:{cor('ink-muted')};font-weight:600}}"
            f"QPushButton#AbaDoGuia:hover{{color:{cor('ink')};border-bottom-color:{cor('control-border')}}}"
            f"QPushButton#AbaDoGuia:focus{{color:{cor('ink')};border-bottom-color:{cor('control-border')}}}"
            f"QPushButton#AbaDoGuia:checked{{color:{cor('ink')};border-bottom-color:{cor('primary')}}}")
        self._botoes_aba: list[QPushButton] = []
        for i, (_chave, nome) in enumerate(guide_data.ABAS):
            botao = QPushButton(nome)
            botao.setObjectName("AbaDoGuia")
            botao.setCheckable(True)
            botao.setCursor(Qt.CursorShape.PointingHandCursor)
            botao.clicked.connect(lambda _=False, n=i: self.abrir_aba(n))
            linha.addWidget(botao, 1)
            self._botoes_aba.append(botao)

    def abrir_aba(self, indice: int) -> None:
        for i, botao in enumerate(self._botoes_aba):
            botao.setChecked(i == indice)
        self._montar_aba(indice)
        self.pilha.setCurrentIndex(indice)

    def _montar_aba(self, indice: int) -> None:
        if indice in self._montadas:
            return
        self._montadas.add(indice)
        miolo = QWidget()
        coluna = QVBoxLayout(miolo)
        coluna.setContentsMargins(0, 0, 12, 0)
        coluna.setSpacing(12)
        getattr(self, f"_aba_{guide_data.ABAS[indice][0]}")(coluna)
        coluna.addStretch(1)
        rolagem = QScrollArea()
        rolagem.setObjectName("PageScroll")
        rolagem.setWidgetResizable(True)
        rolagem.setFrameShape(QFrame.Shape.NoFrame)
        rolagem.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        rolagem.setWidget(miolo)
        self.pilha.widget(indice).layout().addWidget(rolagem)
        self._atualizar()

    # --------------------------------------------------------------- spoilers
    def _texto_spoiler(self) -> None:
        self.botao_spoiler.setText("Esconder spoilers" if self._spoilers else "Mostrar spoilers")

    def _virar_spoilers(self) -> None:
        self._spoilers = not self._spoilers
        self._texto_spoiler()
        self._guardar_ui({**self._ui, "spoilers": self._spoilers})
        for dobra in self._dobras_spoiler:
            dobra.abrir(self._spoilers)

    def _dobra_spoiler(self, titulo: str, montar) -> QWidget:
        """Dobra com a etiqueta SPOILER do lado. Perdível nunca passa por aqui."""
        dobra = Dobra(titulo, montar)
        dobra.botao.layout().insertWidget(1, etiqueta("SPOILER", "ink-faint"))
        self._dobras_spoiler.append(dobra)
        dobra.abrir(self._spoilers)
        return dobra

    # -------------------------------------------------------------- progresso
    def _caixa(self, chave: str, texto_html: str, nome: str) -> CaixaMarcar:
        caixa = CaixaMarcar(texto_html, nome)
        caixa.setChecked(chave in self._feitos)
        caixa.toggled.connect(lambda marcada, c=chave: self._marcar(c, marcada))
        self._caixas.setdefault(chave, []).append(caixa)
        return caixa

    def _marcar(self, chave: str, marcada: bool) -> None:
        self._feitos.add(chave) if marcada else self._feitos.discard(chave)
        self._espelhar(chave)
        if save_progress(self._feitos) is False:
            self._pilulas[0].setText("Não consegui salvar o progresso")
            return
        self._atualizar()

    def _espelhar(self, chave: str) -> None:
        for caixa in self._caixas.get(chave, []):
            caixa.blockSignals(True)
            caixa.setChecked(chave in self._feitos)
            caixa.blockSignals(False)

    def _quantos(self, chaves) -> int:
        return sum(c in self._feitos for c in chaves)

    def _contar(self, etiqueta_conta: QLabel, chaves: list[str]) -> None:
        self._contas.append((etiqueta_conta, list(chaves)))
        etiqueta_conta.setText(f"{self._quantos(chaves)}/{len(chaves)}")

    def _atualizar(self) -> None:
        todas = progress.todas()
        feitas = self._quantos(todas)
        self.barra.setRange(0, len(todas))
        self.barra.setValue(feitas)
        tipos = progress.chaves_por_tipo()
        textos = [f"{feitas}/{len(todas)} no total"]
        for tipo, nome in (("trofeu", "troféus"), ("bau", "baús"), ("peca", "peças")):
            textos.append(f"{self._quantos(tipos[tipo])}/{len(tipos[tipo])} {nome}")
        for pilula, texto in zip(self._pilulas, textos):
            pilula.setText(texto)
        for conta, chaves in self._contas:
            feitas = self._quantos(chaves)
            conta.setText("completo" if chaves and feitas == len(chaves) else f"{feitas}/{len(chaves)}")
        if self._linhas_trofeu:
            self._filtrar_trofeus()
        if hasattr(self, "top"):
            self.top.sync()

    def _trocar_tudo(self, feitos: set[str]) -> None:
        self._feitos = set(feitos)
        for chave in self._caixas:
            self._espelhar(chave)
        save_progress(self._feitos)
        self._atualizar()

    def _exportar(self) -> None:
        destino, _ = QFileDialog.getSaveFileName(self, "Exportar progresso", "kh2-platina-progresso.json",
                                                 "JSON (*.json)")
        if not destino:
            return
        dados = {"guide": guide_data.GUIDE_ID, "version": 1,
                 "exportedAt": datetime.now(timezone.utc).isoformat(), "done": sorted(self._feitos)}
        try:
            Path(destino).write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError as erro:
            QMessageBox.warning(self, "Exportar progresso", f"Não consegui salvar o arquivo: {erro}")

    def _importar(self) -> None:
        origem, _ = QFileDialog.getOpenFileName(self, "Importar progresso", "", "JSON (*.json)")
        if not origem:
            return
        try:
            dados = json.loads(Path(origem).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            QMessageBox.warning(self, "Importar progresso", "Não consegui ler esse arquivo.")
            return
        novos = progress.limpar_importado(dados.get("done", dados) if isinstance(dados, dict) else dados)
        if not novos:
            QMessageBox.warning(self, "Importar progresso",
                                "Esse arquivo não tem marcações deste guia. Nada mudou.")
            return
        self._trocar_tudo(novos)

    def _apagar(self) -> None:
        resposta = QMessageBox.question(self, "Apagar marcações",
                                        "Apagar todas as marcações deste guia? Não dá para desfazer.")
        if resposta == QMessageBox.StandardButton.Yes:
            self._trocar_tudo(set())

    # ----------------------------------------------------------- peças comuns
    def _aviso(self, tipo: str, texto: str) -> QWidget:
        nome, nome_da_cor = AVISO[tipo]
        lbl = rotulo(f"<span style='color:{cor(nome_da_cor)};font-weight:700'>{nome}</span>  {esc(texto)}")
        lbl.setContentsMargins(26, 2, 0, 2)
        return lbl

    def _pontos(self, coluna: QVBoxLayout, linhas, nome: str = "") -> None:
        for linha in linhas:
            coluna.addWidget(rotulo(f"• {esc(linha)}", nome))

    def _secao(self, coluna: QVBoxLayout, titulo: str, linhas=()) -> QVBoxLayout:
        quadro, caixa = painel()
        caixa.addWidget(rotulo(titulo, "SectionTitle"))
        self._pontos(caixa, linhas)
        coluna.addWidget(quadro)
        return caixa

    def _foto(self, item: str, nome: str) -> Foto | None:
        url, legenda = foto_de(item)
        if not url:
            return None
        foto = Foto(url, legenda or nome, self.fotos)
        foto.ampliar.connect(self.lupa.abrir)
        return foto

    def _item(self, chave: str, nome: str, linhas, *, foto: str = "", ir: dict | None = None) -> QWidget:
        """Linha com caixa, explicação e foto. ir: parada para onde o botão leva."""
        linha = QWidget()
        lado = QHBoxLayout(linha)
        lado.setContentsMargins(0, 4, 0, 4)
        lado.setSpacing(14)
        textos = QVBoxLayout()
        textos.setSpacing(2)
        corpo = f"<b>{esc(nome)}</b>"
        if linhas:
            corpo += "".join(f"<br><span style='color:{cor('ink-muted')}'>{esc(x)}</span>" for x in linhas)
        textos.addWidget(self._caixa(chave, corpo, nome))
        figura = self._foto(foto, nome) if foto else None
        if figura is not None:
            legenda = foto_de(foto)[1]
            if legenda:
                nota = rotulo(f"Na foto: {esc(legenda)}", "Caption")
                nota.setContentsMargins(30, 0, 0, 0)
                textos.addWidget(nota)
        if ir is not None:
            textos.addWidget(self._ir(ir), 0, Qt.AlignmentFlag.AlignLeft)
        textos.addStretch(1)
        if figura is not None:
            lado.addWidget(figura, 0, Qt.AlignmentFlag.AlignTop)
        lado.addLayout(textos, 1)
        return linha

    def _ir(self, parada: dict) -> QPushButton:
        botao = QPushButton(f"Na rota: {parada['titulo']}")
        botao.setObjectName("LinkDoGuia")
        botao.setCursor(Qt.CursorShape.PointingHandCursor)
        botao.setStyleSheet(
            f"QPushButton#LinkDoGuia{{background:transparent;border:0;padding:2px 30px;color:{cor('primary')};"
            "text-align:left}QPushButton#LinkDoGuia:hover,QPushButton#LinkDoGuia:focus{text-decoration:underline}")
        botao.clicked.connect(lambda: self.ir_para(parada["id"]))
        return botao

    def _item_da_rota(self, tipo: str, id: str, com_ir: bool = False) -> QWidget:
        nome, linhas = descrever(tipo, id)
        return self._item(progress.chave(tipo, id), nome, linhas, foto=id,
                          ir=rota.parada_de(id) if com_ir else None)

    def _itens(self, caixa: QVBoxLayout, tipo: str, ids: list[str], com_ir: bool = False) -> None:
        """O que é curto vai em duas colunas. Luta, meta e forma precisam da linha toda."""
        linhas = [self._item_da_rota(tipo, i, com_ir) for i in ids]
        if tipo in ("bau", "roxas", "peca", "trofeu", "limit", "summon", "puzzle") and len(linhas) > 1:
            caixa.addWidget(Grade(linhas))
            return
        for linha in linhas:
            caixa.addWidget(linha)

    def _lista_dobrada(self, coluna: QVBoxLayout, titulo: str, tipo: str, ids: list[str]) -> Dobra:
        def montar(caixa: QVBoxLayout) -> None:
            self._itens(caixa, tipo, ids, com_ir=True)

        dobra = Dobra(titulo, montar)
        self._contar(dobra.botao.conta, [progress.chave(tipo, i) for i in ids])
        coluna.addWidget(dobra)
        return dobra

    # ------------------------------------------------------------- aba Rota
    def _aba_rota(self, coluna: QVBoxLayout) -> None:
        linha = QHBoxLayout()
        linha.setSpacing(8)
        self.busca = QLineEdit()
        self.busca.setPlaceholderText("Buscar baú, peça, sala, luta ou troféu…")
        self.busca.setClearButtonEnabled(True)
        continuar = QPushButton("Continuar de onde parei")
        continuar.setObjectName("PrimaryButton")
        continuar.clicked.connect(self.continuar)
        linha.addWidget(self.busca, 1)
        linha.addWidget(continuar)
        coluna.addLayout(linha)

        self._resultados = QWidget()
        QVBoxLayout(self._resultados).setContentsMargins(0, 0, 0, 0)
        self._resultados.hide()
        coluna.addWidget(self._resultados)

        self._cobertura = Dobra("Se eu seguir só a Rota, pego tudo?",
                                lambda c: self._pontos(c, guide_data.COBERTURA))
        coluna.addWidget(self._cobertura)

        self._lista_rota = QWidget()
        lista = QVBoxLayout(self._lista_rota)
        lista.setContentsMargins(0, 0, 0, 0)
        lista.setSpacing(10)
        fase = None
        for numero, dados in enumerate(rota.PARADAS, 1):
            if dados["fase"] != fase:
                fase = dados["fase"]
                lista.addWidget(rotulo(fase, "SectionTitle"))
            cartao = Parada(self, numero, dados)
            self._contar(cartao.dobra.botao.conta, cartao.chaves)
            self._paradas[dados["id"]] = cartao
            lista.addWidget(cartao.quadro)
        coluna.addWidget(self._lista_rota)

        self._espera_busca = QTimer(self)
        self._espera_busca.setSingleShot(True)
        self._espera_busca.setInterval(180)
        self._espera_busca.timeout.connect(self._buscar)
        self.busca.textChanged.connect(lambda: self._espera_busca.start())
        self._paradas[self._parada_atual()].dobra.abrir()

    def _parada_atual(self) -> str:
        for dados in rota.PARADAS:
            chaves = progress.chaves_da_parada(dados)
            if self._quantos(chaves) < len(chaves):
                return dados["id"]
        return rota.PARADAS[-1]["id"]

    def continuar(self) -> None:
        self.ir_para(self._parada_atual())

    def ir_para(self, parada_id: str) -> None:
        self.abrir_aba(0)
        if self.busca.text():
            self.busca.clear()
            self._buscar()
        cartao = self._paradas[parada_id]
        cartao.dobra.abrir()
        rolagem = self.pilha.widget(0).findChild(QScrollArea, "PageScroll")

        def rolar() -> None:
            y = cartao.quadro.mapTo(rolagem.widget(), cartao.quadro.rect().topLeft()).y()
            rolagem.verticalScrollBar().setValue(max(0, y - 8))

        QTimer.singleShot(60, self, rolar)  # espera o cartão ganhar a altura final
        cartao.dobra.botao.setFocus()

    def _montar_parada(self, cartao: Parada, caixa: QVBoxLayout) -> None:
        dados = cartao.dados
        for tipo, texto in dados["avisos"]:
            if tipo != "perdivel":
                caixa.addWidget(self._aviso(tipo, texto))
        foto_da_parada = self._foto(dados["id"], dados["titulo"]) if dados["id"] in ("antes", "atlantica", "cor") else None
        if foto_da_parada is not None:
            caixa.addWidget(foto_da_parada)
            caixa.addWidget(rotulo(esc(foto_de(dados["id"])[1]), "Caption"))
        if dados["passos"]:
            caixa.addWidget(rotulo("O que fazer", "CardTitle"))
            for pid, texto in dados["passos"]:
                caixa.addWidget(self._caixa(progress.chave("passo", f"{dados['id']}.{pid}"), esc(texto), texto))
        if dados["chefes"]:
            def montar(c: QVBoxLayout) -> None:
                for nome, como in dados["chefes"]:
                    c.addWidget(rotulo(f"<b>{esc(nome)}</b><br>{esc(como)}"))

            caixa.addWidget(self._dobra_spoiler(f"Chefes desta parada ({len(dados['chefes'])})", montar))
        for lista, titulo in (("roxas", "Baús de Roxas (PERDÍVEL, não contam no diário)"),
                              ("formas", "Formas para fechar aqui"),
                              ("baus", "Baús desta visita"), ("pecas", "Peças de quebra-cabeça desta visita"),
                              ("summons", "Summon"), ("limites", "Limits para usar uma vez aqui"),
                              ("lutas", "Lutas opcionais"), ("cogumelos", "Cogumelos"),
                              ("missoes", "Metas do diário e copas"), ("gummi", "Nave"),
                              ("orichalcum", "O último Orichalcum+"), ("puzzles", "Quebra-cabeças para montar"),
                              ("trofeus", "Troféus que saem aqui")):
            ids = dados[lista]
            if not ids:
                continue
            tipo = progress.TIPO_DA_LISTA[lista]
            cabeca = QHBoxLayout()
            cabeca.addWidget(rotulo(titulo, "CardTitle"), 1)
            conta = rotulo("", "Muted", quebra=False)
            self._contar(conta, [progress.chave(tipo, i) for i in ids])
            cabeca.addWidget(conta)
            caixa.addLayout(cabeca)
            if lista == "limites":
                caixa.addWidget(rotulo(diario_data.NOTA_LIMITS_ROTA, "Muted"))
            self._itens(caixa, tipo, ids)
        depois = self._ficam_para_depois(dados)
        if depois:
            caixa.addWidget(rotulo("Ainda não dá para pegar", "CardTitle"))
            self._pontos(caixa, depois, "Muted")
        if dados["ganha"]:
            caixa.addWidget(rotulo(f"<b>Você ganha:</b> {esc(', '.join(dados['ganha']))}.", "Muted"))
        posicao = rota.PARADAS.index(dados)
        if posicao + 1 < len(rota.PARADAS):
            proxima = rota.PARADAS[posicao + 1]
            botao = QPushButton(f"Próxima parada: {proxima['titulo']}")
            botao.setObjectName("GhostButton")
            botao.clicked.connect(lambda: (cartao.dobra.abrir(False), self.ir_para(proxima["id"])))
            caixa.addWidget(botao, 0, Qt.AlignmentFlag.AlignLeft)

    def _ficam_para_depois(self, dados: dict) -> list[str]:
        """Peças do mesmo mundo que a rota manda pegar em outra parada."""
        mundos = {PECA[p][1] for p in dados["pecas"]}
        posicao = rota.PARADAS.index(dados)
        linhas = []
        for outra in rota.PARADAS[posicao + 1:]:
            nomes = [nome_da_peca(p) for p in outra["pecas"] if PECA[p][1] in mundos]
            if nomes:
                linhas.append(f"{', '.join(nomes)}: na parada {outra['titulo']}.")
        return linhas

    def _buscar(self) -> None:
        caixa = self._resultados.layout()
        while caixa.count():
            velho = caixa.takeAt(0).widget()
            if velho is not None:
                self._esquecer(velho)
        termos = sem_acento(self.busca.text()).split()
        self._resultados.setVisible(bool(termos))
        self._lista_rota.setVisible(not termos)
        if not termos:
            return
        achados = [(tipo, i) for tipo, i, texto in self._indice() if all(t in texto for t in termos)]
        if not achados:
            caixa.addWidget(rotulo("Nada com esse nome. Tente o nome da sala como aparece no jogo, em inglês.", "Muted"))
            return
        mais = f" Mostrando os primeiros {MAX_RESULTADOS}." if len(achados) > MAX_RESULTADOS else ""
        caixa.addWidget(rotulo(f"{len(achados)} resultado{'s' if len(achados) != 1 else ''}.{mais}", "Muted"))
        quadro, miolo = painel()
        for tipo, i in achados[:MAX_RESULTADOS]:
            miolo.addWidget(self._item_da_rota(tipo, i, com_ir=True))
        caixa.addWidget(quadro)

    def _esquecer(self, widget: QWidget) -> None:
        """Tira as caixas de um resultado antigo da lista antes de apagar."""
        mortas = set(widget.findChildren(CaixaMarcar))
        for chave, caixas in self._caixas.items():
            if mortas.intersection(caixas):
                self._caixas[chave] = [c for c in caixas if c not in mortas]
        widget.hide()
        self.fotos.esquecer(widget.findChildren(Foto))
        widget.deleteLater()

    def _indice(self) -> list[tuple[str, str, str]]:
        if not hasattr(self, "_indice_pronto"):
            self._indice_pronto = []
            for parada in rota.PARADAS:
                for lista, tipo in progress.TIPO_DA_LISTA.items():
                    for i in parada[lista]:
                        nome, linhas = descrever(tipo, i)
                        mundo = PECA[i][1] if tipo == "peca" else ""
                        if tipo == "bau":
                            mundo = MUNDO_DO_BAU[i.rstrip("0123456789")] + " baú"
                        self._indice_pronto.append(
                            (tipo, i, sem_acento(" ".join([nome, mundo, parada["titulo"], *linhas]))))
        return self._indice_pronto

    # ------------------------------------------------------ aba Porta final
    def _aba_porta(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "O que é perdível neste jogo", [portao_data.VEREDITO])
        caixa = self._secao(coluna, "Antes de entrar na porta do Altar of Naught")
        chaves = []
        for pid, texto, porque in portao_data.PORTA:
            chaves.append(progress.chave("porta", pid))
            caixa.addWidget(self._item(chaves[-1], texto, [porque]))
        conta = rotulo("", "Muted")
        self._contar(conta, chaves)
        caixa.addWidget(conta)
        self._secao(coluna, "Depois da porta", portao_data.DEPOIS_DA_PORTA)
        caixa = self._secao(coluna, "O que some no prólogo")
        for _pid, nome, quando, parada_id, fazer, _trofeu in portao_data.PERDIVEIS:
            caixa.addWidget(self._aviso("perdivel", nome))
            texto = rotulo(f"<b>Some quando:</b> {esc(quando)}.<br>{esc(fazer)}<br>Não mexe em troféu.", "Muted")
            texto.setContentsMargins(26, 0, 0, 0)
            caixa.addWidget(texto)
            caixa.addWidget(self._ir(rota.POR_ID[parada_id]), 0, Qt.AlignmentFlag.AlignLeft)
        caixa = self._secao(coluna, "O que NÃO se perde")
        for nome, texto in portao_data.NAO_PERDE:
            caixa.addWidget(rotulo(f"<b>{esc(nome)}.</b> {esc(texto)}"))
        caixa.addWidget(rotulo(esc(portao_data.NOTA_MY_HERO), "Muted"))

    # --------------------------------------------------------- aba Pós-jogo
    def _aba_pos(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "Ordem do pós-jogo", [f"{p['titulo']}. {p['objetivo']}"
                                                  for p in rota.PARADAS if p["fase"] == "Pós-jogo"])
        for grupo in luta_data.GRUPOS:
            ids = [x["id"] for x in luta_data.LUTAS if x["grupo"] == grupo]
            caixa = self._secao(coluna, grupo, luta_data.ANTES_DOS_DADOS if "dados" in grupo else ())
            self._lista_dobrada(caixa, "Ver as lutas", "luta", ids)
        caixa = self._secao(coluna, "Copas do Coliseum")
        self._lista_dobrada(caixa, "As oito copas", "missao", [x["id"] for x in missao_data.COPAS])
        caixa = self._secao(coluna, "Mushroom XIII", cogumelo_data.REGRA)
        self._lista_dobrada(caixa, "Os 13 cogumelos", "cogumelo", [x["id"] for x in cogumelo_data.COGUMELOS])

    # ----------------------------------------------------------- aba Formas
    def _aba_formas(self, coluna: QVBoxLayout) -> None:
        caixa = self._secao(coluna, "As cinco formas no LV7", formas_data.REGRAS_FORMAS)
        for fid in FORMA:
            caixa.addWidget(self._item_da_rota("forma", fid, com_ir=True))
        self._secao(coluna, "Antiform: como a conta funciona", formas_data.ANTIFORM_CONTA)
        self._secao(coluna, "Antiform: o que impede ela de vir", formas_data.ANTIFORM_TRAVAS)
        self._secao(coluna, "Antiform: quando você quer que ela venha", formas_data.ANTIFORM_TROFEU)
        caixa = self._secao(coluna, "Summons", [formas_data.REGRA_SUMMON])
        for sid, nome, item, onde in formas_data.SUMMONS:
            caixa.addWidget(self._item(progress.chave("summon", sid), nome, [f"{item}. {onde}"]))

    # ---------------------------------------------------------- aba Síntese
    def _aba_sintese(self, coluna: QVBoxLayout) -> None:
        caixa = self._secao(coluna, "Ultima Weapon", sintese_data.ULTIMA)
        self._figura(caixa, "ultima")
        caixa = self._secao(coluna, "Os 7 Orichalcum+")
        for oid, nome, onde in sintese_data.ORICHALCUM_MAIS:
            caixa.addWidget(self._item(progress.chave("orichalcum", oid), nome, [onde]))
        caixa = self._secao(coluna, "Receitas")
        for rid, nome, onde in sintese_data.RECEITAS:
            caixa.addWidget(self._item(progress.chave("receita", rid), nome, [onde]))
        caixa = self._secao(coluna, "Nível dos Moogles", sintese_data.MOOGLES)
        self._figura(caixa, "moogle")
        caixa = self._secao(coluna, "Quem solta cada material")
        for material, *quem in sintese_data.MATERIAIS:
            if len(set(quem)) == 1:
                texto = quem[0]
            else:
                texto = "<br>".join(f"{nome}: {esc(q)}" for nome, q in zip(("Shard", "Stone", "Gem", "Crystal"), quem))
            caixa.addWidget(rotulo(f"<b>{material}</b><br><span style='color:{cor('ink-muted')}'>{texto}</span>"))
        self._secao(coluna, "Quanto juntar", [sintese_data.META_MATERIAIS, *sintese_data.DICAS])

    def _figura(self, caixa: QVBoxLayout, item: str) -> None:
        foto = self._foto(item, item)
        if foto is not None:
            caixa.addWidget(foto)
            caixa.addWidget(rotulo(esc(foto_de(item)[1]), "Caption"))

    # ----------------------------------------------------------- aba Diário
    def _aba_diario(self, coluna: QVBoxLayout) -> None:
        caixa = self._secao(coluna, "Como o diário libera troféu", [
            "Entre em Journal, Collection. Cada seção completa ganha uma marca.",
            "O troféu só sai quando você abre a seção pronta. Ficha com NEW! ainda não foi aberta."])
        self._figura(caixa, "diario")

        caixa = self._secao(coluna, "Treasures: 301 baús")
        for sigla, mundo, _n in bau_data.MUNDOS_BAUS:
            ids = [b[0] for b in bau_data.BAUS if b[0].rstrip("0123456789") == sigla]
            self._lista_dobrada(caixa, mundo, "bau", ids)
        caixa = self._secao(coluna, "Puzzle Pieces: 144 peças")
        for pid, nome, total, premio in peca_data.QUEBRA_CABECAS:
            self._lista_dobrada(caixa, nome, "peca", [p[0] for p in peca_data.PECAS if p[0].startswith(pid + "-")])
            caixa.addWidget(self._item(progress.chave("puzzle", pid), f"{nome} montado", [f"{total} peças. Prêmio: {premio}"]))
        caixa = self._secao(coluna, "Missions e Minigames", [missao_data.NOTA_META])
        self._lista_dobrada(caixa, "Metas do diário", "missao", [x["id"] for x in missao_data.MISSOES])
        caixa = self._secao(coluna, "Ansem Reports: 13", [diario_data.NOTA_REPORTS])
        self._simples(caixa, "report", diario_data.REPORTS)
        caixa = self._secao(coluna, "Limits: 21", [diario_data.NOTA_LIMITS])
        self._simples(caixa, "limit", diario_data.LIMITS)
        self._secao(coluna, "Maps: 40", [diario_data.NOTA_MAPAS])
        caixa = self._secao(coluna, "The Heartless e The Nobodies", [diario_data.NOTA_FICHAS])
        for nomes, onde in diario_data.HEARTLESS + diario_data.NOBODIES:
            caixa.addWidget(rotulo(f"<b>{esc(nomes)}</b><br><span style='color:{cor('ink-muted')}'>{esc(onde)}</span>"))
        self._secao(coluna, "Character Files", diario_data.PERSONAGENS)
        caixa = self._secao(coluna, "Character Links: 25", [diario_data.NOTA_LINKS])
        caixa.addWidget(self._dobra_spoiler("Quem aparece nos links", lambda c: c.addWidget(
            rotulo(esc(", ".join(diario_data.LINKS)) + "."))))

    def _simples(self, caixa: QVBoxLayout, tipo: str, itens) -> None:
        for i, nome, onde in itens:
            caixa.addWidget(self._item(progress.chave(tipo, i), nome, [onde]))

    # ------------------------------------------------------------ aba Gummi
    def _aba_gummi(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "O mínimo para os quatro troféus", gummi_data.RESUMO)
        self._secao(coluna, "Quando abre", gummi_data.LIBERA)
        self._secao(coluna, "A nave Donut", gummi_data.NAVE)
        for _id, nome, destino, *_resto in gummi_data.ROTAS:
            caixa = self._secao(coluna, f"{nome}: caminho para {destino}")
            ids = [x["id"] for x in gummi_data.GUMMI if x["grupo"] == nome]
            conta = rotulo("", "Muted")
            self._contar(conta, [progress.chave("gummi", i) for i in ids])
            caixa.addWidget(conta)
            for i in ids:
                caixa.addWidget(self._item_da_rota("gummi", i))

    # ---------------------------------------------------------- aba Troféus
    def _aba_trofeus(self, coluna: QVBoxLayout) -> None:
        linha = QHBoxLayout()
        linha.setSpacing(8)
        self.busca_trofeu = QLineEdit()
        self.busca_trofeu.setPlaceholderText("Buscar troféu…")
        self.filtro_trofeu = QComboBox()
        self.filtro_trofeu.addItem("Todos os grupos", "")
        for grupo in dict.fromkeys(t[3] for t in trofeu_data.TROFEUS):
            self.filtro_trofeu.addItem(grupo, grupo)
        self.esconder_feitos = QCheckBox("Esconder os que já tenho")
        linha.addWidget(self.busca_trofeu, 1)
        linha.addWidget(self.filtro_trofeu)
        linha.addWidget(self.esconder_feitos)
        coluna.addLayout(linha)
        for tid, nome, tier, grupo, pede in trofeu_data.TROFEUS:
            quadro, caixa = painel()
            chave = progress.chave("trofeu", tid)
            cabeca = QHBoxLayout()
            cabeca.addWidget(self._caixa(chave, f"<b>{esc(nome)}</b><br><span style='color:{cor('ink-muted')}'>{esc(pede)}</span>", nome), 1)
            medalha = etiqueta(tier.upper(), "ink")
            medalha.setStyleSheet(f"color:{TIER[tier]};font-weight:700;font-size:12px")
            cabeca.addWidget(medalha, 0, Qt.AlignmentFlag.AlignTop)
            caixa.addLayout(cabeca)
            caixa.addWidget(self._ir(rota.parada_de(tid)), 0, Qt.AlignmentFlag.AlignLeft)
            coluna.addWidget(quadro)
            self._linhas_trofeu.append((quadro, sem_acento(f"{nome} {pede} {grupo}"), grupo, chave))
        self._sem_trofeu = rotulo("Nenhum troféu com esse filtro.", "Muted")
        self._sem_trofeu.hide()
        coluna.addWidget(self._sem_trofeu)
        self.busca_trofeu.textChanged.connect(self._filtrar_trofeus)
        self.filtro_trofeu.currentIndexChanged.connect(self._filtrar_trofeus)
        self.esconder_feitos.toggled.connect(self._filtrar_trofeus)

    def _filtrar_trofeus(self) -> None:
        texto = sem_acento(self.busca_trofeu.text()).strip()
        grupo = self.filtro_trofeu.currentData()
        esconder = self.esconder_feitos.isChecked()
        algum = False
        for quadro, busca, do_grupo, chave in self._linhas_trofeu:
            mostra = texto in busca and (not grupo or grupo == do_grupo) and not (esconder and chave in self._feitos)
            quadro.setVisible(mostra)
            algum = algum or mostra
        self._sem_trofeu.setVisible(not algum)

    # ------------------------------------------------------- aba Mais fácil
    def _aba_facil(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "Para quem não vai jogar no Critical", [facil_data.ABERTURA])
        for titulo, linhas in facil_data.BLOCOS:
            self._secao(coluna, titulo, linhas)
