---
name: stickman
description: Cria Shorts com humanos desenhados em 2D sobre rig 3D invisível, animais e cenários cartoon 3D, câmera de drone e narração. Inclui funções do desenho aprovado para reutilização no Blender.
---

# Stickman

## Aparência vigente — ler antes de construir o elenco

O humano visível é um desenho cartoon 2D sobre movimento e profundidade 3D. Rig 3D não significa personagem volumétrico visível. Preserve rosto oval branco, feições desenhadas simples, roupa de silhueta desenhada, braços e pernas finos, cabeça integrada ao corpo e contorno escuro. A sombra cel e o recorte de luz acompanham a iluminação sem transformar a cabeça numa esfera de pele bege. Animais, cenário e objetos continuam 3D.

Abra [a referência visual do personagem aprovado](assets/personagem-aprovado-balaao-v7.png) antes de criar um novo elenco. É um recorte de uma cena: conserve sua linguagem gráfica, adaptando o personagem, a pose e o enquadramento à história. Leia [o contrato visual e a implementação reutilizável](references/contrato-visual.md). Use a implementação desenhada existente como ponto de partida; escrever “desenhado” no nome de uma esfera ou de uma caixa não produz esse acabamento. Confira o resultado renderizado em comparação com a referência antes de expandir a animação.

As funções de desenho aprovadas estão incluídas em [scripts/drawn_primitives.py](scripts/drawn_primitives.py), sem executar a cena de Balaão. Importe esse módulo no Blender, chame `initialize()` e reutilize `head`, `polygon` e `line` para a camada humana. Adapte cabelo, roupa e expressão mantendo a linguagem gráfica. O módulo não fornece o rig nem a animação completos: conecte o desenho à pose no espaço 3D, com orientação de vista e oclusões coerentes. Uma malha ou curva plana usada como desenho é compatível com o estilo; uma cabeça volumétrica genérica com olhos esféricos muda o acabamento. Em outro diretório, resolva os recursos relativamente à pasta desta skill, sem depender de arquivos no diretório de trabalho.

Prioridade confirmada em 30/11/2026, em ordem de importância — gráficos, jogo de câmera e narração. Use os gráficos do Salomão como referência de acabamento. O voo do teste Balaão de dez segundos foi aprovado como referência principal de câmera, com a Casa na Rocha como referência complementar. Em 02/12/2026 o usuário aprovou a iluminação EEVEE da V6 e pediu personagens humanos desenhados em 2D no estilo do Salomão, com animais, objetos e cenário em 3D. O desenho dos personagens da V7 foi aprovado; a animação segue em revisão, especialmente pose montada, braços e giros. Os roteiros anteriores continuam em desenvolvimento. Esta é uma linguagem própria de stickman e as referências sketchbook de outras séries da pasta dependem do pedido do usuário.

Leia [Câmera aprovada e iluminação](references/camera-e-luz.md) ao dirigir os planos e escolher o render. Leia [Direção e roteiro](references/roteiro-e-direcao.md) para escrever e dirigir. Leia [Blender e pipeline](references/blender-e-pipeline.md) para render e verificações.

Antes de construir o ambiente, leia [Composição de cenários, com exemplos do Salomão](references/composicao-de-cenarios.md) e abra as pranchas incluídas. Dimensione o cenário a partir do personagem e dos apoios; organize primeiro plano, ação e fundo, foco narrativo, percurso de câmera e luz motivada. Mantenha a arquitetura ancorada e modele o volume necessário às órbitas e aos contatos. As referências ensinam relações espaciais, não impõem um palácio a toda história.

Para as legendas, siga [Legendas palavra por palavra](references/legendas.md): preserve o desenho e o salto de entrada do teste Balaão, sincronizando cada palavra com o áudio final. O usuário pediu explicitamente que esse estilo fosse registrado em 02/12/2026.

Para animações, revisões e retomada após interrupções, leia [Atuação, continuidade e retomada](references/atuacao-e-retomada.md). Essa referência registra a sequência corrigida de Balaão e distingue direção aprovada de versões ainda em avaliação.

Para construir ou revisar caminhada, gestos, giros, expressões e interações, siga [Atuação geral, profundidade e validação](references/atuacao-geral-e-validacao.md). O teste de importação da biblioteca de desenho não valida esses comportamentos. Leia também os [limites operacionais e o fluxo entre chats](references/operacao-e-recursos.md) antes de gerar mídia paga ou retomar um render.

## Entrada

Se já houver áudio anexado, vá para a montagem. Use o texto final que o acompanha para alinhar as palavras. Se não houver áudio e o ponto de partida estiver indefinido, pergunte uma vez “De onde vamos começar?”, com as opções de áudio pronto, roteiro que precisa de narração, ou ideias e roteiro.

