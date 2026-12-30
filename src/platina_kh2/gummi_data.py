"""Nave: as nove rotas, com o que cada uma dá para os quatro troféus."""

from __future__ import annotations

from .rota_base import ficha

RESUMO = [
    "Veteran Pilot: um S em qualquer missão.",
    "Ace Pilot: um S em cada uma das nove rotas. Uma fonte lê diferente, mas com S nas nove o troféu sai nas duas leituras.",
    "Top Gun: um S em uma missão EX de cada uma das nove rotas.",
    "Gummi Ship Collector: as 40 blueprints.",
    "A lista abaixo é o mínimo que cobre os quatro. Você não precisa fazer todas as missões do jogo.",
]
LIBERA = [
    "Missões 1 e 2 abrem depois da primeira passagem pela rota. Uma fonte diz que só abrem depois dos créditos. Se não aparecerem ainda, siga a história e volte no pós-jogo.",
    "Missão 3 abre com C ou mais nas missões 1 e 2.",
    "A versão EX de uma missão abre depois do S nela.",
]
NAVE = [
    "Donut: monte um quadrado grande e oco, com blocos só na borda e na parte de trás. Os tiros inimigos miram o meio e passam pelo buraco.",
    "Armas: dois Gravity no alto e embaixo, Blizzard nos lados. Troque pelas versões melhores (-ra, -ga) conforme caírem.",
    "Teeny Ship: a menor possível, com um Fire.",
    "Peças Neon aumentam a coleta de medalhas. Encha o que sobrar com elas.",
    "Salve uma blueprint separada para cada regra de EX. Assim você não desmonta a Donut.",
]

# (id, rota, destino, abates da missão 2, regra da missão 2 EX, nível das três blueprints, prêmio do S na missão 2, dica)
ROTAS = [
    ("asteroid", "Asteroid Sweep", "The Land of Dragons", "500", "Nave com power 100 ou mais", "LV1", "Highwind Alpha",
     "Some power com cockpits Big Bridge."),
    ("stardust", "Stardust Sweep", "Beast's Castle", "500", "Só armas de projétil", "LV2", "PuPu",
     "A Donut já cumpre a regra, segundo a rota consultada."),
    ("phantom", "Phantom Storm", "Olympus Coliseum", "500", "Nave com menos de 50 de HP", "LV3", "Tonberry",
     "Tire os blocos de fora e equipe Auto-Life e Auto-Regen."),
    ("splash", "Splash Island", "Atlantica", "350", "Usar um modelo Invincible sem mexer", "LV4", "Moogle",
     "Pegue o Invincible de nível mais alto que tiver."),
    ("floating", "Floating Island", "Port Royal", "300", "Quatro armas lock-on ou mais", "LV5", "Mandragora",
     "Quatro lock-on e dois Blizzard bastam."),
    ("ancient", "Ancient Highway", "Agrabah", "350", "Oito habilidades ou mais na nave", "LV6", "Chocobo",
     "Heal Upgrade duas vezes, Auto-Regen, Slash Haste e Slash Precharge completam a conta."),
    ("broken", "Broken Highway", "Halloween Town", "350", "Duas armas de corte ou mais", "LV7", "Cactuar",
     "Cost Converter duas vezes para caber. Use o corte com Triangle na roda roxa."),
    ("sunlight", "Sunlight Storm", "Pride Lands", "600", "Usar um modelo Falcon sem mexer", "LV8", "Cait Sith",
     "Pegue o Falcon de nível mais alto que tiver."),
    ("dreadnought", "Assault of the Dreadnought", "Twilight Town", "650", "Nave principal dentro de 3x3", "Peak", "Fenrir",
     "Na rota, destrua os prédios grandes do começo: soltam muita peça."),
]

GUMMI = []
for _id, _rota, _destino, _abates, _regra, _nivel, _premio, _dica in ROTAS:
    GUMMI.append(ficha(f"gm-{_id}-lv", f"Blueprints {_nivel}: Highwind, Invincible e Falcon", _rota, grupo=_rota,
                       meta="As três blueprints", como=["Caem na própria rota. Atire em tudo e repita se faltar alguma."]))
    GUMMI.append(ficha(f"gm-{_id}-m2", "Missão 2, rank S", _rota, grupo=_rota, meta=f"{_abates} abates",
                       premio=f"Blueprint {_premio}", como=[_dica] if _id == "dreadnought" else []))
    if _id == "asteroid":
        GUMMI.append(ficha("gm-asteroid-kingdom", "Blueprint Kingdom", _rota, grupo=_rota, meta="Tesouro da missão 2",
                           como=["Derrote a Chimera na missão 2 e pegue o tesouro que ela solta."]))
    if _id == "dreadnought":
        GUMMI.append(ficha("gm-dreadnought-m1", "Missão 1, rank S", _rota, grupo=_rota, meta="30 medalhas",
                           premio="Blueprint Mushroom"))
        GUMMI.append(ficha("gm-dreadnought-m3", "Missão 3, rank S", _rota, grupo=_rota, meta="1.000.000 de pontos",
                           premio="Blueprint Secret",
                           como=["Destrua a Hunter-X, pegue o tesouro dela e termine com S. Uma fonte fala no S e outras duas na Hunter-X: faça os dois e não há dúvida.",
                                 "Contra a Hunter-X, gire e aperte tiro sem parar. Quando ela usar Exploders, segure o tiro e solte quando acabar."]))
        GUMMI.append(ficha("gm-dreadnought-ex", "Missão 3 EX, rank S", _rota, grupo=_rota, meta="Nave com uma arma Drain",
                           como=["A rota consultada junta cerca de 3,5 milhões de pontos antes de matar a Hunter-X.",
                                 "Também serve a missão 2 EX, com a nave principal dentro de 3x3. Uma EX por rota já conta."]))
    else:
        GUMMI.append(ficha(f"gm-{_id}-ex", "Missão 2 EX, rank S", _rota, grupo=_rota, meta=f"{_abates} abates",
                           exige=_regra, como=[_dica]))

BLUEPRINTS_TOTAL = 40
