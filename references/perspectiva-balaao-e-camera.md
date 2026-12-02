# Balaão: profundidade desenhada e viagem de câmera

## Feedback que motivou esta especificação

Os exemplos João/livrinho e Pedro/rede foram rejeitados por pouco deslocamento de câmera e humanos com aparência de máscaras/recortes. A referência aprovada continua sendo o Balaão mais recente e sua descida, não a V7 isoladamente. Depois de abrir as imagens, o usuário confirmou os dois frames do Balaão e a prancha original do Salomão; rejeitou a prancha da adaptação do Salomão para Blender.

## Mecanismo concreto da referência

A V11 é desenhada por quadro sobre pose no mundo. O corpo não é apenas um polígono frontal girado: seções elípticas do torso fornecem os limites da silhueta conforme o ângulo. As feições do rosto são posicionadas em um hemisfério orientado no mundo e projetadas para o desenho visível. A visibilidade das marcas depende da face orientada para a câmera; não há olhos espelhados sobre as costas. Braços, pernas e apoios conservam suas posições tridimensionais.

A função head() da biblioteca frontal não contém esse mecanismo. Usar somente essa função com roupa plana rígida reproduziu o desvio dos exemplos rejeitados. Não resolver a crítica com uma esfera bege ou olhos de bolinha. Comparar a imagem final com as referências confirmadas.

## Biblioteca incluída

`scripts/perspective_actor.py` expõe `PerspectiveActor(name='Humano')`. Importar não cria cena. Instanciar cria as peças de desenho; o chamador fornece a pose a `update(pose, frame, camera)` depois de atualizar a matriz da câmera.

Pose: vetores mathutils para `hip`, `head`, `r` (direita), `fw` (frente), `up`, `hr` (direita da cabeça), `hf` (frente da cabeça); duas posições para cada uma de `hands`, `feet`, `shoulders`, `hips`, `elbows`, `knees`; escalar `surprise`. Os vetores de base devem ser coerentes e normalizados. A biblioteca grava curves e shape keys para o frame solicitado. Rig, ações, orientação, cena, luz, câmera e verificação são responsabilidade do episódio.

Limites: base de humano idoso com barba, proporções do teste, expressão simples e frontal/três quartos. NÃO é personagem universal nem suporte completo a perfil/costas. Adaptar rosto, figurino e vistas conforme a ação. Comprimentos registrados são os da referência, não prova de que outra proporção está errada. Ocultação, colisões, apoio e naturalidade precisam ser verificadas no novo render.

## Viagem de quinze segundos solicitada

Ilha simples vista de cima → casa simples → entrada pela porta → João → close do rosto → recuo gradual com órbita frontal → serafim atrás dele. A câmera mostra a descoberta seguinte; não apenas se move por mover. Usar ambiente real com espessura e aberturas. Lente fixa é um ponto de partida para deixar claro o deslocamento físico, não regra universal.

O campo de visão vertical pode produzir cortes mesmo com distâncias aparentemente seguras. Medir projeção do oval inteiro e dos extremos das asas; conferir os renders de close e final antes da sequência completa. Não mover o fundo para compensar, nem ligar o corpo à direção da lente.

## Serafim e fatos

Isaías 6:2 descreve seis asas: duas cobrem o rosto, duas os pés, duas servem ao voo. Fonte: https://www.biblegateway.com/verse/pt/Isaiah%206%3A2 . A presença junto de João na casa é composição artística do teste solicitado. Não atribuir a Isaías um encontro literal com João. Não misturar automaticamente rodas, olhos e características de outros seres.

O primeiro modelo foi chamado de “meio bizarro”. O usuário confirmou a ideia da viagem, não aprovou aquele serafim como asset definitivo. Simplificar a silhueta, dar leitura aos três pares e validar em perspectiva.

## Operação

Render local no Mac, um processo por vez; esperas espaçadas e logs. Nada de lotes ou regenerações pagas automáticas. Preservar voz de revisões. Quando o usuário pedir expressamente texto aleatório para testar tonalidade, escolher um texto demonstrativo e gerar uma tomada no ElevenLabs; não criar aprovação redundante. Legenda palavra por palavra vem do áudio real. Música/ambiência somente por pedido.

## Fontes de implementação no projeto de origem

- video-projects/balaao-exemplo-10s/build_example.py
- video-projects/stickman-animation-lab/build_side_sit.py
- out/stickman-animation-lab/v11/build-source.py
- video-projects/joao-ilha-15s/actor.py e build.py

Estes caminhos são evidências locais, não dependências obrigatórias da skill instalada. As imagens e bibliotecas essenciais acompanham a skill. Registrar a versão entregue e a cobertura efetiva da revisão em cada projeto.
