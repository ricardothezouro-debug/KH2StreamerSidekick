"""Lutas opcionais: Absent Silhouettes, Sephiroth, Lingering Will e as 13 de dados."""

from __future__ import annotations

from .rota_base import ficha

SILHUETA = "Absent Silhouettes"
SECRETO = "Chefes secretos"
DADOS = "Organization XIII, lutas de dados"

LUTAS = [
    ficha("lt-zexion", "Zexion (Absent Silhouette)", "Olympus Coliseum, Cave of the Dead: Inner Chamber",
          grupo=SILHUETA, quando="Depois de The Lock, na primeira visita ao Coliseum.",
          premio="Item Slot +1, Book of Shadows (receita) e Lost Illusion",
          como=[
              "Ele prende seus aliados em livros. Bata no livro certo e use Dispel para soltar.",
              "Se Sora for preso, os comandos viram páginas: escolha a que ataca.",
              "Comet, de Donald, limpa os livros.",
          ]),
    ficha("lt-lexaeus", "Lexaeus (Absent Silhouette)", "Twilight Town, Sandlot",
          grupo=SILHUETA, quando="Depois da segunda visita. Some enquanto a terceira visita estiver em andamento.",
          premio="Accessory Slot +1, Strength Beyond Strength (receita) e Lost Illusion",
          como=[
              "O número POWER dele sobe sozinho. Quanto maior, mais forte o golpe: não enrole.",
              "Use Guard no golpe e responda com Mega Impact.",
              "Aos 60.000 ele solta o ataque que cobre a arena. Tenha Comet pronto para passar ileso.",
          ]),
    ficha("lt-larxene", "Larxene (Absent Silhouette)", "Port Royal, Isla de Muerta, ao lado do save",
          grupo=SILHUETA, quando="Depois de voltar à ilha com Jack, na primeira visita.",
          premio="Max MP +10, Cloaked Thunder (receita) e Lost Illusion",
          como=[
              "Use proteção contra trovão.",
              "Ela se divide em duas. Merge junta as duas de volta.",
              "Reflect segura a sequência de investidas. Bata quando ela parar.",
          ]),
    ficha("lt-marluxia", "Marluxia (Absent Silhouette)", "Beast's Castle, The Beast's Room",
          grupo=SILHUETA, quando="Na segunda visita, depois de falar com Beast.",
          premio="Drive Gauge +1, Eternal Blossom (receita) e Lost Illusion",
          como=[
              "O número em cima de Sora é a sua vida de verdade. Zerou, é game over, mesmo com HP cheio.",
              "Cada golpe que você acerta devolve o número ou abre Restore Count. Use sempre.",
              "Guard no último golpe do combo deixa Marluxia aberto.",
          ]),
    ficha("lt-vexen", "Vexen (Absent Silhouette)", "Agrabah, Peddler's Shop",
          grupo=SILHUETA, quando="Na segunda visita, depois que a loja é reconstruída.",
          premio="Armor Slot +1, Road to Discovery (receita) e Lost Illusion",
          como=[
              "Saia de cima do emblema no chão: ele enche a barra DATA e cria uma cópia de Sora.",
              "Quebre o escudo primeiro. Sem escudo, ele leva combo inteiro.",
              "Use proteção contra gelo.",
          ]),
    ficha("lt-sephiroth", "Sephiroth", "Hollow Bastion, Dark Depths",
          grupo=SECRETO, quando="Depois da segunda visita a Space Paranoids. A rota deixa para o nível 94.",
          premio="Drive Gauge +1. Depois da conversa final, Fenrir",
          como=[
              "Sora luta sozinho e sem formas. Coloque Reflect, Cure e Elixir nos atalhos, com Second Chance e Once More.",
              "Ele sempre abre com um corte: use Block, o botão de reação, e responda com combo.",
              "Fique de olho em Descend, Heartless Angel. Corra e acerte ele antes do fim, ou use um Elixir na hora.",
              "Reflect segura as esferas e a parede de fogo. Cure só depois que um golpe dele terminar.",
              "Depois da vitória: fale com Cloud no Marketplace, volte ao Dark Depths e assista à conversa. Isso dá Fenrir e a missão Meet Sephiroth.",
          ]),
    ficha("lt-lingering", "Lingering Will", "Disney Castle, Hall of the Cornerstone",
          grupo=SECRETO, quando="Depois dos créditos, com todos os mundos fechados e o save pós-final gravado.",
          premio="Drive Gauge +1 e Proof of Connection",
          exige="Todos os mundos fechados, incluindo 100 Acre Wood, Atlantica e as duas visitas a Space Paranoids",
          como=[
              "Equipe Decisive Pumpkin, Once More, Second Chance e muitos Ethers.",
              "O padrão básico são três investidas no ar. Use Guard nas três e bata depois da última.",
              "Pare antes do quinto fecho de combo seguido. Passou disso, ele revida com o chicote.",
              "No arco, seus comandos embaralham e você precisa escolher o Release certo. Errou, morre, mesmo com Once More e Second Chance.",
              "A KHWiki diz que o Auto-Life do Peter Pan salva do arco. A rota all-Critical usa: Auto Limit de Donald, dois combos e Peter Pan em sequência.",
          ]),
    ficha("lt-d-roxas", "Roxas (dados)", "Garden of Assemblage", grupo=DADOS, premio="Magic Boost",
          como=[
              "Sem aliados. Ele revida depois de um único fecho de combo: dê um e saia.",
              "Vencer o duelo com The End dá as duas Keyblades dele e abre a melhor janela da luta.",
              "Plane para fugir das colunas de luz.",
          ]),
    ficha("lt-d-luxord", "Luxord (dados)", "Garden of Assemblage", grupo=DADOS, premio="AP Boost",
          como=[
              "Sem aliados. A barra de tempo é a vida dos dois.",
              "O jogo dos quatro círculos decide a luta: quem ganha tira metade do tempo do outro. Você tem 20 segundos.",
              "Pausar várias vezes ajuda a ler o círculo. Aperte só quando ele aparecer.",
          ]),
    ficha("lt-d-axel", "Axel (dados)", "Garden of Assemblage", grupo=DADOS, premio="Magic Boost",
          como=[
              "Sem aliados. O chão em chamas tira vida muito rápido e Axel não morre enquanto ele estiver aceso.",
              "Burst Frontier, Overtaker e Clear Light apagam o fogo. É a prioridade.",
              "Limit Form recupera a vida enquanto bate.",
          ]),
    ficha("lt-d-larxene", "Larxene (dados)", "Garden of Assemblage", grupo=DADOS, premio="Lost Illusion",
          como=[
              "Igual à silhueta, com mais vida. Ela abre com raios caindo em cima de você: saia correndo.",
              "Com pouca vida ela apaga a luz e fica invencível. Só fuja ou use Reflect até acabar.",
          ]),
    ficha("lt-d-marluxia", "Marluxia (dados)", "Garden of Assemblage", grupo=DADOS, premio="Lost Illusion",
          como=[
              "O contador volta. Agora cada Restore Count devolve menos que o anterior: guarde para a hora certa.",
              "Ele abre com poças no centro da arena. Pule e plane para longe delas.",
              "Guard no último golpe e contra-ataque.",
          ]),
    ficha("lt-d-saix", "Saïx (dados)", "Garden of Assemblage", grupo=DADOS, premio="Defense Boost",
          como=[
              "A barra Berserk começa vazia. Interrompa a carga com um fecho de combo.",
              "Com a barra cheia, corra e espere uma clava cair. Pegue e use Berserk para derrubar a barra.",
              "As clavas somem rápido. Chegue nelas com Dodge Roll.",
          ]),
    ficha("lt-d-lexaeus", "Lexaeus (dados)", "Garden of Assemblage", grupo=DADOS, premio="Lost Illusion",
          como=[
              "Já começa com POWER alto. Acabe com ele logo depois do ataque que cobre a arena, senão o número chega a 99.999.",
              "Guard e Mega Impact, como na silhueta.",
          ]),
    ficha("lt-d-xemnas", "Xemnas (dados)", "Garden of Assemblage", grupo=DADOS, premio="Power Boost",
          como=[
              "São duas fases seguidas. A primeira é o duelo em Memory's Skyscraper, a segunda é o final com Riku.",
              "Trovão não funciona nele aqui. Reflect duas vezes no combo abre a janela.",
              "Quando a luz apagar, ele persegue você: afaste-se antes de curar.",
              "No fim, aperte Reflect sem parar para devolver os lasers.",
          ]),
    ficha("lt-d-vexen", "Vexen (dados)", "Garden of Assemblage", grupo=DADOS, premio="Lost Illusion",
          como=[
              "O escudo ignora magia aqui: só golpe físico quebra.",
              "No ataque com blocos de gelo em volta dele, fique longe e na borda. O fim é um pico enorme no centro.",
              "Comet, de Donald, dá tempo invencível para atravessar esse ataque.",
          ]),
    ficha("lt-d-zexion", "Zexion (dados)", "Garden of Assemblage", grupo=DADOS, premio="Lost Illusion",
          como=[
              "Ele prende os aliados primeiro e depois você. Dentro do livro, ache o livro certo e use Dispel.",
              "Com pouca vida ele troca dois círculos vermelhos e um azul. Termine em cima do azul.",
          ]),
    ficha("lt-d-xigbar", "Xigbar (dados)", "Garden of Assemblage", grupo=DADOS, premio="Defense Boost",
          como=[
              "Ele não recarrega mais. Devolva os tiros com Guard ou Reflect para atordoar e só então chegue perto.",
              "O tiro azul sai rápido demais para o botão de reação: use Reflect.",
          ]),
    ficha("lt-d-xaldin", "Xaldin (dados)", "Garden of Assemblage", grupo=DADOS, premio="Defense Boost",
          como=[
              "Mesma luta da ponte, com muito mais vida. Learn, Jump, combo no ar e sai.",
              "Reflect no vento. Fique na ponta oposta quando ele montar o dragão de lanças.",
          ]),
    ficha("lt-d-demyx", "Demyx (dados)", "Garden of Assemblage", grupo=DADOS, premio="AP Boost",
          como=[
              "A luta abre com quatro rodadas de clones. A pior pede 75 em 30 segundos, e no fim vêm 99 em 30.",
              "Golpe comum não resolve os clones: use Blizzaga para virarem nota e aí Wild Dance, ou Firaga para destruir direto.",
              "Tire Auto Limit: ele rouba o botão de Wild Dance. Leve Ethers para todo o grupo.",
          ]),
]

GRUPOS = (SILHUETA, SECRETO, DADOS)

ANTES_DOS_DADOS = [
    "Termine a história e vença as cinco Absent Silhouettes antes. Sem isso as 13 fechaduras não ficam todas prontas.",
    "Quem você vence continua vencido. Pode sair, salvar e voltar para a próxima.",
    "Ordem da rota all-Critical: Roxas, Luxord, Axel, Larxene, Marluxia, Saïx, Lexaeus, Xemnas, Vexen, Zexion, Xigbar, Xaldin e Demyx.",
    "Chegue no nível 99, com as formas no LV7 e os Boosts usados em Sora.",
    "Depois da 13ª, abra o baú com a Proof of Nonexistence no próprio jardim.",
]
