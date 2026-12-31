"""Rota, parte 2: Hollow Bastion em guerra, segundas visitas e o castelo."""

from __future__ import annotations

from .rota_base import baus, parada

F2 = "Segundas visitas"

PARADAS = [
    parada(
        "hb-2", F2, "Hollow Bastion: o computador de Ansem",
        "Atravessar os Corridors até o Ansem's Study e entrar em Space Paranoids.",
        avisos=[
            ("dica", "Bookmaster ignora quase toda magia. Use Reflect, Magnet ou golpes."),
        ],
        passos=[
            ("bailey", "Bailey: fale com Yuna, Rikku e Paine. No Armored Knight, Rising Sun acerta o grupo todo."),
            ("postern", "Postern: três baús e a peça Daylight 5."),
            ("robos", "Surveillance Robot: Snag e depois Sparkle Ray varrem a sala. Deixe um deles para o fim de cada onda."),
            ("corredores", "Corridors: quatro baús. No Ansem's Study há mais um, com a Skill Recipe."),
            ("computador", "Use o computador para entrar em Space Paranoids."),
        ],
        ganha=["Skill Recipe"],
        baus=baus("hb", (6, 13)), pecas=["daylight-5"],
    ),
    parada(
        "sp-1", F2, "Space Paranoids: primeira visita",
        "Conhecer Tron, pegar Master Form no meio do caminho e parar o Hostile Program.",
        avisos=[
            ("atencao", "No meio desta visita você volta ao Ansem's Study. Examine o desenho na parede para ganhar Master Form e abra o baú que fica no corredor."),
            ("dica", "Strafers absorvem Thunder. Use golpes ou outro elemento."),
        ],
        passos=[
            ("cela", "Pit Cell: bata na porta e use Freeze. Dois baús."),
            ("canyon", "Canyon: quatro baús, Daylight 38 e o terminal de Access Computer (siga o cubo vermelho até ele ficar azul e bata)."),
            ("master", "De volta a Hollow Bastion: examine o desenho no Ansem's Study (Master Form) e abra o baú do corredor da Heartless Manufactory."),
            ("moto", "Light Cycle: L1 e R1 viram, Square investe, Cross ataca, Circle defende."),
            ("monitores", "Dataspace: encha o medidor, congele um monitor com Freeze e repita até os três."),
            ("torre", "I/O Tower: dois baús no Hallway e dois na Communications Room. Use Reflect nos tiros do Devastator, que Guard não segura bem."),
        ],
        chefes=[
            ("Hostile Program", "Chegue perto com Quick Run e bata para ele soltar os blocos. Medidor cheio, use Freeze e entre em forma. Quando ele se soltar, dá voltas na borda: fique no meio."),
        ],
        ganha=["Master Form", "Drive Gauge +1", "Vicinity Break", "Photon Debugger", "Max HP +5"],
        baus=baus("sp", (1, 10)) + baus("hb", 14), pecas=["daylight-38"],
    ),
    parada(
        "hb-3", F2, "Hollow Bastion: Battle of 1000 Heartless",
        "A maior batalha da história. Traga Ethers e Hi-Potions.",
        avisos=[
            ("critical", "Contra a Organization a chance de Antiform sobe muito, e ela não se cura. Só use Drive contra Demyx com Donald ou Goofy caído, que trava a Antiform. Com os dois de pé, lute sem Drive."),
            ("atencao", "Depois da batalha, volte à Restoration Site, fale com Yuna no Postern e abra o baú da Gull Wing. Ela aumenta a EXP e serve até o nível 99."),
            ("dica", "O buraco no Postern é a entrada da Cavern of Remembrance. É cedo demais para ela."),
        ],
        passos=[
            ("aliados", "Lute em sequência com Yuffie, Leon, Tifa e Cloud. A barreira só abre quando a sala fica vazia."),
            ("fissura", "Crystal Fissure: abra os quatro baús (um tem Torn Pages) e salve."),
            ("mil", "Great Maw: Rising Sun nos Armored Knights, Snag e Sparkle Ray nos robôs. É mais longa do que difícil."),
            ("yuna", "Restoration Site: dois baús. Postern: fale com Yuna e abra o baú da Gull Wing."),
        ],
        chefes=[
            ("Demyx", "Ele abre com 50 clones em 40 segundos e depois manda 10 em 15 segundos. Bata em um e use Wild Dance para levar vários. Entre as rodadas, Guard ou Reflect nas bolhas e Show Stealer quando ele marchar na sua direção."),
        ],
        ganha=["Blizzara", "Cura", "Armor Slot +1", "Gull Wing", "Ansem Report 1"],
        baus=baus("hb", (15, 21)),
        limites=["lm-ohana"],
    ),
    parada(
        "lod-2", F2, "The Land of Dragons: segunda visita",
        "Caçar o dragão Storm Rider.",
        avisos=[
            ("dica", "No Checkpoint pode aparecer um Bulky Vendor, que solta material raro. Quanto antes você usar o botão dele, menor o prêmio: espere a vida cair."),
        ],
        passos=[
            ("cume", "Village, Ridge e Summit. O homem misterioso é uma luta curta."),
            ("praca", "Imperial Square: Snipers. Use Warp Snipe para devolver o tiro."),
            ("trono", "Throne Room: oito baús, um deles com Torn Pages e outro com a Queen Recipe."),
        ],
        chefes=[
            ("Storm Rider", "Quebre os chifres das asas para derrubá-lo e bata nos chifres da cabeça. Use Hang On quando ele girar, Slide e Vertigo Toss no mergulho. Guard ou Reflect nos raios. Mickey pode aparecer."),
        ],
        ganha=["Thundara"],
        baus=baus("lod", (14, 21)), trofeus=["above-honor"],
    ),
    parada(
        "bc-2", F2, "Beast's Castle: segunda visita",
        "Vencer Xaldin na ponte. É a luta de história mais dura do Critical.",
        avisos=[
            ("critical", "Xaldin mata em um combo. Salve antes, leve Reflect no atalho e só use Drive com um aliado caído, que trava a Antiform. Contra a Organization ela aparece muito mais."),
            ("dica", "Depois de convencer Beast, o emblema de Marluxia aparece no quarto dele. Deixe para a volta."),
        ],
        passos=[
            ("dragoons", "Nos Dragoons, use Learn para guardar Jumps e gaste em seguida."),
            ("beast", "Fale com Beast no quarto dele para ganhar Rumbling Rose e o mapa Castle Walls."),
            ("peca", "Sunset 28 flutua sobre a Bridge. Pegue durante a luta ou logo depois."),
        ],
        chefes=[
            ("Xaldin", "Aperte Learn sem parar nas investidas para guardar até nove Jumps. Gaste um Jump, emende um combo no ar e saia. Fuja das estocadas com Quick Run ou Dodge Roll e devolva o vento com Reflect. No raio final que varre a ponte, use Jump. Mickey pode aparecer."),
        ],
        ganha=["Rumbling Rose", "Reflera", "Max HP +5", "Ansem Report 4"],
        pecas=["sunset-28"], trofeus=["a-budding-romance"],
        limites=["lm-tornado"],
    ),
    parada(
        "oc-2", F2, "Olympus Coliseum: segunda visita",
        "Libertar Auron e vencer Hades.",
        passos=[
            ("copa", "Fale com Pain para entrar na Hades Cup. A história para depois de duas rodadas."),
            ("estatua", "Vá até Hades' Chamber, vença os Dusks e pegue Auron's Statue. Salve na Underworld Entrance antes de voltar."),
        ],
        chefes=[
            ("Hades", "Vermelho não leva dano. Fique perto de Hercules e use Aura Sphere para deixá-lo azul, aí bata. Quando ele gritar That's it!, afaste-se do anel de fogo."),
        ],
        ganha=["Guardian Soul", "Magnet Burst", "Max HP +5", "Abre a Titan Cup"],
        trofeus=["hail-the-hero"],
    ),
    parada(
        "pr-2", F2, "Port Royal: segunda visita",
        "Recuperar os medalhões e quebrar a maldição.",
        avisos=[
            ("atencao", "Coloque Donald no grupo antes de voltar para Port Royal: a segunda luta contra o Grim Reaper pede magia."),
        ],
        passos=[
            ("navio", "The Black Pearl: Daylight 45 no convés e Daylight 36 na cabine do capitão."),
            ("interceptor", "Interceptor's Hold: baú do Feather Charm (Peter Pan), Sunset 5 e save."),
            ("medalhoes", "São quatro medalhões: Seadrift Row, Seadrift Keep e dois na Isla de Muerta. Persiga o Nobody antes do tempo acabar. Se ele fugir, procure na próxima sala."),
            ("dados", "Gambler: responda ao jogo com Stop Dice."),
            ("naufragio", "Seadrift Row: três baús e Sunset 39. Seadrift Keep: três baús, Daylight 33 e Sunset 33 (quebre a âncora)."),
        ],
        chefes=[
            ("Grim Reaper, primeira luta", "Ele quase não ataca. Mickey pode aparecer aqui."),
            ("Grim Reaper, segunda luta", "Com medalhões ele não leva dano. Derrube-os com Blizzard ou Thunder e devolva ao baú. Quando ele tentar levar tudo, Hinder e depois Loot Launch. São três vezes."),
        ],
        ganha=["Magnera", "Horizontal Slash", "Feather Charm (Peter Pan)", "Ansem Report 6"],
        baus=baus("pr", (15, 21)),
        pecas=["daylight-45", "daylight-36", "sunset-5", "sunset-39", "daylight-33", "sunset-33"],
        trofeus=["lifting-the-curse"],
    ),
    parada(
        "ag-2", F2, "Agrabah: segunda visita",
        "Voar no tapete, abrir a torre e vencer Jafar.",
        avisos=[
            ("dica", "O emblema de Vexen aparece na Peddler's Shop depois que a loja é reconstruída. Deixe para a volta."),
        ],
        passos=[
            ("ruinas", "Sandswept Ruins: Sunset 18 e Daylight 35 ficam sob os dois primeiros arcos, Daylight 41 na ponte quebrada."),
            ("chaves", "Acerte com magia as chaves de Thunder e Blizzard primeiro. A de Fire fica por último: ela dispara o relógio, e você tem menos de um minuto para voltar à torre."),
            ("camara", "Ruined Chamber: dois baús, um com Torn Pages."),
        ],
        chefes=[
            ("Jafar", "Bata nas mãos quando ele fizer pose, depois na cabeça. Guarde a barriga para quando Roll Up aparecer, que atordoa mais tempo. Quando ele jogar prédios, só defenda."),
        ],
        ganha=["Firaga", "Wishing Lamp"],
        baus=baus("ag", (25, 26)), pecas=["sunset-18", "daylight-35", "daylight-41"],
        trofeus=["what-friends-are-for"],
        limites=["lm-never", "lm-flare"],
    ),
    parada(
        "ht-2", F2, "Halloween Town: segunda visita",
        "Recuperar os presentes e enfrentar o experimento.",
        passos=[
            ("fabrica", "Toy Factory: Daylight 44. Lá em cima, zere a vida de Lock, Shock e Barrel e use Capture depressa."),
            ("presentes", "Pegue os presentes na praça e no cemitério."),
            ("embrulho", "Gift Wrapping da história: 100 pontos. Cross atira, Triangle recarrega, e errar não custa nada. A meta de 150 do diário fica para a volta."),
        ],
        chefes=[
            ("The Experiment", "Ataque nas pausas. Quando ele se soltar em pedaços, não bata no torso girando: espere Kickspring e jogue ele nas outras partes."),
        ],
        ganha=["Decisive Pumpkin", "Item Slot +1", "Max HP +5"],
        pecas=["daylight-44"], trofeus=["the-gift-of-love"],
    ),
    parada(
        "pl-2", F2, "Pride Lands: segunda visita",
        "Vencer o Groundshaker.",
        passos=[
            ("hienas", "Elephant Graveyard: alcance as hienas com Running Tackle e emende o combo. O Limit de Simba ajuda."),
            ("oasis", "Encontre Simba no Oasis e siga para as Wastelands."),
            ("materiais", "Antes de sair, junte aqui, porque a rota não volta a este mundo: 20 Power Gem (Shaman, Aerial Knocker), 6 Frost Crystal (Living Bone), 25 Lightning Shard (Rapid Thruster, em Pride Rock) e 3 Energy Crystal (Shaman, queda rara). A volta Stone Hollow, Oasis e save repõe os inimigos."),
        ],
        chefes=[
            ("Groundshaker", "Use proteção contra trovão. Suba com Leap, use Fend na boca e bata nos olhos e no cavaleiro."),
        ],
        ganha=["Thundaga", "Accessory Slot +1", "Max HP +5"],
        trofeus=["return-of-the-king"],
    ),
    parada(
        "aw-2", F2, "100 Acre Wood: as cinco Torn Pages",
        "Com as cinco páginas na mão, feche o livro inteiro numa ida.",
        avisos=[
            ("atencao", "Conte as páginas: Disney Castle (Library), Pride Lands (Oasis), Hollow Bastion (Crystal Fissure), The Land of Dragons (Throne Room) e Agrabah (Ruined Chamber)."),
            ("atencao", "Fechar o livro conta para o final secreto e para o Lingering Will aparecer."),
        ],
        passos=[
            ("piglet", "Piglet's House: três baús, Daylight 26 e A Blustery Rescue."),
            ("rabbit", "Rabbit's House: três baús, Daylight 19 e Hunny Slider."),
            ("kanga", "Kanga's House: três baús, Daylight 13 e Balloon Bounce (10 balões na primeira vez)."),
            ("caverna", "The Spooky Cave: seis baús, Daylight 20 e The Expotition. Abra os baús antes de falar com Pooh."),
            ("colina", "Starry Hill: dois baús e The Hunny Pot. Terminar a história daqui dá 1 dos 7 Orichalcum+."),
            ("metas", "As metas do diário nesses cinco jogos são mais altas. Elas ficam na parada de volta."),
        ],
        ganha=["Curaga", "Sweet Memories", "1 Orichalcum+"],
        baus=baus("aw", (4, 20)),
        pecas=["daylight-26", "daylight-19", "daylight-13", "daylight-20"],
        trofeus=["always-together"],
    ),
    parada(
        "sp-2", F2, "Space Paranoids: segunda visita",
        "Destruir o MCP. Libera Sephiroth.",
        passos=[
            ("estudo", "Antes de entrar: Cosmic Chain no baú da Heartless Manufactory, Sunset 48 atrás da porta e Daylight 24 lá dentro."),
            ("veleiro", "Solar Sailer: limpe os Heartless rápido, porque peso demais para o barco. O Limit de Tron resolve. Sunset 3 fica nesta sala."),
            ("mesa", "Central Computer Mesa: quatro baús, um com Orichalcum+. Salve."),
            ("peca-mcp", "Sunset 46 fica na sala do MCP. Pegue durante a luta."),
        ],
        chefes=[
            ("Sark e MCP", "Sark sozinho é fácil. Gigante, bata nas pernas para ele cair e depois na cabeça. Quebre as paredes do MCP e use Delete com Tron no grupo, apertando sem parar."),
        ],
        ganha=["Reflega", "Sleeping Lion", "Explosion", "Max HP +5", "1 Orichalcum+"],
        baus=baus("hb", 22) + baus("sp", (11, 14)),
        pecas=["sunset-48", "daylight-24", "sunset-3", "sunset-46"], trofeus=["electric-spark"],
        limites=["lm-tron"],
    ),
    parada(
        "tt-3", F2, "Twilight Town: terceira visita",
        "Encontrar a outra Twilight Town e o caminho para o castelo.",
        avisos=[
            ("dica", "Enquanto esta visita estiver em andamento, o emblema de Lexaeus na Sandlot some. Ele volta depois."),
            ("dica", "A rota aérea Assault of the Dreadnought aparece aqui. Destrua os prédios grandes do começo para juntar peças de nave."),
        ],
        passos=[
            ("subsolo", "Underground Concourse: quatro baús, Sunset 45 e 38. Tunnelway: dois baús e Sunset 31."),
            ("terraco", "Sunset Terrace: quatro baús, um com Orichalcum+, e Sunset 7. Sunset Hill: Sunset 2 e 13."),
            ("mansao", "Diante da mansão, vença os Nobodies com Mickey. Lá dentro: Daylight 32 no Foyer, Sunset 24 na White Room, Daylight 31 na Pod Room e a Ultimate Recipe no Basement Corridor."),
            ("senha", "Computer Room: fale com Pence e responda Sea-Salt Ice Cream."),
            ("outra", "Na outra Twilight Town, pegue Daylight 23 na Computer Room antes de descer."),
            ("axel", "Betwixt and Between: vença os Nobodies com Axel."),
        ],
        ganha=["Bond of Flame", "Ultimate Recipe", "Max HP +5", "Ansem Report 10", "1 Orichalcum+"],
        baus=baus("tt", (23, 39)),
        pecas=["sunset-45", "sunset-38", "sunset-31", "sunset-7", "sunset-2", "sunset-13",
               "daylight-32", "sunset-24", "daylight-31", "daylight-23"],
        trofeus=["a-taste-of-the-past"],
    ),
    parada(
        "tw-1", F2, "The World That Never Was: até Proof of Existence",
        "Ganhar Final Form, fazer as 13 Antiforms, fechar Wisdom Form e abrir o save que deixa sair do castelo.",
        avisos=[
            ("atencao", "Não avance até o fim agora. Salve em Proof of Existence, saia para o World Map e faça as voltas. Este save deixa ir e vir."),
            ("dica", "Corroded by Darkness: a Two Become One leva sempre a Final Form ou a Antiform. Troque de forma em Memory's Skyscraper, saia da sala e volte até contar 13 Antiforms. A contagem vale para o jogo todo."),
        ],
        passos=[
            ("travessia", "Fragment Crossing: quatro baús. Não há minimapa nesta sala."),
            ("arranha", "Memory's Skyscraper: três baús e Sunset 35."),
            ("anti", "Equipe Two Become One, com Donald e Goofy de pé, e entre em Valor, Wisdom, Limit ou Master no meio da luta até fechar 13 Antiforms. Para liberar a Final Form no caminho, tenha 5 barras de Drive a cada troca."),
            ("wisdom7", "Com a Final Form liberada, o limite das formas sobe para LV7. Troque a Two Become One por outra Keyblade e feche Wisdom Form aqui, nos Shadows da Fragment Crossing."),
            ("beira", "The Brink of Despair: dois baús, um com Orichalcum+."),
            ("subida", "Nothing's Call tem dois baús. Crooked Ascension tem Sunset 26. Twilight's View tem o Cosmic Belt e um save."),
            ("oblivion", "Depois de Xigbar, Naught's Skyway: três baús. Você ganha Oblivion."),
            ("saida", "Proof of Existence: pegue Sunset 34, salve e saia para o World Map."),
        ],
        chefes=[
            ("Roxas", "Sora luta sozinho, e Roxas já abre atacando: comece no Guard ou no Reflect. Guard na investida final do combo dele deixa Roxas tonto. Se ele puxar você para um duelo, escolha The End no instante em que aparecer: você toma as Keyblades dele. Limit Form funciona sem aliado, e com Sora sozinho a Antiform não vem. Não confia no tempo do duelo? Fuja do duelo com Reflect ou planando."),
            ("Xigbar", "Ele atira de longe e muda o formato da sala. Use Warp Snipe para devolver os tiros e Reflect na rajada final."),
        ],
        ganha=["Two Become One", "Final Form", "Oblivion", "Combo Master", "Max MP +10", "Max HP +5", "Ansem Reports 3 e 8", "1 Orichalcum+"],
        baus=baus("tw", (1, 15)), pecas=["sunset-35", "sunset-26", "sunset-34"],
        trofeus=["corroded-by-darkness"],
        formas=["fm-wisdom"],
    ),
]
