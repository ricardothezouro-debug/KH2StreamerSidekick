"""O que fecha cada seção de Collection no diário."""

from __future__ import annotations

# (id, nome, onde)
REPORTS = [
    ("rp-1", "Report 1", "Hollow Bastion, depois da batalha dos 1000 Heartless"),
    ("rp-2", "Report 2", "Twilight Town, primeira visita, com Mickey na estação"),
    ("rp-3", "Report 3", "The World That Never Was, vencer Xigbar"),
    ("rp-4", "Report 4", "Beast's Castle, vencer Xaldin"),
    ("rp-5", "Report 5", "Olympus Coliseum, vencer Demyx"),
    ("rp-6", "Report 6", "Port Royal, vencer o Grim Reaper pela segunda vez"),
    ("rp-7", "Report 7", "Hollow Bastion, defesa do portão da Bailey"),
    ("rp-8", "Report 8", "The World That Never Was, Roxas ou Luxord"),
    ("rp-9", "Report 9", "The World That Never Was, Luxord ou Saïx"),
    ("rp-10", "Report 10", "Twilight Town, terceira visita"),
    ("rp-11", "Report 11", "The World That Never Was, quando Riku se junta"),
    ("rp-12", "Report 12", "The World That Never Was, Saïx ou Roxas"),
    ("rp-13", "Report 13", "The World That Never Was, primeiro Xemnas"),
]
NOTA_REPORTS = "As fontes trocam 8, 9 e 12 entre Roxas, Luxord e Saïx. Não muda nada: os três são obrigatórios na história."

LIMITS = [
    ("lm-comet", "Fantasia (Comet)", "Donald, ao libertar a Cornerstone of Light"),
    ("lm-flare", "Flare Force", "Donald, no Grim Reaper do Harbor"),
    ("lm-tornado", "Tornado Fusion", "Goofy, no Storm Rider"),
    ("lm-teamwork", "Teamwork", "Goofy, em Barbossa"),
    ("lm-howling", "Howling Moon", "Beast"),
    ("lm-overdrive", "Overdrive", "Auron"),
    ("lm-dragon", "Dragonblaze", "Mulan, depois que o disfarce acaba"),
    ("lm-trick", "Trick Fantasy", "Aladdin"),
    ("lm-applause", "Applause, Applause", "Jack Skellington"),
    ("lm-treasure", "Treasure Isle", "Jack Sparrow"),
    ("lm-pride", "King's Pride", "Simba"),
    ("lm-tron", "Complete Compilement", "Tron"),
    ("lm-eternal", "Eternal Session", "Riku"),
    ("lm-trinity", "Trinity Limit", "Sora, em Pete na The Lock"),
    ("lm-never", "Never Land", "Peter Pan"),
    ("lm-fps", "FPS Mode", "Chicken Little"),
    ("lm-ohana", "Ohana!", "Stitch"),
    ("lm-sonic", "Sonic Rave", "Genie com Valor Form"),
    ("lm-strike", "Strike Raid", "Genie com Wisdom Form"),
    ("lm-arcana", "Final Arcana", "Genie com Master Form"),
    ("lm-infinity", "Infinity", "Genie com Final Form"),
]
NOTA_LIMITS_ROTA = "As fontes não dizem se basta ter o Limit. Use uma vez enquanto o aliado está com você e não precisa voltar por isso."
NOTA_LIMITS = "Se um faltar no fim, use o Limit uma vez com aquele personagem no grupo e olhe de novo."

LINKS = [
    "Sora", "Lingering Will", "Donald", "Goofy", "Kairi", "Riku", "Pete", "Maleficent", "Mickey", "Naminé",
    "Ansem the Wise", "Xehanort", "Xemnas", "Xigbar", "Xaldin", "Vexen", "Lexaeus", "Zexion", "Saïx", "Axel",
    "Demyx", "Luxord", "Marluxia", "Larxene", "Roxas",
]
NOTA_LINKS = "Pede a história inteira, as cinco silhuetas, Sephiroth e Lingering Will."

