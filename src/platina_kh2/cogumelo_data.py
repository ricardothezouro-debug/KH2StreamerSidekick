"""Mushroom XIII: os 13 cogumelos, com a meta e o lugar de cada um."""

from __future__ import annotations

from .rota_base import ficha

REGRA = [
    "Cada cogumelo aparece depois que você termina a história do mundo dele.",
    "Ele está satisfeito quando joga confete. Sem confete, repita: não há limite de tentativas.",
    "As fontes dão metas com pequena diferença. A meta daqui é a mais citada, e a nota mostra a mais dura. Se bater a meta e não vier confete, mire na da nota.",
    "Se faltar dano na primeira passada, deixe para o pós-jogo. Nenhum deles se perde.",
]

COGUMELOS = [
    ficha("cg-1", "Nº 1", "The World That Never Was, Memory's Skyscraper", meta="70 golpes pelas costas em 30 segundos",
          quando="Só depois dos créditos.", nota="Meta mais dura citada: 80.",
          como=["Espere o botão virar Quick Slide antes de usar. Aí Sora aparece atrás dele com tempo para um combo."]),
    ficha("cg-2", "Nº 2", "Halloween Town, Christmas Tree Plaza", meta="Devolver 80 magias", nota="Meta mais dura citada: 87.",
          como=["Reflect e Ether no atalho. Trave a mira e use Reflect logo depois do disparo.",
                "Em Final Form, flutuar no lugar também rebate os tiros."]),
    ficha("cg-3", "Nº 3", "Beast's Castle, The Bridge", meta="Juntar 450 orbes", nota="Meta mais dura citada: 470.",
          como=["Equipe Draw em todo mundo, Draw Ring e a Follow the Wind.", "Cole nele com Quick Run ou Glide."]),
    ficha("cg-4", "Nº 4", "The Land of Dragons, Palace Gate", meta="Derrotar 85 cópias sem ser pego",
          como=["Wisdom Form, andando em círculo e atirando sem parar."]),
    ficha("cg-5", "Nº 5", "Agrabah, Cave of Wonders: Treasure Room", meta="Derrotar em 10 segundos", nota="Meta mais dura citada: 7 segundos.",
          como=["É só dano. Limit Form ou Valor Form com a Decisive Pumpkin.",
                "Antes de satisfazer este, aproveite: ele não morre fácil e serve para subir Valor e Limit até o LV7."]),
    ficha("cg-6", "Nº 6", "Olympus Coliseum, Underworld Caverns: Atrium", meta="Derrotar todas as cópias em 45 segundos", nota="Meta mais dura citada: 42 segundos.",
          como=["Um golpe derruba cada cópia. Final Form com Thundaga de longe limpa cada grupo.", "A formação se repete igual: decore a ordem."]),
    ficha("cg-7", "Nº 7", "Twilight Town, Tunnelway", meta="Derrotar em 10 segundos", nota="Meta mais dura citada: 7 segundos.",
          como=["Encostar nele joga Sora longe. Final Form com Thundaga de fora do alcance, ou Reflega repetida."]),
    ficha("cg-8", "Nº 8", "Twilight Town, The Tower", meta="85 golpes sem deixar cair no chão", nota="Meta mais dura citada: 90.",
          como=["Puxe ele do chão primeiro. Horizontal Slash e Berserk Charge mantêm o combo.", "Empurre o direcional para onde ele voa."]),
    ficha("cg-9", "Nº 9", "Hollow Bastion, Castle Gate", meta="Fazer girar 75 vezes sem parar", nota="Meta mais dura citada: 85.",
          como=["Wisdom Form em círculo, atirando de lados diferentes."]),
    ficha("cg-10", "Nº 10", "Port Royal, Isla de Muerta: Moonlight Nook", meta="Achar e derrotar o verdadeiro em 45 segundos",
          nota="As fontes vão de 45 a 55 segundos. Mire em 45.",
          como=["Fique longe, com os cinco na tela, e siga o verdadeiro enquanto trocam de lugar.", "Pausar no meio da troca ajuda a não perder."]),
    ficha("cg-11", "Nº 11", "Timeless River, Waterway", meta="Zerar o número em 19 segundos", nota="Meta mais dura citada: 18 segundos.",
          como=["Wisdom Form com Negative Combo e duas Finishing Plus. Mantenha ele na frente de Sora."]),
    ficha("cg-12", "Nº 12", "Twilight Town, The Old Mansion", meta="Derrotar 40 cópias em 60 segundos", nota="Meta mais dura citada: 42.",
          como=["Wisdom Form. Ande em volta das colunas para ter linha de tiro."]),
    ficha("cg-13", "Nº 13", "Hollow Bastion, The Great Maw", meta="Falar com ele depois de satisfazer os outros doze",
          quando="Os outros doze satisfeitos.", premio="Winner's Proof e Proof of Peace",
          como=["Vá ao Great Maw e use Look Up."]),
]
