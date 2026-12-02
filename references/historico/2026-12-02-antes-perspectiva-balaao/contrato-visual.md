# Contrato visual — correção de 02/12/2026

## O desvio observado

O usuário informou que o novo chat devolveu um personagem 3D. A inspeção de `video-projects/joao-patmos-stickman/build.py` confirmou uma construção nova com esferas para cabeça, olhos e cabelo, pele bege e túnica em caixa volumétrica. O quadro `out/joao-patmos-stickman/v1/still-0150.png` mostra esse desvio. O nome “rosto desenhado” usado no código não é evidência de aparência 2D. Essa versão não substitui a referência aprovada de Balaão/Salomão.

## Resultado que deve permanecer

- Humanos: silhueta e feições desenhadas, cabeça oval branca, sem nariz acrescentado, sem pescoço visível, cabelo/acessório integrados, roupas simples, membros finos curvados. Sombra cel discreta e highlight coerentes com a luz; evitar acabamento de boneco plástico ou cabeça esférica bege.
- Movimento: esqueleto procedural no espaço 3D dirige quadril, peito, cabeça e articulações. A arte acompanha a pose e a vista; frente, três quartos, perfil e costas precisam existir. Não usar um desenho sempre voltado à câmera para esconder giros.
- Ambiente, animais e objetos: 3D cartoon, perspectiva, paralaxe, outlines e sombras de contato. Blender é a ferramenta, não uma autorização para converter o acabamento humano em 3D volumétrico.
- Expressões: sentimento condizente com a frase, sobrancelhas antecipam a boca, transição suave de dez a trinta quadros quando compatível com o tempo da fala, mudanças na forma dos olhos escondidas em piscadas. Sobrancelhas separadas dos olhos. Suor e lágrimas nas reações pertinentes; expressão extrema reservada ao pico. Em personagens barbados, a barba participa da fala, sem uma boquinha solta por cima.
- Câmera: voos suaves, aproximação de ações, órbitas e revelações narrativas com poucos cortes. Frente e três quartos favorecem a atuação; não travar a orientação do corpo na lente.
- Áudio: voz aprovada preservada durante revisões visuais; SFX de gesto, contato e reação, sem música ou ambiência por padrão. Legenda palavra por palavra com entrada saltada conforme `legendas.md`.

## Reutilização concreta

O módulo `../scripts/drawn_primitives.py` acompanha a skill e contém as funções `head`, `polygon`, `line`, `oval`, `bez` e os materiais da V7. Sua importação não executa episódio, não carrega blend, não renderiza e não lê argumentos de linha de comando. Chame `initialize()` uma vez para criar a coleção e a paleta na cena atual. Ele é uma biblioteca de desenho; rig, corpo adaptado, vistas laterais/costas, expressões e animação precisam ser conectados pela implementação do episódio. Não executar o antigo `characters_2d.py` inteiro num episódio novo.

Na raiz de origem `/Users/manelzimmm/Documents/ChatGPT/Canal dark histórias dos heróis da fé`:

- `video-projects/balaao-drone-10s/characters_2d.py`: desenho que deu origem à camada humana aprovada. Ler as funções antes de adaptar; não executar cegamente a cena completa para uma nova história.
- `video-projects/stickman-animation-lab/build_side_sit.py`: aplicação da arte ao rig procedural com orientação no mundo e continuidade IK. Suas ações de montaria são específicas do teste, não movimentos universais.
- `out/balaao-drone-10s/v7-personagens-2d/balaao-2d-mundo-3d.mp4`: referência do desenho aprovado, não aprovação de toda a animação.
- `out/balaao-drone-10s/v6-iluminacao/balaao-iluminado.blend`: luz aprovada; não reutilizar humanos antigos dessa cena como se fossem o novo desenho.

O PNG em `assets/personagem-aprovado-balaao-v7.png` acompanha a skill para que o acabamento não dependa somente de caminhos externos. Ele não comprova movimento e não substitui a inspeção do MP4. Se os scripts do projeto não estiverem disponíveis, reproduza o contrato visual a partir dessa referência; não faça substituição silenciosa por humanos volumétricos genéricos.

## Conferência antes de expandir um novo episódio

Renderizar enquadramentos representativos de frente/três quartos e de contato; comparar com a imagem incluída: rosto branco e desenhado, silhueta simples, membros finos, desenho da roupa e separação de planos. Corrigir o desvio na construção do elenco antes do render completo. Essa conferência é trabalho do agente e não acrescenta uma aprovação obrigatória do usuário. Testes de colisão ou ausência de erros de render não verificam fidelidade gráfica.

## Estado e prioridade

Referências vigentes: gráficos Salomão e personagem Balaão V7; iluminação Balaão V6; câmera Balaão V3 e Casa na Rocha. Animação V11 ainda aguarda avaliação artística. Estudos de rosto 3D foram explorados historicamente, mas não são a direção atual. Um pedido de “vídeo novo” muda a história, não o estilo. Alterações futuras explícitas do usuário prevalecem.
