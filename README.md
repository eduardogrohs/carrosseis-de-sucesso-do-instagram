# carrosseis-de-sucesso-do-instagram

Carrosséis e artes do Instagram do Dr. Eduardo Gröhs (@dreduardogrohs), com o código que gera as imagens.

## Conteúdo

- `entregas/CARROSSEL_10_REMEDIOS/`: "10 remédios que podem derrubar a ereção", 7 slides 1080×1350 (PNG, e JPG para publicar em `jpg/`) e `legenda.txt`.
- `entregas/CARROSSEL_8_NUMEROS/`: "8 números que todo homem 40+ precisa saber", 7 slides e legenda (gerado por `gerador/numeros.py` e `numeros.js`).
- `entregas/REELS_VIAGEM/`: 3 Reels (metas 2027, cor da urina, suplementos) e legendas (gerados por `gerador/viagem.py` e `viagem.js`).
- `entregas/REEL_TESTOSTERONA_BAIXA/`: Reel "10 sinais que podem ser testosterona baixa" e legendas (gerado por `gerador/testo_reel.py` e `testo_reel.js`).
- `entregas/CARROSSEL_ESTIMULANTE_NATURAL/`: "Alerta: estimulante natural", 8 slides e legenda (gerado por `gerador/natural.py` e `natural.js`; capa provisória).
- `entregas/ARTE_CHECKUP_2027/`: arte única "Check-up 2027" e legenda (gerada por `gerador/checkup.py` e `checkup.js`).
- `entregas/CARROSSEL_ERECAO_POR_IDADE/`: "Sua ereção aos 20, 30, 40, 50 e 60+", 8 slides e legenda (gerado por `gerador/decadas.py` e `decadas.js`; usa também `gerador/foto/perfil.jpg`).
- `entregas/ARTE_NUMEROS_40+/`: "Os números do homem 40+", imagem 1080×1920, vídeo de 10 s sem som e `legenda.txt`.
- `gerador/`: `build.py` monta o HTML com os textos e o layout; `shot.js` tira as imagens PNG.

## Gerar de novo

Requer Python 3, Node.js e Playwright com Chromium.

1. Coloque o retrato em `gerador/foto/retrato.jpg` (900×1600; não fica no repositório).
2. Rode:

```sh
cd gerador
npm install
npm run build
```

Isso refaz os PNG. Os JPG e o vídeo são convertidos à parte, com ImageMagick e ffmpeg.

## Estilo

Fundo preto, título com número grande em Anton (vermelho e branco), tarja azul, texto em Montserrat, um slide "salva este post" no meio e o rosto só no slide final.

Conteúdo educativo. Não substitui uma avaliação médica individualizada.
