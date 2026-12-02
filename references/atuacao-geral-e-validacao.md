# Atuação, expressões e validação de episódios

## Movimento humano que preserva o desenho

Construir a atuação por intenção: olhar o alvo, preparar o corpo, executar o gesto, fazer contato, mostrar a consequência e acomodar o peso. O tronco e o quadril participam; não animar só a extremidade do braço. Respeitar pequenas antecipações, atrasos entre partes e arcos contínuos, sem aplicar uma oscilação genérica a todos os membros. Uma pausa de personagem ainda pode ter respiração discreta, mudança de olhar e reação contextual; não usar tremor para simular vida.

O rig inclui quadril, peito, cabeça, ombros, cotovelos, mãos, joelhos e pés. Definir comprimentos e eixos anatômicos. Joelhos e cotovelos dobram no plano coerente com a orientação do corpo; evitar ombros levantados sem intenção, cotovelos invertidos e pernas abertas durante toda a caminhada. Braços desenhados têm curvas limpas e leitura de articulação; a curva não deve esconder um osso que estica, um cotovelo que inverte ou uma mão que perde contato.

Na caminhada, alternar apoio e balanço, transferir peso entre os pés e deslocar a raiz na velocidade dos passos. Travar o pé de apoio no mundo durante o intervalo de contato. O pé em balanço faz um arco com folga do terreno e pousa antes de assumir o peso. Verificar mudanças de direção e parada, não só o ciclo central. Não repetir passos quando a raiz já parou, nem mover a raiz com os dois pés travados. Joelhos, quadril e peito amortecem a chegada.

Para ajoelhar, sentar, levantar e descer, identificar qual superfície sustenta o corpo em cada fase. Conferir o apoio intermediário e a transferência de peso. Montaria e martelada têm regras específicas já documentadas; não reaplicar suas poses mecanicamente a outras ações.

## Ordem de profundidade e orientação

O braço perto da câmera pode passar à frente do torso quando o gesto pede; o distante pode ficar atrás. Essa ordem resulta da pose e da câmera. Não deixar os dois braços sempre na frente ou sempre atrás. Separar segmentos e mãos quando uma única ordem de desenho não consegue representar o contato. Conferir os ombros: o braço sai de uma posição anatômica legível, sem parecer pendurado no pescoço ou destacado do corpo.

Cabeça, roupa, cabelo, mãos e pés compartilham uma orientação corporal coerente. Virar a cabeça não é virar o personagem inteiro. O olhar pode se desviar do peito de forma natural, mas não inverter o rosto enquanto o torso permanece de frente. Em perfil/costas, usar a vista desenhada correspondente, com cabelo cobrindo o rosto quando apropriado; não espelhar a face frontal indiscriminadamente.

A arte frontal plana não pode simplesmente ser girada até ficar uma lâmina invisível. Preparar a transição entre vistas e manter a silhueta, os contatos e a identificação esquerda/direita. A câmera favorece frente e três quartos sem obrigar o corpo a encarar a lente.

## Expressão é atuação, não só troca de ícone

Usar um sentimento dominante por frase, associado ao que aconteceu: preocupação, suspeita, surpresa, alívio, determinação ou tristeza. Variar personagens, idades, força e cabelo mantendo a linguagem gráfica; não repetir Balaão ou o ladrão em toda história. As referências do pai na cozinha do ladrão, cozinheira V14 e primeiro Jesus são referências artísticas citadas pelo usuário. As versões exatas dessas cenas não estão identificadas nesta skill; não afirmar que foram localizadas ou medidas sem abrir o recurso correspondente.

Sobrancelhas antecipam a boca; mudar a forma dos olhos durante uma piscada. Usar blends de dez a trinta quadros quando couberem no ritmo, recalculando por fps e duração da fala. Manter distância visível entre sobrancelha e olho. Olhar e pálpebras também participam. Suor aparece na aflição, lágrima no choro, brilho no olho quando motivado. Elementos acompanham a face e a luz, não ficam suspensos na tela. Reservar a expressão extrema para o pico.

Faces brancas com cel shading e pequeno recorte de luz devem responder à luz e à orientação. Não fixar uma mancha de sombra no mesmo lado da imagem durante todas as órbitas. Em Jesus e outros barbados, a barba participa da articulação da fala; evitar boca flutuando sobre ela. Cabelo e acessórios formam uma silhueta integrada, sem peças se separando durante a ação.

O módulo incluído `scripts/drawn_primitives.py` fornece a arte frontal de partida; não implementa sozinho expressões completas, sombra dependente da luz, costas, IK, caminhada nem oclusão dinâmica. Esses recursos precisam ser construídos e verificados no episódio. Não apresentar sua importação bem-sucedida como validação da atuação completa.

## Checker de sentido e continuidade

Para cada interação, registrar preparação, mão responsável, objeto, pontos de contato, intervalo de sustentação e consequência. Conferir se o objeto foi introduzido antes de aparecer na mão e se a mudança foi mostrada ou escondida por uma passagem temporal compreensível. Um peixe não aparece do nada; mostrar a captura ou uma transição que estabeleça o resultado. A fundação antecede a casa pronta quando a história está explicando a construção.

Combinar três tipos de revisão:

1. **Rig no mundo:** comprimentos, alcance, direções das juntas, velocidade entre quadros, pé de apoio, alvo de mão e transferência de peso.
2. **Geometria e imagem:** interseções das malhas e mapas de profundidade separados para membros, mãos, cabeça, roupa, ferramenta e apoio, com a câmera real. Sobreposição na imagem não é sempre colisão; contato intencional deve constar no relatório. Medir o que foi realmente testado.
3. **Sentido da ação no render:** preparação legível, contato no momento correto, consequência e reação. Um relatório geométrico sem erros não garante movimento natural ou causalidade.

Durante análise de referências, medir em vez de estimar números de memória: fps, timestamps de cortes, duração de deslocamento e repouso da câmera, trajetória projetada de ombro/cotovelo/mão/pé e duração das fases de contato. Normalizar coordenadas pela imagem ou altura do personagem para comparar escalas. Distinguir movimento da câmera do movimento do ator usando marcos estáticos. Não chamar deslocamento em pixels de distância física ou órbita 3D medida sem calibração. Hipóteses sobre retenção não são dados de audiência.

## Revisão e entrega

Decodificar o MP4 final, conferir contagem, duração, timestamps, áudio e alinhamento das palavras; inspecionar todos os quadros em sequência antes de atribuir uma nota. Dar atenção adicional aos primeiros três segundos, giros, ferramentas, impactos e mudanças de apoio. Informar resolução da inspeção e se foi por pranchas, quadros individuais, reprodução ou escuta. Transcrição não equivale a ouvir o áudio; pranchas não equivalem a assistir continuamente.

Registrar falhas com versão, quadro/tempo, causa provável e correção. Comparar versões por defeitos observados e métricas especificadas. Não transformar “80”, “890” ou “mil” pedidos na conversa em porcentagem calculada sem método. O usuário é o juiz artístico; nunca declarar uma semelhança exata por aprovação em teste técnico.

Entregar MP4 e caminho absoluto, com versão e resumo curto do que mudou. Preservar também fonte, blend, áudio aprovado, alinhamento, efeitos e relatório. Se houver limitação na revisão, explicitá-la. Não apagar versões nem sobrescrever uma saída já entregue com conteúdo diferente sob o mesmo nome.
