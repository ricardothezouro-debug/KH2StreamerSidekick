# Kingdom Hearts II Final Mix: Platina

Guia de platina em português para o [Streamer Sidekick](https://github.com/ricardothezouro-debug). Feito para a versão de PS4 (HD 1.5+2.5 ReMIX), com tudo no Critical e em um save só.

## O que tem

- **Rota:** 57 paradas na ordem de jogar, com os 301 baús e as 144 peças de quebra-cabeça da visita em que dá para pegar, e caixa para marcar. Têm foto 300 baús e 142 peças; os outros têm só o lugar escrito. Os 16 baús do prólogo entram à parte, com foto, porque não contam no diário. Orichalcum+, receitas, formas, summons e Limits também aparecem na parada em que saem.
- **Porta final:** o que conferir antes do último chefe e o que não se perde.
- **Pós-jogo:** preparo e estratégia de cada luta pesada no Critical.
- **Formas, Síntese, Diário e Gummi:** onde subir cada forma, como evitar a Antiform e contadores ligados à rota. Marcar em um lugar marca no outro.
- **Troféus:** os 51, com filtro.
- **Mais fácil:** o caminho para quem não joga no Critical, separado da rota principal.

Aviso de `PERDÍVEL` aparece sempre, mesmo com spoilers escondidos. As fontes de cada afirmação que pode custar horas estão em [SOURCES.md](SOURCES.md).

## Rodar sozinho

```bash
pip install -r requirements.txt
cd src && python -m platina_kh2
```

Se as fotos não carregarem fora do Sidekick, instale também o `certifi`.

## Testes

```bash
T=$(mktemp -d) && HOME="$T" APPDATA="$T" LOCALAPPDATA="$T" QT_QPA_PLATFORM=offscreen python -m pytest -q
```

Os testes usam uma pasta temporária e nunca tocam o progresso real.

## Créditos

Fotos de [Underbuffed](https://underbuffed.com/kingdom-hearts-2/), [KHGuides](https://www.khguides.com/kh2/collectibles/puzzle-pieces/) e [KHDatabase](https://www.khdatabase.com/Walkthrough:Kingdom_Hearts_II/Puzzle_Piece_Locations), abertas pelo link original e guardadas só no computador de quem usa. Kingdom Hearts é da Square Enix e da Disney. Projeto de fã, sem ligação com as empresas.
