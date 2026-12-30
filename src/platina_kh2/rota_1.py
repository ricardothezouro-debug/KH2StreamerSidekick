"""Rota, parte 1: preparo, prólogo e primeiras visitas."""

from __future__ import annotations

from .rota_base import baus, parada

F0 = "Preparo e prólogo"
F1 = "Primeiras visitas"

PARADAS = [
    parada(
        "antes", F0, "Antes de apertar New Game",
        "Escolher a dificuldade certa. É a única decisão que não tem volta neste save.",
        avisos=[
            ("atencao", "Escolha CRITICAL MODE na tela de New Game. No PS4, terminar no Critical libera de uma vez Critical Competitor, Proud Player e Ambitious Adventurer. Trate a dificuldade como fixa: a KHWiki diz que não dá para trocar no meio do save."),
            ("facil", "Não quer jogar no Critical? Veja a aba Mais fácil antes de começar. Lá está a ordem com duas zeradas e o que muda."),
        ],
        passos=[
            ("versao", "Confirme que você abriu KINGDOM HEARTS II FINAL MIX dentro da coletânea HD 1.5+2.5 ReMIX no PS4."),
            ("critical", "Comece em Critical Mode."),
            ("saves", "Use pelo menos três espaços de save e alterne entre eles. Guarde um save separado antes de cada chefe grande."),
        ],
    ),
    parada(
        "roxas-1", F0, "Prólogo: Dias 1 a 3",
        "Aprender a lutar com Roxas, juntar munny e escolher o caminho de habilidades.",
        avisos=[
            ("perdivel", "Dia 2: chegue a 1.200 munny ou mais ANTES de falar com Hayner na Station Plaza. O bônus de AP vira +2. Com menos munny ele cai para +1 ou nem vem. Não mexe em troféu e não tem como refazer."),
            ("perdivel", "Dia 3: abra os baús de Roxas 1 e 2 antes de sair de cada estação do sonho. Não dá para voltar. Não contam no diário nem em troféu."),
            ("critical", "O Critical dobra o dano que você leva e dá 50 AP logo no começo. Abra Abilities assim que puder e equipe tudo que couber."),
            ("dica", "Os 16 baús do prólogo não contam no diário nem em troféu nenhum. Os locais de cada um estão nos passos."),
        ],
        passos=[
            ("arma", "Dia 1: escolha a arma do Struggle. Sword dá +1 de Strength, Hammer dá +1 de Defense e Wand dá +1 de Magic. É só um ponto, vale para sempre."),
            ("dusk", "Dia 1: Seifer e depois o Dusk. Use Reversal quando o botão aparecer para sair nas costas dele."),
            ("trabalhos", "Dia 2: faça os trabalhos do quadro. Mail Delivery, Cargo Climb e Grandstander ficam na subida da estação; Poster Duty, Bumble Buster e Junk Sweep ficam na Tram Common. Pare com 1.200 munny ou mais. Com 2.000 a história anda sozinha."),
            ("hayner2", "Dia 2: fale com Hayner na Station Plaza. O munny some na história de qualquer jeito, então não guarde."),
            ("dream", "Dia 3, Station of Serenity: escolha a Dream weapon. Recomendação para o Critical: Dream Shield, porque entrega Once More no nível 25, Damage Control no 41 e Second Chance no 49. Você aprende tudo nos três caminhos, só muda a ordem."),
            ("bau-r1", "Baú de Roxas 1, Station of Serenity: Potion, depois dos três primeiros Dusks."),
            ("bau-r2", "Baú de Roxas 2, Station of Calling: Potion, na plataforma no alto da primeira rampa."),
            ("equipar3", "Abra Abilities antes do chefe: Aerial Recovery, Reaction Boost, Finishing Plus, Draw e MP Hastera. Deixe No Experience DESLIGADA, porque o troféu do nível 99 depende da EXP."),
        ],
        chefes=[
            ("Twilight Thorn", "A cabeça é o ponto fraco. Responda aos botões na ordem em que aparecem: Key Counter, Lunarsault, Break Raid. Quando ele jogar espinhos no chão, use Reversal. Ele dá Max HP +5 e Guard: equipe Guard na hora."),
        ],
        ganha=["Guard", "Max HP +5"],
    ),
    parada(
        "roxas-2", F0, "Prólogo: Dias 4 e 5",
        "Vencer o Struggle com as 200 orbes e limpar os baús da cidade antes do trem fantasma.",
        avisos=[
            ("perdivel", "Dia 4: vencer Setzer dá o Champion Belt (+20% contra fogo, gelo e trovão), que só existe aqui. Perder para ele dá a Medal (+1 de Strength) no lugar. É um ou outro. Não vale troféu, mas o cinto ajuda bastante no Critical."),
            ("perdivel", "Dia 5: abra os baús da Central Station e da Sunset Terrace ANTES de investigar o trem fantasma na Sunset Hill. Depois dele o dia acaba. Não contam em troféu."),
            ("dica", "Struggle Champion não é perdível. Se não sair aqui, dá para fazer com Sora no pós-jogo, na Sandlot."),
        ],
        passos=[
            ("save4", "Dia 4: salve na Sandlot antes de falar com o organizador."),
            ("200orbes", "Contra Hayner, junte as 200 orbes. A luta acaba no instante em que você pega a última, então 198 não serve. Se o tempo passar da metade e faltar muita orbe, recarregue o save."),
            ("setzer", "Depois de Vivi e Axel, vença Setzer para levar o Champion Belt. Perder para ele não trava a história."),
            ("volta-trem", "Dia 5: depois de chegar à Sunset Terrace, pegue o trem de volta para a Central Station antes de fazer as maravilhas."),
            ("baus-central", "Baús de Roxas 3 a 5, Central Station: Potion no canto nordeste ao lado do portão grande; Hi-Potion nos trilhos, no pé da plataforma oeste; Potion embaixo da escada sudoeste."),
            ("baus-terrace", "Baús de Roxas 6 a 9, Sunset Terrace: Ability Ring num telhado baixo, subindo no teto do bonde e pulando; Potion embaixo desse telhado, entre o poste e a árvore; Hi-Potion depois da pontezinha de madeira a oeste; Potion na sacada à esquerda do caminho para Sunset Hill."),
            ("maravilhas", "Resolva as maravilhas: Spooky Steps, a parede que devolve a bola, o túnel com as cópias do Vivi, o reflexo na cachoeira, o saco que anda (Jump nas latas) e, com tudo pronto, o trem fantasma na Sunset Hill."),
            ("mansao5", "Vá ao portão da Old Mansion para fechar o dia."),
        ],
        chefes=[
            ("Axel (Dia 4)", "Luta curta. Guard e contra-ataque resolvem. Ele dá Scan: equipe para ver a vida dos inimigos."),
        ],
        ganha=["Champion Belt", "Scan"],
        trofeus=["struggle-champion"],
    ),
    parada(
        "roxas-3", F0, "Prólogo: Dia 6",
        "Atravessar a mansão, vencer Axel e acordar Sora.",
        avisos=[
            ("perdivel", "Última chance dos baús de Roxas. Quando o prólogo acabar, os que ficarem fechados somem. Nenhum deles conta em troféu ou no diário."),
        ],
        passos=[
            ("save6", "Salve no Usual Spot antes de sair."),
            ("jantar", "Baús 10 e 11, Mansion: Dining Room: Potion à esquerda de quem entra e Elven Bandanna no canto do fundo."),
            ("foyer", "Baús 12 a 14, Mansion: Foyer: Hi-Potion à direita das portas de vidro; Potion no alto do primeiro lance da escada esquerda; Potion no andar de cima, na passagem para a Library."),
            ("namine", "White Room: pegue Naminé's Sketches e o mapa. Depois use a mesa da Library para abrir a escada escondida."),
            ("biblioteca", "Baú 15, Library: Hi-Potion no andar de baixo, depois que a escada abrir."),
            ("save-pc", "Salve na Computer Room. Dali para a frente é luta."),
            ("bau16", "Baú 16, Basement Corridor: Hi-Potion logo no começo do corredor, depois de Axel."),
        ],
        chefes=[
            ("Axel (Dia 6)", "O chão pega fogo em volta. Feche combo para empurrá-lo e use Overtaker assim que aparecer. Clear Light apaga as chamas do chão."),
        ],
        ganha=["Sora fica com as habilidades, o munny e os itens de Roxas"],
        trofeus=["summers-end"],
    ),
    parada(
        "tt-1", F1, "Twilight Town: primeira visita",
        "Pegar Valor Form na torre e os 22 primeiros baús do diário.",
        avisos=[
            ("atencao", "The Tower: abra os três baús do lado de fora ANTES de entrar. Depois de Pete você só sai quando terminar a torre. Não é perdível, só evita uma volta."),
            ("dica", "A partir daqui nenhum baú de Sora se perde. Se passar por um, ele espera você no pós-jogo."),
        ],
        passos=[
            ("patio", "Comece no jardim da Old Mansion e venha descendo pela The Woods até a cidade, abrindo os baús."),
            ("loja", "Na loja, Hammer Staff para Donald e Adamant Shield para Goofy custam 100 munny cada."),
            ("estacao", "Station Plaza: segure as ondas de Nobodies até Mickey aparecer. Ele dá Munny Pouch, Crystal Orb e o Ansem Report 2."),
            ("torre", "Suba a torre. Na Sorcerer's Loft use Read the Book; na Wardrobe fale com as três fadas."),
            ("peca-auto", "A peça Awakening 5 vem sozinha com as fadas. A Sunset 22 fica na mesma sala, mas só aparece mais tarde: a rota volta à torre para ela."),
            ("valor", "Treine Valor Form sempre que o Drive encher: ela ganha EXP por golpe que acerta."),
        ],
        ganha=["Valor Form", "Star Seeker", "Ansem Report 2", "Munny Pouch com 5.000 munny"],
        baus=baus("tt", (1, 22)), pecas=["awakening-5"],
    ),
    parada(
        "hb-1", F1, "Hollow Bastion: primeira visita",
        "Conhecer Merlin, defender o portão e abrir os caminhos do mapa.",
        avisos=[
            ("critical", "Defesa do portão da Bailey: a barra que importa é a do portão. Contra os Samurai, a Duel Stance pede The End em menos de um segundo e errar pode matar no Critical. Na dúvida, ignore o botão e lute normal."),
        ],
        passos=[
            ("moogle", "Marketplace: conheça a loja de síntese dos Moogles. Entregar os primeiros materiais em Synthesis dá um Elixir. Entregue o que tiver a cada visita."),
            ("borough", "Atravesse a Borough até a casa de Merlin, abrindo os baús."),
            ("merlin", "Merlin's House: ganhe Membership Card e Blizzard. A peça Awakening 1 está no ar, acima da cama."),
            ("bailey", "Bailey: defenda o portão ao lado de Leon."),
            ("repouso", "Saia para o World Map e pouse de novo. Atravesse a Bailey e desça a rampa para pegar a peça Duality 7."),
        ],
        ganha=["Blizzard", "Fire", "Ansem Report 7"],
        baus=baus("hb", (1, 5)), pecas=["awakening-2", "awakening-3", "awakening-1", "duality-7"],
    ),
    parada(
        "lod-1", F1, "The Land of Dragons: primeira visita",
        "Ajudar Ping e vencer Shan-Yu.",
        avisos=[
            ("atencao", "Morale Gauge: se a barra do exército zerar, é game over. Pegue as orbes que os inimigos soltam."),
            ("dica", "A ordem entre The Land of Dragons, Beast's Castle e Olympus Coliseum é livre. Esta é a que a rota all-Critical e o detonado consultado usam para começar."),
        ],
        passos=[
            ("rota", "Na nave, a primeira passagem por Asteroid Sweep já solta peças e blueprints. Atire em tudo."),
            ("bosque", "Bamboo Grove: abra os baús e compre Fire Bangle na loja (150 munny). Ele segura boa parte do dano de Shan-Yu."),
            ("valor-pulo", "Encampment e Village: vire Valor Form só para usar o pulo alto dela e pegar Heart 10 e Heart 11."),
            ("missoes", "Faça as três missões do Capitão: Surprise Attack, Ambush e Search. Na Search, use Fire nas tendas."),
            ("ping", "Village Cave: Sora luta só com Ping. Fique perto dela e use Red Rocket quando aparecer."),
            ("cume", "Summit: sobreviva um minuto contra os Rapid Thrusters. Não precisa matar todos."),
            ("palacio", "No palácio, os Bolt Towers sofrem mais com golpes do que com magia. Os Nightwalkers sofrem com Fire."),
        ],
        chefes=[
            ("Shan-Yu", "Os Nightwalkers dele batem na porta do palácio, e a barra da porta não pode zerar: pegue as orbes que eles soltam. Quando os golpes se cruzarem, use Press e depois Takedown. Abaixo de metade da vida, pule ou use Guard na varrida escura. Mickey pode aparecer se você cair aqui."),
        ],
        ganha=["Hidden Dragon", "Aerial Sweep", "Slide Dash", "Max HP +5"],
        baus=baus("lod", (1, 13)),
        pecas=["heart-10", "heart-11", "awakening-12", "awakening-8", "awakening-11"],
    ),
    parada(
        "bc-1", F1, "Beast's Castle: primeira visita",
        "Trazer Beast de volta à razão e ganhar Cure.",
        avisos=[
            ("critical", "Os Large Body só levam dano pelas costas ou por magia. Espere o ataque, use Guard e bata quando ele virar."),
        ],
        passos=[
            ("salas", "Courtyard, Belle's Room e East Wing primeiro. Os baús de lá não dependem de nada."),
            ("guarda-roupa", "The West Hall: empurre o guarda-roupa devagar com Move e NÃO aperte Waken. Se ela acordar, começa de novo."),
            ("porao", "Undercroft: as peças Awakening 10 e 4 ficam nesta sala, depois do chefe."),
            ("lanternas", "Secret Passage: use Sprinkle nas quatro lanternas e depois Restore em Cogsworth. Pegue Awakening 9 e 7 no caminho."),
            ("asa-oeste", "Volte para The West Hall, abra o baú do AP Boost e siga para The West Wing pela peça Heart 12."),
            ("quarto", "The Beast's Room: abra o baú e pegue Awakening 6 antes de descer."),
        ],
        chefes=[
            ("Thresholder e Possessor", "Os gárgulas lutam junto. Bata no Thresholder até ele cair: o Possessor sai flutuando, e é nessa hora que você descarrega tudo até ele voltar para a porta. Repita. Mickey pode aparecer aqui."),
            ("The Beast", "Use Wake Up, de Cogsworth, para atordoar Beast e só então ataque. Com a vida dele no fim, chame Cogsworth de novo e termine com Charge."),
            ("Shadow Stalker e Dark Thorn", "Shadow Stalker possui as paredes, o lustre ou as colunas. Fique atrás das colunas no ataque da parede, gire colado no raio do lustre e pule para longe quando o chão brilhar. Quebrou a possessão, use Release. Dark Thorn fica invisível: continue batendo até o botão de reação aparecer, que faz ele voltar. Valor Form e Limits encurtam a luta. Mickey pode aparecer aqui."),
        ],
        ganha=["Cure", "Upper Slash", "Retaliating Slash", "Armor Slot +1", "Max HP +5"],
        baus=baus("bc", (1, 21)),
        pecas=["awakening-10", "awakening-4", "awakening-9", "awakening-7", "awakening-6", "heart-12"],
    ),
    parada(
        "aw-1", F1, "100 Acre Wood: o livro de Merlin",
        "Abrir os três baús da casa do Pooh e pegar o Baseball Charm.",
        avisos=[
            ("dica", "Depois de The Land of Dragons e Beast's Castle, a história chama você de volta a Merlin's House."),
        ],
        passos=[
            ("baus", "Pooh Bear's House: abra os três baús ANTES de falar com Pooh, porque a conversa joga Sora para fora do livro. Se esquecer, eles esperam a próxima ida."),
            ("ladrao", "Do lado de fora da casa de Merlin, derrote os Heartless e recupere o livro. Entre de novo e fale com Pooh."),
        ],
        ganha=["Baseball Charm (Chicken Little)"],
        baus=baus("aw", (1, 3)),
    ),
    parada(
        "oc-1", F1, "Olympus Coliseum: primeira visita",
        "Vencer Cerberus com ajuda do rei, salvar Meg e derrotar a Hydra.",
        avisos=[
            ("atencao", "My Hero sai melhor aqui. Mickey só aparece em dez lutas da história. A primeira queda em uma delas é garantida (100%). Depois a chance cai para 80%, 64% e para em 50%, nunca em zero."),
            ("atencao", "Hades não leva dano na primeira conversa. Não lute: corra para a saída."),
        ],
        passos=[
            ("fuga", "Cave of the Dead: fuja de Hades. O Limit de Auron ajuda a passar pelos inimigos. Pegue Heart 3 na parte esquerda da entrada."),
            ("passagem", "A Passage tem dois caminhos e baús nos dois. Vá pelos dois."),
            ("meu-heroi", "Contra Cerberus, deixe Sora cair. Escolha I won't give up!, encha a barra com Mickey e complete o resgate. O troféu cai quando ele salva você."),
            ("phil", "Treino de Phil: 20 orbes em 90 segundos e depois 100 orbes em 90 segundos."),
            ("caverna", "Underworld Caverns: caia pela névoa na entrada para pegar Heart 9. As escadas da The Lost Road levam a mais dois baús da entrada."),
            ("fechadura", "The Lock: abra os três baús e pegue Duality 10 antes de Pete. O emblema de Zexion aparece depois daqui: ignore por enquanto."),
        ],
        chefes=[
            ("Cerberus", "Só Sora e Auron. Pule a onda de choque, afaste do giro do rabo e corra das bolas escuras. Quando as cabeças baterem no chão, Evade e depois Dog Paddle atordoam. É aqui que a rota pega My Hero."),
            ("Demyx (Olympus)", "São 100 clones de água em 80 segundos. Use Wild Dance para limpar em grupo. Não dá para bater em Demyx aqui. Ele dá a Olympus Stone."),
            ("Pete", "Vença junto com Hercules em cerca de dois minutos, antes de a caverna desabar. Com o escudo de Pete levantado, use Pinball. Quando ele chamar a pedra, use Aura Guard."),
            ("Hydra", "Vanquish corta o rabo e as cabeças. Suba nas costas com Phil para o Phil One-Two e o Urninator, e use Pegasus Run quando ele passar."),
        ],
        ganha=["Thunder", "Hero's Crest", "Counterguard", "Trinity Limit", "Aerial Dive", "Ansem Report 5", "Max HP +5 duas vezes"],
        baus=baus("oc", (1, 20)),
        pecas=["heart-3", "heart-9", "duality-6", "heart-4", "duality-10"],
        trofeus=["my-hero"],
    ),
    parada(
        "dc-1", F1, "Disney Castle",
        "Escoltar Minnie e abrir a porta para Timeless River.",
        avisos=[
            ("dica", "O baú grande da Library tem as primeiras Torn Pages, que abrem o 100 Acre Wood."),
            ("perdivel", "Abra a loja do Moogle deste castelo pelo menos uma vez antes de terminar o jogo. Ela some quando o portal do Lingering Will aparece, e a Dark Anklet só é vendida por ela. Não vale troféu. Só uma fonte conta isso, então visite por garantia."),
        ],
        passos=[
            ("jardim", "Courtyard: dê a volta no sentido horário a partir do Gummi Hangar. Os baús ficam em cima das cercas vivas, junto com Heart 1, Heart 2 e Duality 12."),
            ("minnie", "Escolta de Minnie: use Call Over para ela ficar perto e Faith para limpar a tela. A vida que importa é a dela também."),
            ("merlin", "No Hall of the Cornerstone, a história manda buscar Merlin em Hollow Bastion. Volte com ele e entre na porta."),
        ],
        ganha=["Accessory Slot +1", "Auto Summon"],
        baus=baus("dc", (1, 8)), pecas=["heart-1", "duality-12", "heart-2"],
    ),
    parada(
        "tr-1", F1, "Timeless River",
        "Passar pelas quatro janelas e ganhar Reflect e Wisdom Form.",
        avisos=[
            ("critical", "Scene of the Fire é a janela mais difícil no Critical por causa dos Hot Rods. Fique no Guard e só ataque depois da investida."),
        ],
        passos=[
            ("cais", "Pier: dois baús e a peça Frontier 6."),
            ("janelas", "Faça as janelas na ordem que preferir: Building Site, Lilliput (use Stomp Bomb), Scene of the Fire e Mickey's House."),
            ("canal", "Waterway: três baús e a peça Heart 8 na ponta esquerda."),
            ("equipar", "Assim que Reflect chegar, coloque no atalho. É a melhor defesa do jogo inteiro no Critical."),
        ],
        chefes=[
            ("Pete no barco a vapor", "Devolva com golpes os objetos que ele joga e use Hang On na gaiola."),
            ("Pete (Wharf)", "O Pete antigo ajuda você. Use About Face nele quando aparecer e devolva as bombas que rolam."),
        ],
        ganha=["Reflect", "Wisdom Form", "Monochrome", "Max HP +5", "Abre Pain and Panic Cup, Port Royal e Atlantica"],
        baus=baus("tr", (1, 7)), pecas=["frontier-6", "heart-8"],
        trofeus=["a-timeless-world"],
    ),
    parada(
        "pr-1", F1, "Port Royal: primeira visita",
        "Levar Jack até Barbossa e ganhar mais uma barra de Drive.",
        avisos=[
            ("critical", "Os piratas amaldiçoados só levam dano sob a luz da lua. Atraia a luta para a parte clara. Magia tira bastante deles."),
        ],
        passos=[
            ("muralha", "Rampart: três baús, e a peça Heart 7 na ponta oposta ao save."),
            ("cidade", "Town: bata nos barris de pólvora para abrir o caminho. Duality 11 fica perto dos primeiros barris."),
            ("elizabeth", "Isla de Muerta: abra os dois baús da Cave Mouth e segure um minuto até Elizabeth subir no barco."),
            ("barris", "Interceptor: jogue ao mar os cinco barris acesos. Comece pelo que pisca mais rápido."),
            ("polvora", "Volte com Jack. Na Powder Store, quebre as caixas para a luz entrar e pegue Duality 4 e Heart 5."),
            ("larxene", "O emblema de Larxene aparece ao lado do save quando você volta com Jack. Deixe para a volta."),
            ("lua", "Moonlight Nook: três baús e o save antes do chefe."),
        ],
        chefes=[
            ("Barbossa e Illuminator", "Mate o Illuminator primeiro, porque é ele que apaga a luz, e repita quando ele voltar. Use Guard nos combos de espada, depois Land e Reverse Blade."),
        ],
        ganha=["Drive Gauge +1", "Aerial Spiral", "Aerial Finish", "Item Slot +1", "Follow the Wind"],
        baus=baus("pr", (1, 14)), pecas=["heart-7", "duality-11", "duality-4", "heart-5"],
    ),
    parada(
        "ag-1", F1, "Agrabah: primeira visita",
        "Atravessar a Cave of Wonders e vencer os dois lordes.",
        avisos=[
            ("dica", "Três peças ficam no ar durante a queda da Chasm of Challenges. Se perder alguma, a plataforma do fundo leva você de volta ao topo."),
            ("critical", "Fortuneteller não sofre com Blizzard. Fiery Globe não sofre com Fire. Troque o elemento."),
        ],
        passos=[
            ("cidade", "Agrabah: sete baús, Duality 5 e Frontier 3 (queime a barraca para alcançar)."),
            ("bazar", "Bazaar: cinco baús e Frontier 9. O Fat Bandit só leva dano pelas costas."),
            ("palacio", "Palace Walls: save e dois baús, um deles com o Skill Ring."),
            ("caverna", "Cave of Wonders: Daylight 29 na entrada e Frontier 10 no Valley of Stone."),
            ("guardioes", "Stone Guardians: siga os botões do Abu, na ordem Go, Abu!, Jump! e Set the jewel!."),
            ("abismo", "Chasm of Challenges: cinco plataformas em cerca de dois minutos. Na queda, mire Daylight 10, 11 e 37. Abra os dois baús da sala."),
            ("tesouro", "Treasure Room: 50 Heartless para vencer. Depois pegue os dois baús e Daylight 6."),
        ],
        chefes=[
            ("Volcanic Lord e Blizzard Lord", "Bata em cada um com o elemento contrário e use Firagun ou Blizzagun quando aparecer. Fique longe dos cantos. Aliado congelado volta com Fire, aliado em chamas volta com Blizzard."),
        ],
        ganha=["Lamp Charm (Genie)", "Summon Boost", "Finishing Leap", "Max HP +5"],
        baus=baus("ag", (1, 24)),
        pecas=["duality-5", "frontier-3", "frontier-9", "daylight-29", "frontier-10",
               "daylight-10", "daylight-11", "daylight-37", "daylight-6"],
    ),
    parada(
        "ht-1", F1, "Halloween Town: primeira visita",
        "Salvar o Papai Noel e ganhar Magnet.",
        passos=[
            ("cemiterio", "Graveyard: dois baús. Siga Zero até a cidade."),
            ("praca", "Halloween Town Square: dois baús e Duality 8. Os Wight Knights rodopiam: Guard e contra-ataque."),
            ("hinterlands", "Hinterlands: três baús e Duality 2."),
            ("natal", "Yuletide Hill tem Daylight 12. Candy Cane Lane tem quatro baús. Use Spin no carrossel para limpar os Toy Soldiers."),
            ("noel", "Santa's House: dois baús, Daylight 21 e Frontier 2."),
        ],
        chefes=[
            ("The Prison Keeper", "A cor das mãos diz quem ele engoliu. Vermelha (Lock) solta bolas de fogo, que o Guard devolve. Amarela (Shock) flutua e dispara energia. Verde (Barrel) vem para cima com golpes. Quando ele for engolir outro, chegue perto e use Inside Combo. No fim ele engole os três: Valor Form ajuda."),
            ("Oogie Boogie", "Use Fore! nos presentes para quebrar o vidro. São três quedas. Fique de olho nas portas acesas, que mostram de onde vem o próximo ataque."),
        ],
        ganha=["Magnet", "Flash Step", "Item Slot +1"],
        baus=baus("ht", (1, 14)),
        pecas=["duality-8", "duality-2", "daylight-12", "daylight-21", "frontier-2"],
    ),
    parada(
        "pl-1", F1, "Pride Lands: primeira visita",
        "Trazer Simba de volta. Todas as peças e baús do mundo saem nesta visita.",
        avisos=[
            ("critical", "Aqui Sora é leão: não há Drive nem formas. Dash e Guard são a sua vida."),
        ],
        passos=[
            ("cemiterio", "Gorge e Elephant Graveyard primeiro: Daylight 30 e 42 ficam no cemitério."),
            ("pedra", "Pride Rock: três baús e Sunset 29. Salve em Stone Hollow."),
            ("vale", "Wildebeest Valley tem Daylight 2 e 48. Wastelands tem Daylight 1 e 3."),
            ("selva", "Jungle: três baús e Daylight 47."),
            ("oasis", "Oasis: três baús, um com Torn Pages, e Daylight 4, que pede Dash e um salto no tempo certo."),
            ("covil", "The King's Den: pegue Daylight 18 depois das hienas."),
        ],
        chefes=[
            ("Shenzi, Banzai e Ed", "Proteja Timon e Pumbaa. Trave a mira em uma hiena e bata até cair. Use o botão de Pumbaa quando ele chamar."),
            ("Scar", "Dê um combo, recue com Dash e espere. Se ele prender você, use Counter. O Limit de Simba tira muita vida."),
        ],
        ganha=["Fira", "Dash", "Max MP +10", "Max HP +5", "Circle of Life", "Abre a Cerberus Cup"],
        baus=baus("pl", (1, 25)),
        pecas=["daylight-30", "daylight-42", "sunset-29", "daylight-2", "daylight-48",
               "daylight-1", "daylight-3", "daylight-47", "daylight-4", "daylight-18"],
    ),
    parada(
        "tt-2", F1, "Twilight Town: segunda visita",
        "Visita curta. Ganhar Limit Form.",
        avisos=[
            ("critical", "Na Sandlot vêm vários Berserkers. Guard ou esquiva na pancada e Berserk quando a clava cair."),
        ],
        passos=[
            ("pecas", "Pegue Daylight 27 e Frontier 5 na Tram Common, e Frontier 1 na Station Plaza."),
            ("sandlot", "Vença os Berserkers. O emblema de Lexaeus aparece depois: deixe para a volta."),
            ("limit", "Na estação, ganhe Oathkeeper e Limit Form. Ela não gasta aliado e ganha EXP a cada finalização de Limit, mesmo quando erra o alvo."),
        ],
        ganha=["Limit Form", "Oathkeeper", "Seifer's Trophy"],
        pecas=["daylight-27", "frontier-5", "frontier-1"],
    ),
]
