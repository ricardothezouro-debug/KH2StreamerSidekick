"""Perdíveis e pontos sem volta, com a fronteira de cada um."""

from __future__ import annotations

VEREDITO = (
    "No PS4 nenhum troféu deste jogo é perdível. O que existe é uma porta que custa horas "
    "se você passar cedo demais, e alguns itens que somem sem mexer em troféu, quase todos no prólogo."
)

# (id, nome, some quando, parada que avisa, o que fazer, afeta troféu)
PERDIVEIS = [
    ("pd-ap", "Bônus de AP do Dia 2", "Ao falar com Hayner na Station Plaza, no Dia 2", "roxas-1",
     "Tenha 1.200 munny ou mais antes da conversa para ganhar AP +2. Com menos, vem +1 ou nada.", False),
    ("pd-baus-dia3", "Baús de Roxas 1 e 2", "Ao sair de cada estação do sonho, no Dia 3", "roxas-1",
     "Abra o da Station of Serenity e o da Station of Calling no caminho.", False),
    ("pd-belt", "Champion Belt", "Ao terminar a final do Struggle, no Dia 4", "roxas-2",
     "Vença Setzer. Perder dá a Medal no lugar, e não dá para ter os dois. Salve na Sandlot antes do torneio.", False),
    ("pd-baus-dia5", "Baús de Roxas 3 a 9", "Ao investigar o trem fantasma, no Dia 5", "roxas-2",
     "Abra os sete baús da Central Station e da Sunset Terrace antes.", False),
    ("pd-baus-dia6", "Baús de Roxas 10 a 16", "Ao acordar Sora, no Dia 6", "roxas-3",
     "Abra os sete baús da mansão no caminho. Seis ficam antes do Basement Hall e o último, depois de Axel.", False),
    ("pd-anklet", "Dark Anklet", "Quando o portal do Lingering Will abre, depois dos créditos", "dc-1",
     "Abra a loja do Moogle do Disney Castle uma vez antes de terminar o jogo. Depois de aberta uma vez, o item passa a ser vendido também em Twilight Town e Hollow Bastion.", False),
]

NAO_PERDE = [
    ("Os 301 baús de Sora", "Continuam lá no pós-jogo. Um baú que passou pode ser pego depois."),
    ("As 144 peças", "Todas podem ser pegas depois."),
    ("Struggle Champion", "Se não sair com Roxas, sai com Sora na Sandlot."),
    ("My Hero", "Perder a chance em uma luta não fecha o troféu. São dez lutas, e a última é no final do jogo."),
    ("Fichas do diário", "Todos os inimigos comuns voltam, e os chefes são da história."),
    ("Silhuetas, cogumelos e copas", "Dá para tentar até vencer. Perder não fecha nada."),
]
NOTA_MY_HERO = (
    "My Hero é o único que merece cuidado: as dez lutas são de história. Se as nove primeiras passarem sem Mickey, "
    "sobra o Xemnas de armadura. Dá para repetir pelo save do Altar of Naught ou pelo save feito depois dos "
    "créditos, mas cada tentativa refaz a fortaleza."
)

# (id, texto, por quê)
PORTA = [
    ("pt-mundos", "Twilight Town, Hollow Bastion, The Land of Dragons, Beast's Castle, Olympus Coliseum, Disney Castle, Port Royal, Agrabah, Halloween Town e Pride Lands fechados",
     "Mundo aberto impede o Lingering Will."),
    ("pt-sp", "Space Paranoids fechado nas duas visitas", "Também libera Sephiroth e a Hades Paradox Cup."),
    ("pt-aw", "100 Acre Wood fechado, com as cinco Torn Pages usadas", "Ele conta como mundo, mesmo sem inimigos."),
    ("pt-at", "Atlantica fechada, com os cinco capítulos", "Sem ela o final secreto completo não vem."),
    ("pt-loja", "Loja do Moogle do Disney Castle visitada", "Ela some no pós-jogo com a Dark Anklet. Não vale troféu."),
    ("pt-hero", "My Hero já liberado", "Se ainda falta, a chance que resta é o Xemnas de armadura, dentro do final."),
    ("pt-save", "Save separado feito no Altar of Naught", "É a sua saída de emergência. Não grave por cima."),
    ("pt-itens", "Itens cheios: Elixir, Mega-Ether e Hi-Potion em Sora e nos aliados", "São várias lutas seguidas sem loja."),
    ("pt-hab", "Reflect, Cure e Ether nos atalhos. Second Chance e Once More ligadas, se já tiver", "O Critical mata em um combo."),
    ("pt-forma", "Conta de Antiform zerada: use Final Form uma vez antes", "Final Form tira 10 pontos da conta."),
]
DEPOIS_DA_PORTA = [
    "A porta do Altar of Naught abre cinco lutas seguidas. Não há como sair até os créditos.",
    "Depois dos créditos, salve. O save volta para antes da porta, com o pós-jogo aberto.",
    "Entrou com algum mundo aberto? Feche o mundo que falta e vença o final de novo. Nenhum troféu se perde.",
]
