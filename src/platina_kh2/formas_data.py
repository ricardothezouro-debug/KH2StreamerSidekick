"""Formas de Drive, Antiform e Summons."""

from __future__ import annotations

# (id, nome, onde ganha, como sobe, EXP total até o LV7, habilidade que dá a Sora, custo de Drive)
FORMAS = [
    ("fm-valor", "Valor Form", "Twilight Town, primeira visita (The Tower)", "1 ponto por golpe que acerta", "2.200", "High Jump", "3"),
    ("fm-wisdom", "Wisdom Form", "Timeless River", "1 ponto por Heartless derrotado", "450", "Quick Run", "3"),
    ("fm-limit", "Limit Form", "Twilight Town, segunda visita", "1 ponto por finalização de Limit, mesmo errando", "90", "Dodge Roll", "4"),
    ("fm-master", "Master Form", "Space Paranoids, primeira visita (Ansem's Study)", "Orbe de Drive: pequena 1, grande 3", "1.600", "Aerial Dodge", "4"),
    ("fm-final", "Final Form", "The World That Never Was, depois de Roxas", "1 ponto por Nobody derrotado", "450", "Glide", "5"),
]
REGRAS_FORMAS = [
    "Sora recebe a habilidade um nível atrás da forma: forma no LV3 dá LV1, no LV5 dá LV2, no LV7 dá LV3.",
    "O limite começa no LV3 com só a Valor e sobe um nível a cada forma nova. O LV7 abre com a Final.",
    "Final Form não vem de cena: depois de Roxas, use qualquer forma com 5 barras ou mais de Drive até ela aparecer no lugar. Com a Two Become One vem mais rápido.",
]
# Onde subir cada forma: melhor lugar, como fazer, o que equipar e a segunda opção.
FARM = {
    "fm-valor": [
        "Melhor lugar: o cogumelo nº 5, na Treasure Room da Cave of Wonders, em Agrabah. Ele se cura sozinho e aguenta centenas de golpes. Só não vença antes de terminar.",
        "Como: combo no ar, sem dar o golpe final. Arma fraca é melhor, porque o que conta é o número de acertos.",
        "Equipe: Oathkeeper em Sora e Star Seeker ou Sweet Memories na forma.",
        "Outra opção: o cogumelo nº 11, na Waterway de Timeless River.",
    ],
    "fm-limit": [
        "Melhor lugar: o mesmo cogumelo nº 5, com um save por perto para encher MP e Drive.",
        "Como: use Sonic Rave, o Limit mais barato em MP, sem parar. O ponto só vem no último comando da sequência (Finish, The End, Judgment ou Giga Impact), então leve até o fim. Conta mesmo errando o alvo.",
        "Equipe: Oathkeeper em Sora e Ethers no atalho. Um Ether logo antes do Limit pode devolver o MP inteiro.",
        "Se Sonic Rave não estiver dando ponto, troque por Strike Raid: há relatos dos dois lados.",
    ],
    "fm-wisdom": [
        "Melhor lugar: Fragment Crossing, em The World That Never Was, ANTES de Riku voltar ao grupo. A rua enche de Shadows, que caem com um golpe.",
        "Como: junte o bando e use Thundaga, em vez dos tiros. Depois que Riku volta, a rua passa a ter Nobodies, que não contam para esta forma.",
        "Equipe: Oathkeeper em Sora.",
        "Outra opção, a qualquer hora: as quatro janelas de Timeless River. Troque de janela para os Heartless voltarem.",
    ],
    "fm-master": [
        "Melhor lugar: Sorcerer's Loft, na torre de Twilight Town, contra os Gamblers.",
        "Como: já em Master Form, acerte Begin Game e Stop Dice. Eles soltam uma chuva de munny, e a Drive Converter troca boa parte por orbes de Drive. Orbe grande vale 3.",
        "Equipe: Wishing Lamp em Sora (Jackpot), Sweet Memories na forma (Drive Converter) e Jackpot em Donald e Goofy.",
        "Outra opção, sem luta difícil: as esferas da Cavern of Remembrance que soltam Drive quando apanham. Entre pelo save do Postern.",
    ],
    "fm-final": [
        "Melhor lugar: a torre de Twilight Town. Todas as salas têm Nobodies, e subir e descer repõe todos.",
        "Como: só Nobody derrotado conta. Faça logo depois da Master Form, no mesmo lugar.",
        "Equipe: Oathkeeper em Sora.",
        "Outra opção: Naught's Skyway, em The World That Never Was.",
    ],
}
ANTIFORM_CONTA = [
    "O jogo guarda uma conta escondida. Cada Valor, Wisdom, Limit ou Master soma 1 ponto. Virar Antiform tira 4, e Final Form tira 10.",
    "De 0 a 4 pontos a chance é zero, de 5 a 9 é 10%, e de 10 em diante é 25%. Uma fonte fala em 10% já com 1 ponto, então em luta que importa entre com a conta zerada.",
    "Luta de história multiplica a chance, e luta contra a Organization multiplica bem mais.",
    "Em Antiform você leva 50% mais dano, não se cura, não usa item nem magia e não ganha EXP.",
]
ANTIFORM_TRAVAS = [
    "Aliado caído: com Donald ou Goofy desmaiado em campo, a Antiform não vem e a conta nem sobe. Vale só enquanto ele estiver caído.",
    "Com um caído, sobra a forma que não usa ele: Limit não usa ninguém, Valor usa Goofy e Wisdom usa Donald. Master e Final precisam dos dois de pé.",
    "Sora sozinho: em luta de história sem aliados, como Roxas e o primeiro Xemnas, a Antiform não vem. Nas copas essa trava não vale.",
    "Transforme fora da luta: sem inimigo por perto a Antiform não vem. A conta sobe 1 ponto igual, e a forma continua valendo quando a luta começa.",
    "Final Form escolhida no menu nunca vira Antiform e ainda tira 10 pontos. Use uma vez antes de um chefe para zerar a conta.",
    "Ganhar uma forma nova zera a conta na hora.",
    "Luta em que o jogo não deixa trocar alguém do grupo, ou aliado preso nos livros de Zexion, também trava.",
    "Contra Beast, Hades, Pete e Barbossa, e na batalha dos 1000 Heartless, ela não vem.",
]
ANTIFORM_TROFEU = [
    "Para o Corroded by Darkness você quer o contrário: Two Become One equipada, Donald e Goofy de pé, e a troca feita no meio da luta. Com alguém caído ela não vem.",
    "São 13 vezes no jogo todo. A rota faz isso em Memory's Skyscraper.",
]
# (id, nome, item, onde)
SUMMONS = [
    ("sm-chicken", "Chicken Little", "Baseball Charm", "100 Acre Wood, primeira ida"),
    ("sm-genie", "Genie", "Lamp Charm", "Agrabah, primeira visita"),
    ("sm-stitch", "Stitch", "Ukulele Charm", "Corredor do Ansem's Study, depois da Master Form"),
    ("sm-peter", "Peter Pan", "Feather Charm", "Port Royal, segunda visita, Interceptor's Hold"),
]
REGRA_SUMMON = "A Summon Gauge vai até o LV7. As copas Paradox pedem LV5 na Titan e LV7 na Hades."
