# Atuação, continuidade e retomada

## Direção confirmada em 02/12/2026

- Aparência: personagem cartoon desenhado em 2D sobre um esqueleto procedural 3D; oval branco, sombra cel discreta, roupa simples, membros finos e cabelo/faixa integrados. O desenho do Balaão V7 foi aprovado. Animais, objetos, cenário, perspectiva e contato permanecem em 3D.
- Iluminação: preservar a luz EEVEE aprovada do Balaão V6. A referência gráfica do Salomão continua pertinente; manter o desenho, sem retornar às cabeças com aparência de esfera plástica.
- Encenação: a câmera privilegia frente e três quartos, como num palco, acompanhando a ação. O corpo se orienta no mundo; a câmera não determina sua direção. Perfil e costas são possíveis quando necessários, mas o perfil puro do laboratório foi considerado estranho. Não reintroduzir o comportamento que obriga cabeça e roupa a olhar para a lente.
- Movimento: o usuário rejeitou a descida do laboratório V9, que parecia quebrar a perna. A ordem solicitada é retirar e passar a perna esquerda por cima, girar o quadril, ficar sentado de lado na jumenta com as duas pernas do mesmo lado e o peito voltado para a câmera; só depois descer. Uma pose intermediária legível separa o giro da aterrissagem.
- Revisão: o usuário é o juiz da naturalidade. A direção acima está confirmada; os testes geométricos e elogios ao desenho não aprovam automaticamente uma nova animação.

## O que melhorou o mecanismo de animação

Use um sistema de coordenadas anatômico explícito. No estudo, a jumenta aponta para +X, a descida acontece em -Y e o quadril gira até aproximadamente -90 graus para sentar de lado. São parâmetros deste piloto, não regras universais para outras histórias.

Conserve os comprimentos dos segmentos e os pontos de contato; inclua quadril, peito, cabeça, ombros, cotovelos, mãos, joelhos e pés. O rig atual é procedural, calculado em Python, e a arte é gravada em curvas e shape keys. Não pressupor que a cena contém um objeto Blender Armature.

IK com comprimento correto ainda pode inverter o plano de dobra quando o vetor guia se alinha à perna. Medir orientação e variação entre quadros é necessário. No teste, a variação de um segmento chegou a cerca de dezenove graus em um quadro. O transporte paralelo do plano anterior para o novo eixo do membro, seguido de um limite de giro desse plano, reduziu o máximo observado para aproximadamente sete graus e meio. O limite de três graus por quadro usado no código restringe o plano de dobra, não a rotação total do segmento. Recalcule e confira as métricas se mudar fps, duração, posição dos alvos ou proporções.

Os estribos foram encurtados para expor o joelho dobrado e evitar que a correia esconda a perna. A pose precisa comunicar peso apoiado na sela, coxas abertas e uma perna de cada lado. Ao sentar de lado, o assento sustenta o peso enquanto os pés estão suspensos. Pés suspensos mantidos numa pose não devem ser descritos como pés plantados no chão. A descida transfere o peso aos pés antes de liberar as mãos.

## Checagens que se complementam

1. Medir comprimento, alcance das mãos, orientação cabeça/peito, direção dos segmentos e estabilidade dos apoios em todas as poses.
2. Verificar malhas das pernas contra assento e arções. Um contato no animal não é o mesmo que uma perna atravessando a sela. O laboratório revelou interseções que não eram evidentes em um plano geral.
3. Usar mapas de profundidade separados para cabeça, roupa, cada braço, mão e perna, além do animal e sela. Sobreposição projetada não comprova colisão física. Representar os contatos intencionais.
4. Usar a matriz real de projeção do Blender com a proporção vertical do render. Copiar matrizes e dados das malhas avaliadas antes de avançar o dependency graph. No rasterizador local, `np.einsum` e cópias explícitas estabilizaram o cálculo após avisos numéricos com referências temporárias e multiplicação matricial. Tratar mapas gerados durante avisos de NaN/overflow como testes inválidos.
5. Rever o MP4 decodificado por inteiro. Contar quadros, timestamps, duração, legenda e efeitos; inspecionar todos os quadros em sequência, com detalhe adicional nos contatos e primeiros três segundos. Declarar quando a inspeção foi em pranchas, em vez de reprodução contínua. Ausência de colisão não atribui uma nota de naturalidade.

## Continuidade operacional

Renderizar no Mac do usuário e preservar as versões. Guardar roteiro vigente, script-fonte, blend, poses, relatórios, áudio, legendas e saída por versão. Antes de reiniciar após um aviso de conexão, ler o final do log, contar os PNGs e verificar se o MP4 já foi produzido. A conexão do aplicativo pode cair enquanto o processo local continua; isso é uma possibilidade operacional, não um diagnóstico de uma falha específica.

Retomar somente quadros faltantes quando a cena não mudou. Após alterar poses, câmera, luz, materiais ou amostragem, identificar quais quadros ainda são compatíveis antes de reaproveitar. Registrar a verificação feita. Nunca iniciar um segundo render concorrente do mesmo intervalo sem conferir o processo existente.

O usuário instruiu parar quando restarem cinco por cento do limite de uso. Quando a ferramenta de uso fornecer porcentagem consumida, calcular a restante. Um registro de cinco por cento consumidos significa noventa e cinco por cento restantes. Não confundir o saldo de créditos extras com a franquia normal. Preservar também o teto monetário de cinco reais para chamadas pagas e o limite anterior de trinta tentativas, salvo autorização posterior; render local não implica autorização para geração paga adicional. Conferir os detalhes em `operacao-e-recursos.md`.

## Fontes do projeto de origem

Pasta: `~/Documents/ChatGPT/Canal dark histórias dos heróis da fé`. Caminhos a seguir são relativos a ela:

- `video-projects/stickman-animation-lab/ROTEIRO-02-DESCIDA-DE-LADO.md`: direção vigente do estudo de vinte segundos.
- `video-projects/stickman-animation-lab/build_side_sit.py`: giro do quadril, pose sentada de lado, descida e continuidade das juntas. O `build.py` anterior é histórico e não implementa essa sequência.
- `video-projects/stickman-animation-lab/audit_side_sit.py` e `depth.py`: métricas do rig e mapas/colisões.
- `video-projects/stickman-animation-lab/finish_side_sit.py` e `review_side_sit.py`: áudio pontual, legendas de fase e revisão do MP4.
- `out/stickman-animation-lab/v11/`: versão de referência da descida posteriormente elogiada; seiscentos quadros em vinte segundos a trinta fps, 1080 × 1920. A V9 é a versão anterior entregue e criticada pela descida. Atualização posterior: o usuário elogiou explicitamente a descida da V11 reutilizada no exemplo de dois segundos. Esse elogio não aprova a passagem da perna anterior, que deve vir pela frente.
- `video-projects/stickman-animation-lab/RETOMADA.md`: estado operacional atualizado e comandos de continuação. O estado da execução pertence ao projeto e deve ser atualizado antes de transferir para outro chat.

Esses arquivos não estão embutidos automaticamente na skill. Em outro projeto, fornecer os recursos necessários ou implementar o mesmo contrato; não alegar que caminhos de origem existem no novo computador.
