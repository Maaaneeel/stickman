# Contrato visual vigente — Balaão em perspectiva

Atualizado por feedback explícito de 02/12/2026. A versão anterior fica no histórico.

## Referências confirmadas

1. assets/balaao-v11-descida-aprovada.png — quadro próximo do Balaão, obtido do exemplo V2 construído sobre a V11.
2. assets/balaao-v11-revelacao.png — mesmo exemplo, personagem e anjo no cenário.
3. assets/cenarios-salomao-v6.jpg — prancha ORIGINAL do Salomão.

O usuário destacou estas três imagens como corretas. A prancha assets/cenarios-salomao-blender-v2.jpg foi explicitamente rejeitada como estilo. Não usar os humanos volumétricos dessa adaptação como substitutos dos desenhos acima.

## Efeito espacial obrigatório

O humano parece ter volume e pertencer ao mundo 3D, mantendo a camada visível desenhada. A expressão “2,5D” sozinha não especifica isso. Conservar cabeça oval branca, feições simples, cabelo integrado, ausência de nariz ou pescoço aparente, roupa desenhada, membros finos e contorno escuro. Não trocar por esfera bege/plástica ou olhos esféricos. Não reduzir a uma máscara plana rígida, mesmo que ela tenha um rig invisível.

Na V11, a roupa usa seções elípticas no espaço para reconstruir a silhueta conforme a vista; cabeça e marcas são redesenhadas com perspectiva e orientação. Olhos e boca vêm do hemisfério voltado para a ação. Membros e contatos permanecem no mundo, com oclusões reais. A luz/cel shading e o cenário reforçam a presença espacial. O movimento da câmera evidencia esse volume aparente.

scripts/drawn_primitives.py fornece traços e polígonos frontais. Importá-lo não instala o método inteiro. scripts/perspective_actor.py fornece uma base do redesenho adaptado da V11; requer pose externa e câmera real, contém proporções e rosto idoso de partida, não rig/atuação completos. Consulte references/perspectiva-balaao-e-camera.md para o contrato de entrada e limites.

## Câmera e atuação

Fazer uma viagem com descoberta: geral alto/distante, aproximação, entrada ou chegada, close e recuo/orbita motivada. Evitar plano amplo com movimento mínimo, fundo escalado, órbita constante e salto de posição. Atravessar portas reais, sem atravessar teto/parede. Chão, móveis, texturas e sombras continuam ancorados.

Privilegiar frente e três quartos; evitar ao máximo costas completas. Cabeça e peito têm orientação coerente no mundo, sem perseguir artificialmente a lente. O desenhador adapta a vista; não faz o corpo girar para encarar a câmera.

Expressões têm intenção e transição. Sobrancelhas antecipam reação, olhos piscam, barba acompanha a boca quando houver fala. Checar pose, articulações, contatos, oclusões e escala no render. Uma métrica de erro zero não certifica naturalidade.

## Conferência antes do render completo

Abrir as referências confirmadas. Inspecionar início, chegada, close, órbita e revelação antes de expandir a sequência. O rosto deve caber no close, salvo corte explicitamente planejado; revelação precisa mostrar a informação, com margem para asas e personagens. Conferir o campo de visão efetivo em vídeo vertical: lente e distância nominal não bastam.

Revisar todos os frames finais decodificados; informar se foram pranchas, imagens individuais ou reprodução contínua. Nunca inventar escuta, aprovação artística, porcentagem de similaridade ou automação de fiscalização de estilo.
