# Stickman — desenho em perspectiva e cenários Blender

Skill de produção em português: humanos desenhados sobre poses 3D, câmera narrativa, cenário cartoon e legendas por palavra.

## Estado desta publicação

Textos, código e roteiro estão publicados. As cinco imagens citadas em `assets/` ainda dependem de autorização explícita para publicação pública. Elas existem na instalação local do usuário, mas não acompanham esta revisão do GitHub. Forneça essas imagens ao agente antes de produzir; não substitua as referências por uma interpretação do nome “2,5D”.

## Começar no Claude Code ou outro agente

1. Baixe ou clone o repositório e forneça as imagens locais pendentes. Apenas colar SKILL.md também perde as bibliotecas.
2. Peça ao agente para ler [SKILL.md](SKILL.md), abrir as três referências confirmadas e ler os documentos pertinentes.
3. Para o episódio atual, forneça [narração V2](examples/homem-justo-republica/roteiro-v2.txt) e [direção visual](examples/homem-justo-republica/PLANO.md). Ambos podem ser alterados pelo pedido mais recente do usuário.
4. Use Blender instalado localmente e ferramentas locais de composição. Os scripts de desenho importam `bpy` e devem rodar no Python do Blender; não são um gerador de vídeo autônomo.
5. Não são fornecidas credenciais. Não publique chaves ou `.env` e não faça chamadas pagas por instalar a skill.

## O que está incluído

- Contratos de câmera, atuação e legenda, com identificação das referências confirmadas de Balaão e Salomão original (imagens pendentes).
- `scripts/drawn_primitives.py` e `scripts/perspective_actor.py`: desenho frontal e em perspectiva com poses externas.
- Histórico claramente separado e registro da rejeição da imagem Blender/Salomão como estilo.
- Exemplo do homem justo: narração sem nomear Jesus, direção visual que o representa, fontes e limites de interpretação.

Não inclui todos os vídeos, blends, cenários ou um rig de animação universal. Não há certificação automática de estilo. Imagens estáticas não comprovam movimento. Verifique contatos, enquadramentos e frames do render efetivo.

Formatos atuais: 38, 45 e 58 segundos, com duração flexível quando o usuário pedir. Uma única tomada de voz após aprovação e preservação dessa tomada nas revisões visuais. Veja [economia](references/continuidade-e-economia.md).
