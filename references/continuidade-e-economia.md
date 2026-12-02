# Continuidade, economia e geração consciente

Atualização de 02/12/2026. Render local no Mac, um processo por vez. Usar o rig de poses e o desenho em perspectiva já disponíveis; adaptar corpo, figurino, expressão e cenário conforme o episódio. Não reconstruir o estilo em cada vídeo.

1. Roteiro e direção visual separados. Aprovação textual antes da tomada paga. Não repetir autorização já existente nem considerar uma transferência entre agentes como aprovação.
2. Uma tomada planejada ElevenLabs; reaproveitar áudio durante correções visuais. Salvar texto, voz, modelo, parâmetros, áudio, timestamps, ID da requisição e custo que o serviço realmente informou. Em falha incerta, verificar se a chamada foi concluída antes de reenviar. Nenhum retry pago automático.
3. Gerar cenários e animação no Blender local. Reutilizar código e materiais. Não chamar geradores pagos de imagem, vídeo ou SFX por conveniência. Sons pontuais podem ser sintetizados ou reutilizados localmente com permissão de uso.
4. Usar timestamps da síntese para legenda; não pagar outra transcrição sem necessidade. Salvar hash de texto/voz/modelo/parâmetros para reconhecer áudio já existente; cache é prática recomendada, não ferramenta automática incluída.
5. Verificar poses críticas em poucos stills de baixa resolução e interação em trecho curto. Render completo só após resolver os problemas observados; sem lotes de variações especulativas.
6. Retomar frames apenas quando a cena e os parâmetros sejam idênticos. Alteração de cena invalida o trecho afetado. Consultar logs com esperas espaçadas, sem polling contínuo ou segundo render simultâneo.
7. Revisar todos os frames decodificados em pranchas legíveis, ampliar anomalias e contatos. Relatar cobertura real e se houve reprodução/escuta. Não substituir revisão por uma nota inventada.
8. Local não significa consumo total zero: há processamento/energia e uso do agente. Não prometer porcentagem de economia ou saldo não medidos. Trocar o modelo de voz exige considerar a interpretação aprovada; não fazer teste pago de alternativas automaticamente.

## Passagem para Claude

Abrir SKILL.md e as três imagens confirmadas; ler contrato visual e perspectiva-balaao-e-camera.md. Se o ambiente não tem Blender, filesystem ou credenciais fornecidas de forma segura, identificar a dependência concreta. Não fingir renderização. Caminhos `video-projects/...` nas referências são do projeto original e podem não existir em outra máquina; os scripts em `scripts/` e imagens em `assets/` são incluídos e usam caminhos internos relativos.

A base perspective_actor.py é de humano idoso e não inclui coreografia universal, cenário ou interação pronta. No episódio do homem justo, criar diferenciação entre Platão, Glauco, Sócrates, figura simbólica e Jesus preservando a família visual. As autorizações de geração e o orçamento devem vir do usuário/estado transferido, não da mera instalação.
