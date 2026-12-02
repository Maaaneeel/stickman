---
name: stickman
description: Cria Shorts com humanos desenhados em 2D sobre rig 3D invisível, animais e cenários cartoon 3D, câmera de drone e narração. Inclui funções do desenho aprovado para reutilização no Blender.
---

# Stickman

## Direção vigente — confirmação de 02/12/2026

A referência principal é o Balaão V11 e o exemplo da descida elogiado pelo usuário, não apenas a biblioteca frontal da V7. Abra [Balaão próximo](assets/balaao-v11-descida-aprovada.png), [Balaão e a revelação](assets/balaao-v11-revelacao.png) e [Salomão original](assets/cenarios-salomao-v6.jpg). Estas são as três imagens que o usuário confirmou como a linguagem desejada. A [adaptação do Salomão para Blender](assets/cenarios-salomao-blender-v2.jpg) foi explicitamente rejeitada como estilo e NÃO deve orientar o elenco ou o acabamento humano.

O humano deve parecer ocupar volume no cenário, conservando rosto oval branco, feições desenhadas simples, ausência de nariz/pescoço aparente, cabelo integrado, roupa desenhada e membros finos. O usuário descreveu “parecer 3D, mas ser 2D” e pediu repetir o efeito do Balaão. Isso não autoriza substituir a referência por cabeça bege esférica, olhos volumétricos ou boneco plástico; também não autoriza uma máscara plana rígida. Aparência do render é o critério.

Leia [Perspectiva do Balaão, viagem e erros rejeitados](references/perspectiva-balaao-e-camera.md) e [Contrato visual](references/contrato-visual.md) antes de construir elenco ou câmera. A diferença concreta do Balaão: pose no mundo, silhueta de roupa recalculada por vista e feições projetadas de uma orientação tridimensional. Copiar somente a arte frontal da função `head()` perde esse mecanismo.

As [funções de desenho](scripts/drawn_primitives.py) continuam como ponto de partida. A [camada de desenho em perspectiva](scripts/perspective_actor.py) adapta o mecanismo V11 para receber poses externas e câmera real; é uma base de humano idoso, não um elenco ou animação universal. O chamador fornece rig, contatos, movimentos, expressões e enquadramento; renderize os extremos e compare com Balaão antes de expandir.

A câmera deve viajar de verdade: estabelecer o lugar de longe/alto, chegar à ação, entrar por uma abertura existente, aproximar até close, recuar e orbitar para revelar a próxima informação. Amplitude depende do roteiro. Pequenas oscilações num enquadramento amplo fixo foram rejeitadas nos testes João/Pedro. Não usar zoom de fundo, órbita constante ou parede que desaparece. Favorecer frente e três quartos; evitar ao máximo costas completas. O corpo se orienta pela ação, sem ficar obrigado a apontar para a lente.

Leia [Câmera e luz](references/camera-e-luz.md), [Composição de cenários](references/composicao-de-cenarios.md), [Atuação geral](references/atuacao-geral-e-validacao.md), [Atuação e retomada](references/atuacao-e-retomada.md), [Blender e pipeline](references/blender-e-pipeline.md), [Roteiro e direção](references/roteiro-e-direcao.md), [Legendas por palavra](references/legendas.md) e [Operação e recursos](references/operacao-e-recursos.md) conforme a tarefa. Nas pranchas de composição, o Salomão ORIGINAL é a referência válida; a adaptação Blender fica apenas no histórico rejeitado.

Prioridade: gráficos, câmera, narração. Luz EEVEE quente, preenchimento suave, materiais foscos, sombras e chão ancorados; cenário, animais e objetos 3D cartoon. Renderizar localmente, um processo por vez. Voz aprovada preservada em revisão visual; novas falas seguem aprovação do roteiro. O pedido explícito de texto aleatório para teste de tonalidade autoriza escolher o placeholder e gerar uma tomada, sem repetir a aprovação já concedida. Legendas acompanham cada palavra no áudio final, com desenho e salto registrados. Somente efeitos pontuais, sem música/ambiência por padrão.

Feedback atual: o usuário confirmou a ideia do voo ilha → casa → close de João → recuo/órbita revelando serafim. Chamou o primeiro modelo do serafim de “meio bizarro”; esse modelo não é padrão aprovado. O vídeo de quinze segundos com voz e legendas recebeu depois o retorno “VOCÊ entendeu tudo!!”. Isso confirma a direção geral para continuar, sem tornar o serafim um asset definitivo ou aprovar automaticamente cada detalhe.

## Entrada

Se já houver áudio anexado, vá para a montagem. Use o texto final que o acompanha para alinhar as palavras. Se não houver áudio e o ponto de partida estiver indefinido, pergunte uma vez “De onde vamos começar?”, com as opções de áudio pronto, roteiro que precisa de narração, ou ideias e roteiro.

- Áudio pronto — receba o arquivo e o texto final, quando houver, e siga para a montagem.
- Roteiro pronto — refine somente quando necessário, devolva o texto para aprovação e depois gere a voz no ElevenLabs já autorizado. Se o usuário preferir gravar, envie orientações curtas e receba a gravação.
- Ideias — apresente exatamente dez ideias numeradas e peça o número escolhido ou “mais”. Cada uma traz título de cinco a oito palavras, primeira frase falada, virada final, duas ou três ações animáveis e o status de relato documentado, relato disputado ou tradição. Confira os fatos-chave antes de apresentá-las como verdadeiras. Nos temas bíblicos, identifique a passagem e diferencie relato, interpretação e reconstrução. Varie os temas dentro do escopo pedido.

