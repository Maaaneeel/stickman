# Legendas palavra por palavra

Registro de 02/12/2026: o usuário pediu guardar na skill o estilo já usado no teste Balaão. A referência visual é `out/balaao-drone-10s/v5-legendas/balaao-teste-legendas.mp4`, no projeto de origem. Esse teste possui texto demonstrativo e efeitos sonoros; seus tempos não constituem alinhamento de narração.

Use uma palavra por vez, centralizada, em Arial Bold, preenchimento branco quente `#fffdf8`, contorno escuro `#1f1926` e sombra discreta. Cada palavra entra pequena, sobe com leve overshoot e acomoda na posição de leitura. Preserve a pontuação junto da palavra. Em episódios narrados, alinhe a entrada e a saída à fala efetiva. A legenda acompanha o áudio final e o clipe fechado.

## Parâmetros do teste, como ponto de partida

Em 1080 × 1920 a 30 fps: fonte 72 px, entrelinha 82,8 px, contorno 6 px, centralização horizontal e `CAPTION_TOP=1458`. O topo é a origem da faixa do compositor; a linha de base é calculada com as métricas da fonte. Adapte a posição se necessário para preservar rosto, mãos, objeto e áreas de interface da plataforma.

Entrada de quatro quadros, como pares `(deslocamento vertical em px, escala)`: `(9, 0.92)`, `(-14, 1.075)`, `(-6, 1.025)`, `(0, 1)`. Após o quarto quadro, mantenha posição e escala até a próxima palavra. Escale em torno do centro horizontal e da base da linha. A sombra usa deslocamento `(2, 4)` px e desfoque gaussiano de 2 px. A implementação usa espaçamento de letras reduzido em 1 px. Escale essas medidas proporcionalmente em outras resoluções.

## Dados e verificação

Guarde cada palavra como `{ "text": "Então", "start": 89, "end": 101 }`, com índices de quadro a partir de zero e fim exclusivo. Verifique limites, ordem e ausência de sobreposição. Compare todos os frames decodificados com a imagem sem legenda: presença de texto nos quadros previstos, área externa preservada e ausência de resíduos nos intervalos vazios. Inspecione a legibilidade no tamanho de celular e a entrada em quadros consecutivos. Informe separadamente revisão computacional e visual.

O compositor local é `scripts/finish_solomon_v11.py`. A configuração completa desse teste está em `out/balaao-drone-10s/v5-legendas/gerar.py`; os valores de teste são específicos dessa versão. Disponibilize esses arquivos ou reproduza o contrato descrito aqui quando a skill for usada em outro projeto.
