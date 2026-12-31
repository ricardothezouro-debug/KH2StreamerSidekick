"""Síntese: receitas, níveis dos Moogles, materiais e a Ultima Weapon."""

from __future__ import annotations

# Na ordem em que a rota passa por eles. O id não muda: é a marca salva de quem já usa o guia.
ORICHALCUM_MAIS = [
    ("om-5", "100 Acre Wood", "Terminar Starry Hill, na segunda ida ao livro."),
    ("om-2", "Space Paranoids, Central Computer Mesa", "Baú, na segunda visita."),
    ("om-1", "Twilight Town, Sunset Terrace", "Baú no terraço do telhado, na terceira visita."),
    ("om-3", "The World That Never Was, The Brink of Despair", "Baú."),
    ("om-4", "Atlantica", "Terminar o capítulo 5."),
    ("om-6", "Olympus Coliseum", "Vencer a Goddess of Fate Cup."),
    ("om-7", "Moogle", "Entregar todos os tipos de material."),
]
ULTIMA = [
    "Receita: Ultimate Recipe, no Basement Corridor da mansão.",
    "Com Energy Crystal marcado: 7 Orichalcum+, 1 Orichalcum, 1 Mythril Crystal, 1 Dense Crystal, 1 Twilight Crystal e 2 Serenity Crystal.",
    "Sem Energy Crystal ela pede 13 Orichalcum+, e só existem 7 no jogo.",
    "A foto mostra a tela certa: Energy Crystal marcado e o número 7 ao lado do Orichalcum+.",
]
# (id, nome, onde)
RECEITAS = [
    ("rc-mega", "Mega-Recipe", "Beast's Castle, Belle's Room"),
    ("rc-star", "Star Recipe", "Disney Castle, Courtyard"),
    ("rc-recovery", "Recovery Recipe", "The Land of Dragons, Mountain Trail"),
    ("rc-queen", "Queen Recipe", "The Land of Dragons, Throne Room"),
    ("rc-skill", "Skill Recipe", "Hollow Bastion, Ansem's Study"),
    ("rc-moon", "Moon Recipe", "Hollow Bastion, Restoration Site"),
    ("rc-king", "King Recipe", "Port Royal, Seadrift Row"),
    ("rc-guard", "Guard Recipe", "100 Acre Wood, The Spooky Cave"),
    ("rc-style", "Style Recipe", "100 Acre Wood, Starry Hill"),
    ("rc-ultimate", "Ultimate Recipe", "Twilight Town, Mansion: Basement Corridor"),
    ("rc-shadows", "Book of Shadows", "Vencer Zexion (silhueta)"),
    ("rc-thunder", "Cloaked Thunder", "Vencer Larxene (silhueta)"),
    ("rc-strength", "Strength Beyond Strength", "Vencer Lexaeus (silhueta)"),
    ("rc-eternal", "Eternal Blossom", "Vencer Marluxia (silhueta)"),
    ("rc-road", "Road to Discovery", "Vencer Vexen (silhueta)"),
    ("rc-rare", "Rare Document", "Completar o quebra-cabeça Duality"),
]
MOOGLES = [
    "LV2 aceita Bright e Energy. LV3 aceita Serenity. LV4 aceita dois extras.",
    "LV5, 6, 7 e 9 cortam pela metade os materiais dos ranks C, B, A e S.",
    "LV8 libera itens novos em Free Development.",
    "Deixe o grosso da síntese para depois do LV9: custa metade.",
]
# (material, Shard, Stone, Gem, Crystal)
MATERIAIS = [
    ("Blazing", "Minute Bomb, Hammer Frame", "Cannon Gun, Tornado Step", "Fiery Globe, Fat Bandit", "Crimson Jazz, Crescendo"),
    ("Frost", "Hook Bat, Lance Soldier", "Aeroplane, Hot Rod", "Fortuneteller, Icy Cube", "Living Bone"),
    ("Lightning", "Rapid Thruster, Bolt Tower", "Emerald Blues, Driller Mole", "Armored Knight, Surveillance Robot", "Strafer, Devastator"),
    ("Lucid", "Trick Ghost, Rabid Dog", "Wight Knight, Graveyard, Toy Soldier", "Bookmaster, Magnum Loader", "Neoshadow"),
    ("Power", "Large Body, Creeper Plant", "Silver Rock, Luna Bandit", "Shaman, Aerial Knocker", "Morning Star"),
    ("Dark", "Shadow, Soldier", "Assault Rider, Nightwalker", "Gargoyle Knight, Gargoyle Warrior", "Air Pirate"),
    ("Dense", "Creeper, Dragoon", "Sniper", "Samurai", "Berserker"),
    ("Twilight", "Dusk, Gambler", "Dancer", "Assassin", "Sorcerer"),
    ("Remembrance", "Cavern of Remembrance", "Cavern of Remembrance", "Cavern of Remembrance", "Cavern of Remembrance"),
    ("Tranquility", "Cogumelos", "Cogumelos", "Cogumelos", "Cogumelos"),
]
META_MATERIAIS = (
    "Meta da rota all-Critical por tipo comum: 30 Shards, 25 Stones, 20 Gems e de 5 a 9 Crystals. "
    "É a conta de uma rota só: use como guia e confira o que falta na tela dos Moogles."
)
DICAS = [
    "Bright, Energy e Serenity caem raramente dos mesmos inimigos. Bulky Vendor também solta.",
    "Equipe Lucky Lucky em todos e Lucky Ring em quem puder.",
    "Transport to Remembrance recoloca Nobodies a cada entrada: bom para Dense, Twilight e Serenity.",
    "Rapid Thruster some rápido em Pride Rock; Bookmaster aparece na Borough; Icy Cube e Fiery Globe na volta por Agrabah.",
]
