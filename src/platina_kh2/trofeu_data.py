"""Os 51 troféus. O lugar de cada um na rota sai das paradas, não daqui."""

from __future__ import annotations

PLATINA, OURO, PRATA, BRONZE = "platina", "ouro", "prata", "bronze"
G_FIM, G_HIST, G_COPA, G_DIARIO, G_NAVE, G_LUTA, G_EXTRA = (
    "Final do jogo", "Mundos", "Copas", "Diário", "Nave", "Lutas", "Extras")

# (id, nome, tier, grupo, o que pede)
TROFEUS = [
    ("kh2-master", "KINGDOM HEARTS II Master", PLATINA, G_FIM, "Todos os outros 50 troféus."),
    ("critical-competitor", "Critical Competitor", OURO, G_FIM, "Terminar o jogo no Critical Mode."),
    ("proud-player", "Proud Player", PRATA, G_FIM, "Terminar no Proud Mode. No PS4, terminar no Critical também libera."),
    ("ambitious-adventurer", "Ambitious Adventurer", PRATA, G_FIM, "Terminar o jogo e ver o final."),
    ("reunion", "Reunion", BRONZE, G_FIM, "Reencontrar Riku e Kairi no castelo."),
    ("summers-end", "Summer's End", BRONZE, G_HIST, "Terminar o episódio de Roxas."),
    ("a-timeless-world", "A Timeless World", BRONZE, G_HIST, "Terminar Timeless River."),
    ("above-honor", "Above Honor", BRONZE, G_HIST, "Terminar The Land of Dragons."),
    ("a-budding-romance", "A Budding Romance", BRONZE, G_HIST, "Terminar Beast's Castle."),
    ("hail-the-hero", "Hail the Hero", BRONZE, G_HIST, "Terminar Olympus Coliseum."),
    ("lifting-the-curse", "Lifting the Curse", BRONZE, G_HIST, "Terminar Port Royal."),
    ("what-friends-are-for", "What Friends Are For", BRONZE, G_HIST, "Terminar Agrabah."),
    ("the-gift-of-love", "The Gift of Love", BRONZE, G_HIST, "Terminar Halloween Town."),
    ("return-of-the-king", "Return of the King", BRONZE, G_HIST, "Terminar Pride Lands."),
    ("electric-spark", "Electric Spark", BRONZE, G_HIST, "Terminar Space Paranoids."),
    ("always-together", "Always Together", BRONZE, G_HIST, "Terminar 100 Acre Wood."),
    ("kindred-spirits", "Kindred Spirits", BRONZE, G_HIST, "Terminar os cinco capítulos de Atlantica."),
    ("a-taste-of-the-past", "A Taste of the Past", BRONZE, G_HIST, "Terminar Twilight Town."),
    ("rookie", "Rookie", BRONZE, G_COPA, "Vencer a Pain and Panic Cup."),
    ("novice-hero", "Novice Hero", BRONZE, G_COPA, "Vencer a Cerberus Cup."),
    ("artisan-hero", "Artisan Hero", BRONZE, G_COPA, "Vencer a Titan Cup."),
    ("true-hero", "True Hero", BRONZE, G_COPA, "Vencer a Goddess of Fate Cup."),
    ("coliseum-competitor", "Coliseum Competitor", BRONZE, G_COPA, "Vencer a Pain and Panic Paradox Cup."),
    ("coliseum-star", "Coliseum Star", BRONZE, G_COPA, "Vencer a Cerberus Paradox Cup."),
    ("hero-of-the-coliseum", "Hero of the Coliseum", BRONZE, G_COPA, "Vencer a Titan Paradox Cup."),
    ("coliseum-champion", "Coliseum Champion", PRATA, G_COPA, "Vencer a Hades Paradox Cup."),
    ("searcher", "Searcher", BRONZE, G_DIARIO, "Os 13 Ansem Reports."),
    ("professor", "Professor", BRONZE, G_DIARIO, "Todas as fichas de Character Files."),
    ("heartless-highbrow", "Heartless Highbrow", BRONZE, G_DIARIO, "Todas as fichas de Heartless, com os 13 cogumelos."),
    ("nobody-know-it-all", "Nobody Know-It-All", BRONZE, G_DIARIO, "Todas as fichas de Nobodies."),
    ("treasure-hunter", "Treasure Hunter", BRONZE, G_DIARIO, "Os 301 baús do diário."),
    ("puzzler", "Puzzler", BRONZE, G_DIARIO, "Os seis quebra-cabeças montados, com as 144 peças."),
    ("navigator", "Navigator", BRONZE, G_DIARIO, "Os 40 mapas."),
    ("conqueror", "Conqueror", BRONZE, G_DIARIO, "Todas as entradas de Missions."),
    ("minigame-maniac", "Minigame Maniac", BRONZE, G_DIARIO, "Todas as entradas de Minigames."),
    ("limit-master", "Limit Master", BRONZE, G_DIARIO, "Os 21 Limits."),
    ("craftsman", "Craftsman", BRONZE, G_DIARIO, "Todas as Synthesis Notes, com a Ultima Weapon."),
    ("seeker", "Seeker", BRONZE, G_DIARIO, "Os 25 Character Links."),
    ("veteran-pilot", "Veteran Pilot", BRONZE, G_NAVE, "Um rank S em uma missão de nave."),
    ("ace-pilot", "Ace Pilot", BRONZE, G_NAVE, "Um rank S em cada uma das nove rotas."),
    ("top-gun", "Top Gun", BRONZE, G_NAVE, "Um rank S em uma missão EX de cada rota."),
    ("gummi-ship-collector", "Gummi Ship Collector", PRATA, G_NAVE, "As 40 blueprints."),
    ("one-winged-angel", "One-Winged Angel", PRATA, G_LUTA, "Vencer Sephiroth."),
    ("lingering-will", "Lingering Will", PRATA, G_LUTA, "Vencer Lingering Will."),
    ("to-rule-them-all", "To Rule Them All", OURO, G_LUTA, "Vencer as 13 lutas de dados da Organization XIII."),
    ("mushroom-master", "Mushroom Master", PRATA, G_LUTA, "Satisfazer os 13 cogumelos."),
    ("level-master", "Level Master", PRATA, G_EXTRA, "Sora no nível 99."),
    ("my-hero", "My Hero", BRONZE, G_EXTRA, "Ser salvo pelo King Mickey em uma das dez lutas em que ele aparece."),
    ("struggle-champion", "Struggle Champion", BRONZE, G_EXTRA, "Vencer uma luta de Struggle com as 200 orbes."),
    ("corroded-by-darkness", "Corroded by Darkness", BRONZE, G_EXTRA, "Entrar 13 vezes em Antiform."),
    ("pro-skater", "Pro Skater", BRONZE, G_EXTRA, "Fazer 5.000 pontos de manobra no skate."),
]

TOTAIS = {PLATINA: 1, OURO: 2, PRATA: 8, BRONZE: 40}
