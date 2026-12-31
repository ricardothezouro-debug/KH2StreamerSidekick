"""Rota, parte 3: formas, voltas, final e pós-jogo."""

from __future__ import annotations

from .rota_base import baus, parada

F3 = "Uma volta por mundo"
F4 = "Final do jogo"
F5 = "Pós-jogo"


def gm(rota: str, *partes: str) -> list[str]:
    return [f"gm-{rota}-{p}" for p in partes]


PARADAS = [
    parada(
        "formas", F3, "Antes de sair: o plano das voltas",
        "Uma ida a cada mundo, com cada forma subindo no mundo em que ela rende mais.",
        avisos=[
            ("dica", "Por que Agrabah primeiro: Valor e Limit fecham lá sem depender de mais nada. Depois vem Twilight Town, onde Master e Final fecham na torre. Dali em diante você tem os pulos e o voo no máximo, e nenhum mundo pede segunda viagem por causa de peça."),
            ("dica", "Drive acabando? Ainda transformado, vá a um save, escolha World Map e pouse de novo. O medidor volta cheio. Se Sora já voltou ao normal, não funciona."),
            ("dica", "Antes de sair de cada mundo, abra o diário e a lista de materiais dos Moogles. Cada parada diz o que juntar ali. As quantidades são de uma rota só: veja a aba Síntese."),
        ],
        passos=[
            ("chaves", "Em Equipment, dê a Star Seeker para a Valor Form e a Sweet Memories para a Master Form. Deixe Oathkeeper em Sora enquanto treina: ela estica o tempo da transformação."),
            ("aliados", "Ligue Jackpot e Lucky Lucky em Donald e Goofy. Mais munny e mais material em toda luta das voltas."),
        ],
    ),
    parada(
        "volta-ag", F3, "Volta a Agrabah",
        "Valor e Limit no LV7, o cogumelo nº 5, Vexen, o tapete e duas peças.",
        avisos=[
            ("atencao", "Suba Valor e Limit ANTES de vencer o cogumelo nº 5. Ele é o saco de pancada das duas."),
            ("critical", "Vexen pode ser duro nesta altura. Se travar, siga a rota: a Peddler's Shop é ponto de pouso, então voltar só por ele depois é rápido."),
        ],
        passos=[
            ("tesouro", "Pouse em Agrabah e vá à Treasure Room, na Cave of Wonders. Suba as duas formas, vença o cogumelo e pegue Sunset 23."),
            ("genie", "Chame Genie e use as formas dele, uma de cada vez. São quatro Limits do diário de uma vez."),
            ("materiais", "Antes de sair, junte: 20 Blazing Gem (Fiery Globe, Fat Bandit), 6 Blazing Crystal (Crimson Jazz), 20 Frost Gem (Icy Cube, Fortuneteller), 25 Power Stone (Silver Rock, Luna Bandit) e 25 Lightning Stone (Emerald Blues). Volta boa: Agrabah, Bazaar, entrada da Cave of Wonders e Stone Guardians."),
        ],
        pecas=["sunset-41", "sunset-23"],
        lutas=["lt-vexen"], cogumelos=["cg-5"], missoes=["ms-sand", "ms-carpet"],
        formas=["fm-valor", "fm-limit"], limites=["lm-sonic", "lm-strike", "lm-arcana", "lm-infinity"],
    ),
    parada(
        "volta-tt", F3, "Volta a Twilight Town",
        "Master e Final no LV7 na torre. Depois três cogumelos, os trabalhos, os Struggles e Lexaeus.",
        avisos=[
            ("atencao", "A ordem dos adversários do Struggle varia entre as fontes. Siga o que o quadro mostrar e vença dez vezes quando ele pedir."),
        ],
        passos=[
            ("torre", "Pouse na torre primeiro. Na Sorcerer's Loft, suba Master Form com os Gamblers. Depois suba e desça a torre em Final Form até o LV7."),
            ("topo", "Ainda na torre: Sunset 22 na Wardrobe, Sunset 15 na escadaria e o cogumelo nº 8 do lado de fora."),
            ("cartazes", "Só agora vá para a cidade. Poster Duty pede High Jump, Aerial Dodge e Glide no LV3, e com Valor, Master e Final no LV7 você tem os três."),
            ("materiais", "Enquanto sobe a torre, os Nobodies soltam Dense e Twilight. Guarde tudo."),
        ],
        pecas=["sunset-15", "sunset-22", "sunset-10", "sunset-8", "daylight-28", "daylight-22"],
        lutas=["lt-lexaeus"], cogumelos=["cg-8", "cg-12", "cg-7"],
        missoes=["ms-mail", "ms-cargo", "ms-grandstander", "ms-poster", "ms-bumble", "ms-junk", "ms-rave",
                 "ms-hayner", "ms-seifer", "ms-setzer"],
        formas=["fm-master", "fm-final"],
    ),
    parada(
        "volta-oc", F3, "Volta a Olympus Coliseum",
        "Zexion, um cogumelo, Phil e quatro peças do Underworld.",
        passos=[
            ("materiais", "Antes de sair, junte 25 Blazing Stone (Tornado Step) dando voltas pela Cave of the Dead."),
        ],
        pecas=["daylight-25", "daylight-34", "daylight-40", "daylight-46"],
        lutas=["lt-zexion"], cogumelos=["cg-6"], missoes=["ms-phil-treino", "ms-phil-maniac", "ms-phil-1000"],
    ),
    parada(
        "copas-1", F3, "As três primeiras copas",
        "Você já está no Coliseum: vencer agora poupa uma viagem e abre a quarta copa.",
        avisos=[("dica", "Bater a pontuação do diário na mesma vitória economiza uma copa inteira.")],
        lutas=[], missoes=["cp-pp", "cp-cerberus", "cp-titan"],
        trofeus=["rookie", "novice-hero", "artisan-hero"],
    ),
    parada(
        "volta-dc", F3, "Volta a Disney Castle e Timeless River",
        "Três peças e um cogumelo.",
        passos=[
            ("wisdom-resto", "Faltou nível na Wisdom Form? Termine aqui, passando de janela em janela em Timeless River."),
            ("materiais", "Antes de sair, junte nas janelas: 28 Dark Shard (Shadow, Soldier) e 25 Frost Stone (Hot Rod, Aeroplane)."),
        ],
        pecas=["duality-3", "daylight-16", "duality-9"], cogumelos=["cg-11"],
    ),
    parada(
        "volta-pr", F3, "Volta a Port Royal",
        "Larxene, um cogumelo, o skate de Will e três peças.",
        passos=[("harbor", "Sunset 42 fica no Harbor. A rota consultada pega na segunda luta do Grim Reaper. Se você não pegou lá, pegue agora."),
                ("materiais", "Rabid Dog, no Harbor e no navio, solta Lucid Shard. Junte 30 entre aqui e Halloween Town.")],
        pecas=["frontier-7", "daylight-39", "sunset-42"],
        lutas=["lt-larxene"], cogumelos=["cg-10"], missoes=["ms-time"],
    ),
    parada(
        "volta-ht", F3, "Volta a Halloween Town",
        "Pro Skater, os presentes e um cogumelo.",
        passos=[("skate5000", "Pro Skater: fale com Lock em Yuletide Hill, pule na parede que solta presentes e aperte Square sem parar até 5.000 pontos."),
                ("materiais", "Antes de sair, junte: 30 Lucid Shard (Trick Ghost), se não fechou em Port Royal, e 25 Lucid Stone (Graveyard, Toy Soldier, Wight Knight).")],
        pecas=["sunset-21", "sunset-25"], cogumelos=["cg-2"], missoes=["ms-workshop", "ms-gift"],
        trofeus=["pro-skater"],
    ),
    parada(
        "volta-lod", F3, "Volta a The Land of Dragons",
        "As duas peças do Throne Room, a trilha e um cogumelo.",
        passos=[
            ("materiais", "Antes de sair, junte: 30 Frost Shard (Hook Bat), 25 Dark Stone (Nightwalker, Assault Rider), 8 Dark Crystal (Air Pirate) e o que faltar de Lightning Stone (Emerald Blues). A Village Cave com a volta pelo mapa repõe os inimigos."),
        ],
        pecas=["frontier-8", "daylight-8", "daylight-9", "daylight-15", "sunset-43"], cogumelos=["cg-4"],
    ),
    parada(
        "volta-bc", F3, "Volta a Beast's Castle",
        "Marluxia, um cogumelo e duas peças.",
        avisos=[("critical", "Marluxia não olha para o seu HP: o contador em cima de Sora é que decide. Zerou, é game over.")],
        passos=[
            ("materiais", "Antes de sair, junte: 20 Dark Gem (Gargoyle), 30 Blazing Shard (Hammer Frame) e 10 Power Shard (Large Body). Volta boa: The Beast's Room, The West Wing, Secret Passage, Dungeon e de volta ao quarto."),
        ],
        pecas=["daylight-43", "sunset-37"], lutas=["lt-marluxia"], cogumelos=["cg-3"],
    ),
    parada(
        "atlantica", F3, "Atlantica",
        "Cinco músicas em ordem fixa. Não há luta.",
        avisos=[
            ("atencao", "Atlantica precisa estar fechada ANTES do chefe final, senão Lingering Will não aparece e você tem que vencer o final de novo."),
        ],
        passos=[
            ("regra", "Aperte quando o medidor estiver quase no fim, na parte amarela: isso é um Excellent."),
            ("cap1", "Capítulo 1, Swim This Way: termine com pelo menos uma nota. O treino de Sebastian dá o Undersea Kingdom Map."),
            ("cap2", "Capítulo 2, Part of Your World: pede Magnet. Cinco Excellents seguidos."),
            ("cap3", "Capítulo 3, Under the Sea: pede 5 barras de Drive. Aperte Square só quando for o rosto de Ariel."),
            ("cap4", "Capítulo 4, Ursula's Revenge: pede Magnera. No medidor roxo, aperte Cross sem parar."),
            ("cap5", "Capítulo 5, A New Day is Dawning: pede Thundaga. São 30.000 pontos. Não aperte quando aparecer Sebastian. O prêmio inclui 1 dos 7 Orichalcum+."),
            ("repetir", "Repita cada música para marcar as missões do diário e confira antes de sair."),
        ],
        ganha=["Mysterious Abyss", "Blizzaga", "1 Orichalcum+", "Undersea Kingdom Map"],
        pecas=["duality-1", "frontier-11", "frontier-12"],
        missoes=["ms-at-1", "ms-at-2", "ms-at-3", "ms-at-4", "ms-at-5"],
        trofeus=["kindred-spirits"],
    ),
    parada(
        "volta-hb", F3, "Volta a Hollow Bastion",
        "Peças altas da cidade, um cogumelo e o skate de Scrooge.",
        avisos=[
            ("dica", "100 Acre Wood, Space Paranoids e a Cavern of Remembrance ficam todos aqui dentro. As quatro paradas seguidas são uma viagem só."),
        ],
        passos=[
            ("materiais", "Antes de sair, junte: 20 Lucid Gem (Bookmaster, na Borough), 20 Lightning Gem (Armored Knight) e 6 Power Crystal (Morning Star), entre a Great Maw e o Postern."),
        ],
        pecas=["heart-6", "sunset-4", "sunset-12", "frontier-4", "sunset-47"],
        cogumelos=["cg-9"], missoes=["ms-freestyle"],
    ),
    parada(
        "volta-aw", F3, "Volta ao 100 Acre Wood",
        "O livro fica em Merlin's House. As metas do diário nos cinco jogos e duas peças.",
        pecas=["daylight-7", "daylight-14"],
        missoes=["ms-piglet", "ms-rabbit", "ms-kanga", "ms-caverna", "ms-hunny"],
    ),
    parada(
        "volta-sp", F3, "Volta a Space Paranoids",
        "Entre pelo Ansem's Study. Uma peça e o Light Cycle do diário.",
        passos=[
            ("materiais", "Antes de sair, junte 5 Lightning Crystal (Strafer, Devastator)."),
        ],
        pecas=["sunset-44"], missoes=["ms-cycle"],
    ),
    parada(
        "cor", F3, "Cavern of Remembrance",
        "A caverna atrás do Postern. Pede as habilidades de movimento no máximo.",
        avisos=[
            ("critical", "Os inimigos daqui batem bem mais forte que os da história. Se apanhar demais, deixe para o pós-jogo: nada aqui se perde, e a rota volta a Hollow Bastion de qualquer jeito para o nível 99 e as lutas de dados."),
            ("dica", "Quick Run, Aerial Dodge e Glide só chegam ao máximo dentro da forma certa. Troque de forma em cada trecho."),
        ],
        passos=[
            ("entrada", "Entre pelo buraco na parede do Postern."),
            ("abismo", "Mineshaft: vença as ondas nas duas primeiras aberturas e atravesse o vão com Quick Run, em Wisdom Form."),
            ("valvulas", "Mining Area: bata forte nas três válvulas até as três abrirem ao mesmo tempo. As plataformas começam a andar."),
            ("canos", "Mineshaft, segunda parte: passe por cima e por baixo dos canos com Aerial Dodge, em Master Form."),
            ("maquinas", "Engine Chamber: quatro baús. Um fica lá embaixo, no vão entre os canos."),
            ("planar", "Último trecho: plane em Final Form e pegue as três peças no caminho."),
            ("nobodies", "Transport to Remembrance: ondas de Nobodies. O prêmio é Item Slot +1."),
            ("materiais", "Os inimigos daqui são os únicos que soltam Remembrance. Junte os quatro tipos enquanto atravessa."),
            ("jardim", "Garden of Assemblage: use o computador para abrir o atalho até a Restoration Site."),
        ],
        ganha=["Item Slot +1", "Atalho para o Garden of Assemblage"],
        baus=baus("hb", (23, 45)),
        pecas=["sunset-9", "sunset-6", "sunset-30", "sunset-14", "sunset-16", "sunset-19", "sunset-27",
               "sunset-1", "sunset-40", "sunset-32", "sunset-36"],
    ),
    parada(
        "tw-2", F4, "The World That Never Was: até o último save",
        "Luxord, Saïx, o reencontro e o primeiro Xemnas.",
        avisos=[
            ("critical", "Contra Luxord e Saïx, escolha Final Form no menu: ela nunca vira Antiform e ainda zera a conta. As outras formas são arriscadas aqui, porque contra a Organization a chance de Antiform sobe muito. Contra o primeiro Xemnas Sora está sozinho, e sozinho a Antiform não vem: use Limit Form."),
            ("atencao", "O save do Altar of Naught ainda deixa sair. A porta depois dele, não. Pare ali e faça a lista da aba Porta final."),
        ],
        passos=[
            ("reunion", "Depois de Saïx, Riku e Kairi voltam. É o troféu Reunion."),
            ("ruina", "Ruin and Creation's Passage: quatro baús, Sunset 11 e Sunset 17."),
            ("alto", "Com Glide no LV3, pegue Sunset 20 na Twilight's View e Daylight 17 na Naught's Skyway."),
            ("nivel", "Altar of Naught e Twilight's View, ida e volta, rendem muita EXP. Uma rota all-Critical sobe aqui até o nível 69 ou 70."),
        ],
        chefes=[
            ("Luxord", "A barra de tempo é a vida dos dois. Bater nele tira tempo. Nos jogos de carta, siga o que a tela pede e pause para ler."),
            ("Saïx", "Com a barra Berserk cheia, corra e espere a clava cair. Pegue e use Berserk nele. Fora disso, Guard e combo."),
            ("Xemnas (Memory's Skyscraper)", "Sora luta sozinho. Guard ou Reflect no combo e bata em seguida. Quando ele prender você, siga os botões que aparecerem."),
        ],
        ganha=["Max HP +5 três vezes", "Max MP +10", "Os Ansem Reports que faltavam"],
        baus=baus("tw", (16, 19)), pecas=["sunset-11", "sunset-17", "sunset-20", "daylight-17"],
        trofeus=["reunion"],
        limites=["lm-eternal"],
    ),
    parada(
        "final", F4, "Batalha final",
        "Depois da porta não há volta até os créditos.",
        avisos=[
            ("atencao", "Só entre depois de fechar TODOS os mundos, com Atlantica e 100 Acre Wood. Sem isso Lingering Will não aparece e você repete o final inteiro. Não perde o troféu, perde tempo."),
            ("atencao", "Quando os créditos acabarem, SALVE. É esse save que abre o pós-jogo."),
        ],
        passos=[
            ("salvar", "Salve no Altar of Naught em um espaço separado."),
            ("fortaleza", "Fortaleza: corte os prédios com os botões de reação e jogue inimigos no núcleo para quebrar os dois cilindros. No aviso, Stunt Dodge. No núcleo de energia, limpe a sala e use Fail-Safe."),
            ("armadura", "Xemnas de armadura, no trono: Mickey pode aparecer se você cair aqui."),
            ("dragao", "Dragão: no planador, absorva os tiros com Drain até encher a barra e dispare o Megalaser."),
            ("armadura2", "Xemnas de armadura outra vez, com Riku: pule sem parar, plane e chegue perto dos prédios que voam para usar o botão de reação."),
            ("ultimo", "Xemnas final, com Riku: quando Sora ficar preso, você controla Riku. Corra até Sora e use Rescue. No fim, aperte Reflect sem parar para devolver os lasers."),
            ("creditos", "Veja os créditos e salve."),
        ],
        trofeus=["critical-competitor", "proud-player", "ambitious-adventurer"],
    ),
    parada(
        "pos-nave", F5, "Todas as missões de nave",
        "Os quatro troféus de nave de uma vez.",
        avisos=[("dica", "Dá para adiantar rotas entre um mundo e outro, se as missões já estiverem abertas no seu mapa. Veja a aba Gummi.")],
        gummi=[x for r in ("asteroid",) for x in gm(r, "lv", "m2", "kingdom", "ex")]
        + [x for r in ("stardust", "phantom", "splash", "floating", "ancient", "broken", "sunlight")
           for x in gm(r, "lv", "m2", "ex")]
        + gm("dreadnought", "lv", "m1", "m2", "m3", "ex"),
        trofeus=["veteran-pilot", "ace-pilot", "gummi-ship-collector", "top-gun"],
    ),
    parada(
        "pos-cogumelos", F5, "Os cogumelos que faltam",
        "O nº 1 só existe depois dos créditos. O nº 13 só vem com os outros doze, em Hollow Bastion, onde a rota continua.",
        cogumelos=["cg-1", "cg-13"], trofeus=["mushroom-master"],
    ),
    parada(
        "nivel-99", F5, "Nível 99",
        "No mesmo lugar do cogumelo nº 13 e das lutas de dados. Cada nível conta no Critical.",
        avisos=[("atencao", "Confira que No Experience está DESLIGADA e que Gull Wing está equipada.")],
        passos=[
            ("laco", "Cavern of Remembrance: Mineshaft para o Garden of Assemblage e de volta, vencendo os Nobodies."),
            ("boost", "Experience Boost dobra o ganho com a vida abaixo da metade. Tire os ataques dos aliados, porque o que eles matam não recebe o bônus."),
            ("summon7", "Aproveite para subir a Summon Gauge ao LV7 com Peter Pan."),
        ],
        trofeus=["level-master"],
    ),
    parada(
        "pos-dados", F5, "As 13 lutas de dados",
        "Garden of Assemblage. A ordem abaixo é a da rota all-Critical.",
        lutas=["lt-d-roxas", "lt-d-luxord", "lt-d-axel", "lt-d-larxene", "lt-d-marluxia", "lt-d-saix", "lt-d-lexaeus",
               "lt-d-xemnas", "lt-d-vexen", "lt-d-zexion", "lt-d-xigbar", "lt-d-xaldin", "lt-d-demyx"],
        baus=baus("hb", 46), trofeus=["to-rule-them-all"],
    ),
    parada(
        "pos-chefes", F5, "Sephiroth e Lingering Will",
        "Sephiroth ainda em Hollow Bastion, e depois Lingering Will no Disney Castle.",
        avisos=[("dica", "Sephiroth já está aberto desde a segunda visita a Space Paranoids. Se quiser tentar antes, pode.")],
        lutas=["lt-sephiroth", "lt-lingering"], missoes=["ms-sephiroth"],
        trofeus=["one-winged-angel", "lingering-will"],
    ),
    parada(
        "copa-destino", F5, "Goddess of Fate Cup",
        "A copa que dá 1 dos 7 Orichalcum+. Vem antes da síntese por isso.",
        avisos=[
            ("atencao", "Sem esta copa a Ultima Weapon não fecha: o prêmio é 1 dos 7 Orichalcum+ do jogo."),
            ("dica", "Ela abre com as três primeiras copas vencidas e a primeira luta com Xemnas feita. Se quiser, dá para vencer antes do final."),
        ],
        missoes=["cp-destino"], trofeus=["true-hero"],
    ),
    parada(
        "pos-sintese", F5, "Síntese completa e quebra-cabeças",
        "Craftsman e Puzzler. É onde um erro custa horas.",
        avisos=[
            ("atencao", "Só existem 7 Orichalcum+ no jogo e a Ultima Weapon pede 13. Com um Energy Crystal marcado na receita, ela pede 7. Se a tela mostrar 13, nada se perdeu: falta marcar o Energy Crystal."),
            ("atencao", "Salve em um espaço separado antes de sintetizar."),
        ],
        passos=[
            ("energy", "Guarde 1 Energy Crystal para a Ultima Weapon desde já e não gaste o último em outra receita. Ele cai de Shaman e Neoshadow, com sorte baixa."),
            ("materiais", "Seguindo os passos de material de cada mundo, aqui só falta completar. Compare a lista dos Moogles com a aba Síntese."),
            ("receitas", "Faça uma unidade de cada item de Recipes, Free Development e Creations."),
            ("ultima", "Faça a Ultima Weapon com Energy Crystal marcado e 7 Orichalcum+ na tela."),
        ],
        trofeus=["craftsman", "puzzler"],
        orichalcum=["om-7"], puzzles=["awakening", "heart", "duality", "frontier", "daylight", "sunset"],
    ),
    parada(
        "copas-2", F5, "As quatro copas Paradox",
        "As últimas lutas do jogo.",
        avisos=[
            ("atencao", "Hades Paradox pede todas as formas no LV7, a Summon Gauge no LV7, todas as outras copas e a segunda visita a Space Paranoids."),
            ("critical", "Faça a Hades Paradox por último, no nível 99, com a melhor síntese pronta."),
        ],
        missoes=["cp-pp-p", "cp-cerberus-p", "cp-titan-p", "cp-hades-p"],
        trofeus=["coliseum-competitor", "coliseum-star", "hero-of-the-coliseum", "coliseum-champion"],
    ),
    parada(
        "diario-final", F5, "Fechar o diário e a platina",
        "Abrir cada seção de Collection até aparecer a marca de completo.",
        avisos=[
            ("atencao", "Os troféus do diário só saem quando você ABRE a seção completa no diário. Se um não veio, entre e veja as fichas marcadas com NEW!."),
        ],
        passos=[
            ("secoes", "Abra uma por uma: Ansem Reports, Character Files, The Heartless, The Nobodies, Treasures, Puzzle Pieces, Maps, Missions, Minigames, Limits, Synthesis Notes e Character Links."),
            ("faltando", "Achou ??? em alguma? A aba Diário diz onde cada entrada aparece."),
        ],
        trofeus=["searcher", "professor", "heartless-highbrow", "nobody-know-it-all", "treasure-hunter", "navigator",
                 "conqueror", "minigame-maniac", "limit-master", "seeker", "kh2-master"],
    ),
]
