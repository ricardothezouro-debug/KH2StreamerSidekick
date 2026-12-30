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
ANTIFORM = [
    "Cada Valor, Wisdom, Limit ou Master soma 1 ponto. Antiform tira 4 e Final tira 10.",
    "Com 5 pontos a chance é de 10%, com 10 pontos é de 25%. Contra a Organization ela sobe muito.",
    "Ganhar uma forma nova zera a conta.",
    "A Two Become One põe a chance no máximo sempre. É o jeito rápido do Corroded by Darkness.",
    "Ela só aparece em luta, com os aliados na equipe e de pé.",
    "Antiform não cura e não usa item. Em luta de chefe, prefira Final Form.",
]
# (id, nome, item, onde)
SUMMONS = [
    ("sm-chicken", "Chicken Little", "Baseball Charm", "100 Acre Wood, primeira ida"),
    ("sm-genie", "Genie", "Lamp Charm", "Agrabah, primeira visita"),
    ("sm-stitch", "Stitch", "Ukulele Charm", "Corredor do Ansem's Study, depois da Master Form"),
    ("sm-peter", "Peter Pan", "Feather Charm", "Port Royal, segunda visita, Interceptor's Hold"),
]
REGRA_SUMMON = "A Summon Gauge vai até o LV7. As copas Paradox pedem LV5 na Titan e LV7 na Hades."