Se o usuário já escolheu a história ou deu uma revisão visual concreta, siga desse ponto. Os formatos atuais do usuário são 38, 45 e 58 segundos. Escolha o formato adequado ao roteiro; esclareça a duração somente quando necessário. O usuário liberou este roteiro do homem justo para ultrapassar 45 segundos; duração final depende da fala e da atuação. A duração indicada pelo usuário prevalece. Um teste explicitamente pedido de dez segundos usa os dez segundos.

## Roteiro e áudio

Escreva uma abertura curta e inesperada, com causa e consequência física. Dê contexto breve, aumente o risco em duas a quatro batidas e use pequenas pontes de curiosidade. Introduza o mecanismo ou a revelação e encerre com uma frase curta e irônica. Use português brasileiro falado, números por extenso e frases legíveis. Uma piada de exagero pode entrar quando combina com a história. A narração acrescenta informação à ação.

Envie o texto copiável, contagem de palavras, duração estimada e um parágrafo de plano visual. Aprovação do novo texto vem antes de gerar voz. O ponto de partida de cerca de 3,7 palavras por segundo deve ser ajustado ao gesto e à interpretação. Gere primeiro a voz aprovada. O áudio final define os tempos do clipe. A montagem pronta define a sincronização final da legenda.

## Gráficos, câmera e atuação

Preserve o cartoon 2,5D — personagens humanos desenhados em 2D, cabeças ovais brancas com sombra cel discreta, expressões desenhadas, membros finos, cabelo e acessório integrados; animais, objetos e cenário em 3D com outlines e iluminação coerente. A pose sentada mostra quadril apoiado no assento, coxas, joelhos e pés posicionados. Sela, rédea e laço têm forma e pontos de contato próprios.

O usuário esclareceu em 02/12/2026 que o personagem mantém um rig 3D por baixo: articulações, apoio, profundidade e contato vêm desse rig; a camada visível é desenho 2D que acompanha a pose e o ângulo. O volume pode ajudar a leitura, preservando o acabamento desenhado. A V7 é referência histórica do desenho; a referência principal atual é o Balaão mais recente/V11 e o exemplo da descida elogiado, com a ressalva registrada sobre o arco da perna. O personagem se orienta pela ação no mundo. Prepare vistas de frente, três quartos, perfil e costas; a câmera revela essas vistas, sem obrigar cabeça e roupa a olharem para a lente. Preserve identificação anatômica, contatos e ordem de profundidade durante o giro. Naturalidade exige revisar a pose e o arco dos membros; erro de alvo zero sozinho não comprova uma interação correta.

Na encenação, privilegie frente e três quartos: a câmera acompanha o movimento para manter rosto e gestos visíveis, como num palco. Perfil e costas podem aparecer brevemente quando a ação pedir. O corpo continua orientado pela ação no mundo; preserve desenhos corretos de perfil e costas mesmo quando a câmera prioriza a frente.

A câmera acompanha a história como um drone. Use vários ângulos, cada um revelando um momento, com poucos cortes e deslocamentos contínuos. A câmera pode aproximar uma ação, orbitar e revelar o mesmo personagem em outro momento ou lugar. Faça close real nas mãos, no apoio, no objeto e na consequência. Planeje o que o voo revela ou oculta. Movimentos leves e curvas suaves devem conservar a legibilidade. Corte quando a ação ou o salto temporal pedir, mantendo continuidade visual.

Em ações complexas, separe a preparação, uma pose intermediária legível e a consequência. Na revisão da descida de Balaão, o usuário pediu girar a perna esquerda e o quadril, sentar de lado voltado para a câmera e só depois descer. Evite perfil puro quando ele empobrece o desenho. Além do comprimento dos membros, meça mudanças de orientação entre quadros: uma solução de IK pode manter os comprimentos e ainda inverter o plano do joelho. Use continuidade do plano de dobra e confirme novamente contatos e colisões após suavizar.

Cheque todas as poses e todos os frames decodificados. Nos trechos de interação, teste também profundidade projetada, colisão e apoio. Inspecione visualmente os primeiros três segundos consecutivos e os trechos de contato. Renderize no computador do usuário, preserve versões e informe o alcance real da revisão. Som padrão de voz e efeitos pontuais. Música e ambiência entram por pedido explícito.

## Uso em outro agente e economia

Leia [Continuidade e economia](references/continuidade-e-economia.md) e o [guia de uso](README.md). Os arquivos Markdown, as imagens e os scripts Python são utilizáveis por Claude Code ou outro agente com acesso ao projeto; `agents/openai.yaml` é metadado opcional do Codex. Abra as imagens em vez de interpretar apenas “2,5D”.

O [episódio do homem justo](examples/homem-justo-republica/PLANO.md) e sua [narração vigente](examples/homem-justo-republica/roteiro-v2.txt) acompanham a skill como exemplo específico, não como regra para todas as histórias. Nesse episódio, Jesus aparece nas imagens mas não é nomeado no áudio ou nas legendas que o transcrevem. Não inferir autorização de geração paga apenas por instalar esta skill.