PERSONAGENS = [
    "Quase tudo vem da história. As fichas que faltam no fim costumam ser de chefes opcionais.",
    "Setzer precisa ser enfrentado no Struggle como Sora. Vencer com Roxas no prólogo não serve para a ficha.",
    "Sephiroth, Lingering Will e as silhuetas também têm ficha.",
    "Abra cada ficha com NEW!, senão a seção não fecha.",
]
NOBODIES = [
    ("Twilight Thorn", "Vem sozinho no prólogo"),
    ("Dusk, Creeper", "Castelo, Twilight Town e Cavern of Remembrance"),
    ("Dragoon, Assassin, Samurai, Sniper", "Castelo e Cavern of Remembrance"),
    ("Dancer, Berserker, Gambler, Sorcerer", "Castelo e Cavern of Remembrance"),
]
HEARTLESS = [
    ("Shadow, Soldier, Neoshadow", "Quase todos os mundos"),
    ("Large Body, Hook Bat, Lance Soldier, Hammer Frame, Gargoyle Knight, Gargoyle Warrior", "Beast's Castle"),
    ("Silver Rock, Fortuneteller, Fat Bandit, Luna Bandit, Fiery Globe, Icy Cube", "Agrabah"),
    ("Emerald Blues", "Halloween Town, Space Paranoids, The Land of Dragons e Agrabah"),
    ("Crimson Jazz", "Hollow Bastion, Beast's Castle, Olympus Coliseum e Agrabah"),
    ("Air Pirate", "Port Royal e The Land of Dragons"),
    ("Trick Ghost, Wight Knight, Creeper Plant, Driller Mole, Graveyard, Toy Soldier", "Halloween Town"),
    ("Rabid Dog, Tornado Step", "Olympus Coliseum e Port Royal"),
    ("Bookmaster", "Hollow Bastion e Space Paranoids"),
    ("Minute Bomb", "Disney Castle, Timeless River e Olympus Coliseum"),
    ("Bulky Vendor", "Raro: The Land of Dragons, Beast's Castle, Olympus Coliseum, Agrabah e Halloween Town"),
    ("Cannon Gun", "Port Royal e Space Paranoids"),
    ("Rapid Thruster", "The Land of Dragons, Timeless River, Port Royal, Agrabah e Pride Lands"),
    ("Morning Star, Armored Knight", "Hollow Bastion e Beast's Castle"),
    ("Aeroplane, Hot Rod", "Timeless River"),
    ("Assault Rider, Nightwalker, Bolt Tower", "The Land of Dragons"),
    ("Strafer, Magnum Loader, Devastator", "Space Paranoids"),
    ("Living Bone, Shaman, Aerial Knocker", "Pride Lands"),
    ("Crescendo", "Olympus Coliseum"),
    ("Surveillance Robot, Watcher", "Hollow Bastion, Port Royal e Space Paranoids"),
    ("Beffudler, Spring Metal, Aerial Viking, Magic Phantom, Runemaster, Iron Hammer", "Cavern of Remembrance"),
    ("Mad Ride, Camo Cannon, Reckless, Lance Warrior, Necromancer, Aerial Champ", "Cavern of Remembrance"),
    ("Chefes: Volcanic Lord, Blizzard Lord, Thresholder, Possessor, Shadow Stalker, Dark Thorn", "Vêm da história"),
    ("Chefes: Illuminator, Grim Reaper, Groundshaker, Prison Keeper, Storm Rider", "Vêm da história"),
    ("Mushroom nº 1 a nº 13", "Os 13 cogumelos"),
]
NOTA_FICHAS = "Nenhuma ficha de inimigo se perde: os comuns voltam em salas que Sora alcança e os chefes são obrigatórios."

MAPAS_EM_BAU = 25
NOTA_MAPAS = (
    "São 40 mapas. 25 vêm de baú, e os outros vêm da história e do treino de Atlantica. "
    "Com os 301 baús abertos e os mundos fechados, o Navigator está pronto."
)
# (nome, prêmio) dos quebra-cabeças
PREMIOS_PUZZLE = {
    "awakening": "AP Boost", "heart": "Serenity Crystal", "duality": "Rare Document",
    "frontier": "Manifest Illusion", "daylight": "Executive's Ring", "sunset": "Grand Ribbon",
}
