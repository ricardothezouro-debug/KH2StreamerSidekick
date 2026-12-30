"""Rota, parte 3: formas, voltas, final e pós-jogo."""

from __future__ import annotations

from .rota_base import baus, parada

F3 = "Voltas com as formas no máximo"
F4 = "Final do jogo"
F5 = "Pós-jogo"


def gm(rota: str, *partes: str) -> list[str]:
    return [f"gm-{rota}-{p}" for p in partes]


PARADAS = [
    parada(
        "formas", F3, "Subir as formas até o LV7",
        "As formas dão pulo, corrida e voo para Sora. Quase toda peça que sobrou depende disso.",
        avisos=[
            ("dica", "Antes de voltar aos mundos, leve pelo menos Valor, Master e Final ao LV7. High Jump LV3, Aerial Dodge LV3 e Glide LV3 alcançam todas as peças que faltam."),
            ("dica", "Drive acabando? Ainda transformado, vá a um save, escolha World Map e pouse de novo. O medidor volta cheio. Se Sora já voltou ao normal, não funciona."),
        ],
        passos=[
            ("valor", "Valor ao LV7: ganha por golpe que acerta. Combo no ar, sem fechar. O cogumelo da Treasure Room, em Agrabah, aguenta tudo isso."),
            ("limit", "Limit ao LV7: ganha a cada finalização de Limit, mesmo errando. Mesmo lugar, com Ethers."),
            ("wisdom", "Wisdom ao LV7: ganha por Heartless derrotado. As janelas de Timeless River e a volta por Agrabah rendem bem."),
            ("master", "Master ao LV7: ganha por orbe de Drive, e a grande vale 3. Equipe Jackpot em todos e lute em The Land of Dragons ou Timeless River."),
            ("final", "Final ao LV7: só conta Nobody derrotado. Volte ao castelo e repita Naught's Skyway."),
            ("summon", "Summon Gauge: chame um aliado sempre que o Drive sobrar. As copas Paradox pedem LV5 e depois LV7."),
        ],
    ),
    parada(
        "volta-tt", F3, "Volta a Twilight Town",
        "Três cogumelos, todos os trabalhos, os Struggles e Lexaeus.",
        avisos=[
            ("atencao", "A ordem dos adversários do Struggle varia entre as fontes. Siga o que o quadro mostrar e vença dez vezes quando ele pedir."),
        ],
        passos=[
            ("cartazes", "Poster Duty pede as três habilidades de movimento no LV3. Se não alcançar, volte depois das formas."),
        ],
        pecas=["sunset-15", "sunset-22", "sunset-10", "sunset-8", "daylight-28", "daylight-22"],
        lutas=["lt-lexaeus"], cogumelos=["cg-8", "cg-12", "cg-7"],
        missoes=["ms-mail", "ms-cargo", "ms-grandstander", "ms-poster", "ms-bumble", "ms-junk", "ms-rave",
                 "ms-hayner", "ms-seifer", "ms-setzer"],
    ),
    parada(
        "volta-hb", F3, "Volta a Hollow Bastion",
        "Peças altas da cidade, um cogumelo e o skate de Scrooge.",
        pecas=["heart-6", "sunset-4", "sunset-12", "frontier-4", "sunset-47"],
        cogumelos=["cg-9"], missoes=["ms-freestyle"],
    ),
    parada(
        "volta-lod", F3, "Volta a The Land of Dragons",
        "As duas peças do Throne Room, a trilha e um cogumelo.",
        pecas=["frontier-8", "daylight-8", "daylight-9", "daylight-15", "sunset-43"], cogumelos=["cg-4"],
    ),
    parada(
        "volta-bc", F3, "Volta a Beast's Castle",
        "Marluxia, um cogumelo e duas peças.",
        avisos=[("critical", "Marluxia não olha para o seu HP: o contador em cima de Sora é que decide. Zerou, é game over.")],
        pecas=["daylight-43", "sunset-37"], lutas=["lt-marluxia"], cogumelos=["cg-3"],
    ),
    parada(
        "volta-oc", F3, "Volta a Olympus Coliseum",
        "Zexion, um cogumelo, Phil e quatro peças do Underworld.",
        pecas=["daylight-25", "daylight-34", "daylight-40", "daylight-46"],
        lutas=["lt-zexion"], cogumelos=["cg-6"], missoes=["ms-phil-treino", "ms-phil-maniac", "ms-phil-1000"],
    ),
    parada(
        "volta-dc", F3, "Volta a Disney Castle e Timeless River",
        "Três peças e um cogumelo.",
        pecas=["duality-3", "daylight-16", "duality-9"], cogumelos=["cg-11"],
    ),
    parada(
        "volta-pr", F3, "Volta a Port Royal",
        "Larxene, um cogumelo, o skate de Will e três peças.",
        passos=[("harbor", "Sunset 42 fica no Harbor. A rota consultada pega na segunda luta do Grim Reaper. Se você não pegou lá, pegue agora.")],
        pecas=["frontier-7", "daylight-39", "sunset-42"],
        lutas=["lt-larxene"], cogumelos=["cg-10"], missoes=["ms-time"],
    ),
    parada(
        "volta-ag", F3, "Volta a Agrabah",
        "Vexen, um cogumelo, o tapete e duas peças.",
        pecas=["sunset-41", "sunset-23"],
        lutas=["lt-vexen"], cogumelos=["cg-5"], missoes=["ms-sand", "ms-carpet"],
    ),
    parada(
        "volta-ht", F3, "Volta a Halloween Town",
        "Pro Skater, os presentes e um cogumelo.",
        passos=[("skate5000", "Pro Skater: fale com Lock em Yuletide Hill, pule na parede que solta presentes e aperte Square sem parar até 5.000 pontos.")],
        pecas=["sunset-21", "sunset-25"], cogumelos=["cg-2"], missoes=["ms-workshop", "ms-gift"],
        trofeus=["pro-skater"],
    ),
    parada(
        "volta-sp", F3, "Volta a Space Paranoids",
        "Uma peça e o Light Cycle do diário.",
        pecas=["sunset-44"], missoes=["ms-cycle"],
    ),
    parada(
        "volta-aw", F3, "Volta ao 100 Acre Wood",
        "As metas do diário nos cinco jogos e duas peças.",
        pecas=["daylight-7", "daylight-14"],
        missoes=["ms-piglet", "ms-rabbit", "ms-kanga", "ms-caverna", "ms-hunny"],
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
            ("cap5", "Capítulo 5, A New Day is Dawning: pede Thundaga. São 30.000 pontos. Não aperte quando aparecer Sebastian."),
            ("repetir", "Repita cada música para marcar as missões do diário e confira antes de sair."),
        ],
        ganha=["Mysterious Abyss", "Blizzaga", "1 Orichalcum+", "Undersea Kingdom Map"],
        pecas=["duality-1", "frontier-11", "frontier-12"],
        missoes=["ms-at-1", "ms-at-2", "ms-at-3", "ms-at-4", "ms-at-5"],
        trofeus=["kindred-spirits"],
    ),
    parada(
        "copas-1", F3, "As três primeiras copas",
        "Podem esperar o pós-jogo, mas vencer agora já abre a quarta.",
        avisos=[("dica", "Bater a pontuação do diário na mesma vitória economiza uma copa inteira.")],
        lutas=[], missoes=["cp-pp", "cp-cerberus", "cp-titan"],
        trofeus=["rookie", "novice-hero", "artisan-hero"],
    ),
    parada(
        "cor", F3, "Cavern of Remembrance",
        "A caverna atrás do Postern. Pede as habilidades de movimento no máximo.",
        avisos=[
            ("critical", "Os inimigos daqui batem bem mais forte que os da história. Se apanhar demais, deixe para o pós-jogo: nada aqui se perde."),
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
            ("critical", "Não use Drive contra Luxord, Saïx e Xemnas. A chance de Antiform sobe contra a Organization."),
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
        "pos-cogumelos", F5, "Os cogumelos que faltam",
        "O nº 1 só existe depois dos créditos. O nº 13 só vem com os outros doze.",
        cogumelos=["cg-1", "cg-13"], trofeus=["mushroom-master"],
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
        "nivel-99", F5, "Nível 99",
        "Antes dos chefes secretos. Cada nível conta no Critical.",
        avisos=[("atencao", "Confira que No Experience está DESLIGADA e que Gull Wing está equipada.")],
        passos=[
            ("laco", "Cavern of Remembrance: Mineshaft para o Garden of Assemblage e de volta, vencendo os Nobodies."),
            ("boost", "Experience Boost dobra o ganho com a vida abaixo da metade. Tire os ataques dos aliados, porque o que eles matam não recebe o bônus."),
            ("summon7", "Aproveite para subir a Summon Gauge ao LV7 com Peter Pan."),
        ],
        trofeus=["level-master"],
    ),
    parada(
        "pos-chefes", F5, "Sephiroth e Lingering Will",
        "Os dois chefes secretos.",
        avisos=[("dica", "Sephiroth já está aberto desde a segunda visita a Space Paranoids. Se quiser tentar antes, pode.")],
        lutas=["lt-sephiroth", "lt-lingering"], missoes=["ms-sephiroth"],
        trofeus=["one-winged-angel", "lingering-will"],
    ),
    parada(
        "pos-dados", F5, "As 13 lutas de dados",
        "Garden of Assemblage. A ordem abaixo é a da rota all-Critical.",
        lutas=["lt-d-roxas", "lt-d-luxord", "lt-d-axel", "lt-d-larxene", "lt-d-marluxia", "lt-d-saix", "lt-d-lexaeus",
               "lt-d-xemnas", "lt-d-vexen", "lt-d-zexion", "lt-d-xigbar", "lt-d-xaldin", "lt-d-demyx"],
        baus=baus("hb", 46), trofeus=["to-rule-them-all"],
    ),
    parada(
        "copa-destino", F5, "Goddess of Fate Cup",
        "A copa que dá um dos sete Orichalcum+. Vem antes da síntese por isso.",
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
            ("materiais", "Complete os tipos de material. O último prêmio da coleção é o sétimo Orichalcum+. Se ele não vier na hora, saia da loja e entre de novo."),
            ("receitas", "Faça uma unidade de cada item de Recipes, Free Development e Creations."),
            ("ultima", "Faça a Ultima Weapon com Energy Crystal marcado e 7 Orichalcum+ na tela."),
            ("puzzles", "Monte os seis quebra-cabeças no diário, em Puzzle Pieces."),
        ],
        trofeus=["craftsman", "puzzler"],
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