- Áudio pronto — receba o arquivo e o texto final, quando houver, e siga para a montagem.
- Roteiro pronto — refine somente quando necessário, devolva o texto para aprovação e depois gere a voz no ElevenLabs já autorizado. Se o usuário preferir gravar, envie orientações curtas e receba a gravação.
- Ideias — apresente exatamente dez ideias numeradas e peça o número escolhido ou “mais”. Cada uma traz título de cinco a oito palavras, primeira frase falada, virada final, duas ou três ações animáveis e o status de relato documentado, relato disputado ou tradição. Confira os fatos-chave antes de apresentá-las como verdadeiras. Nos temas bíblicos, identifique a passagem e diferencie relato, interpretação e reconstrução. Varie os temas dentro do escopo pedido.

Se o usuário já escolheu a história ou deu uma revisão visual concreta, siga desse ponto. Para episódios novos, pergunte a duração quando ela estiver indefinida. Use 20 a 30 segundos como sugestão inicial e aceite 45 a 60 segundos quando a história pedir. A duração indicada pelo usuário prevalece. Um teste explicitamente pedido de dez segundos usa os dez segundos.

## Roteiro e áudio

Escreva uma abertura curta e inesperada, com causa e consequência física. Dê contexto breve, aumente o risco em duas a quatro batidas e use pequenas pontes de curiosidade. Introduza o mecanismo ou a revelação e encerre com uma frase curta e irônica. Use português brasileiro falado, números por extenso e frases legíveis. Uma piada de exagero pode entrar quando combina com a história. A narração acrescenta informação à ação.

Envie o texto copiável, contagem de palavras, duração estimada e um parágrafo de plano visual. Aprovação do novo texto vem antes de gerar voz. O ponto de partida de cerca de 3,7 palavras por segundo deve ser ajustado ao gesto e à interpretação. Gere primeiro a voz aprovada. O áudio final define os tempos do clipe. A montagem pronta define a sincronização final da legenda.

## Gráficos, câmera e atuação

Preserve o cartoon 2,5D — personagens humanos desenhados em 2D, cabeças ovais brancas com sombra cel discreta, expressões desenhadas, membros finos, cabelo e acessório integrados; animais, objetos e cenário em 3D com outlines e iluminação coerente. A pose sentada mostra quadril apoiado no assento, coxas, joelhos e pés posicionados. Sela, rédea e laço têm forma e pontos de contato próprios.

O usuário esclareceu em 02/12/2026 que o personagem mantém um rig 3D por baixo: articulações, apoio, profundidade e contato vêm desse rig; a camada visível é desenho 2D que acompanha a pose e o ângulo. O volume pode ajudar a leitura, preservando o acabamento desenhado. O desenho da V7 de Balaão foi aprovado; a animação continua em revisão. O personagem se orienta pela ação no mundo. Prepare vistas de frente, três quartos, perfil e costas; a câmera revela essas vistas, sem obrigar cabeça e roupa a olharem para a lente. Preserve identificação anatômica, contatos e ordem de profundidade durante o giro. Naturalidade exige revisar a pose e o arco dos membros; erro de alvo zero sozinho não comprova uma interação correta.

Na encenação, privilegie frente e três quartos: a câmera acompanha o movimento para manter rosto e gestos visíveis, como num palco. Perfil e costas podem aparecer brevemente quando a ação pedir. O corpo continua orientado pela ação no mundo; preserve desenhos corretos de perfil e costas mesmo quando a câmera prioriza a frente.

A câmera acompanha a história como um drone. Use vários ângulos, cada um revelando um momento, com poucos cortes e deslocamentos contínuos. A câmera pode aproximar uma ação, orbitar e revelar o mesmo personagem em outro momento ou lugar. Faça close real nas mãos, no apoio, no objeto e na consequência. Planeje o que o voo revela ou oculta. Movimentos leves e curvas suaves devem conservar a legibilidade. Corte quando a ação ou o salto temporal pedir, mantendo continuidade visual.

Em ações complexas, separe a preparação, uma pose intermediária legível e a consequência. Na revisão da descida de Balaão, o usuário pediu girar a perna esquerda e o quadril, sentar de lado voltado para a câmera e só depois descer. Evite perfil puro quando ele empobrece o desenho. Além do comprimento dos membros, meça mudanças de orientação entre quadros: uma solução de IK pode manter os comprimentos e ainda inverter o plano do joelho. Use continuidade do plano de dobra e confirme novamente contatos e colisões após suavizar.

Cheque todas as poses e todos os frames decodificados. Nos trechos de interação, teste também profundidade projetada, colisão e apoio. Inspecione visualmente os primeiros três segundos consecutivos e os trechos de contato. Renderize no computador do usuário, preserve versões e informe o alcance real da revisão. Som padrão de voz e efeitos pontuais. Música e ambiência entram por pedido explícito.
