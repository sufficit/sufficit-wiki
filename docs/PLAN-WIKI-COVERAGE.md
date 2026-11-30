# Plano: cobertura da wiki pelo que os clientes perguntam

Criado em 30/11/2026. Objetivo: escrever primeiro as páginas que respondem às
perguntas mais frequentes do suporte e que o cliente pode resolver sozinho,
usando como fonte o comportamento verificado no produto.

## Evidência

Amostra aleatória de 300 conversas recebidas pelo suporte da Sufficit nos
últimos 90 dias, classificadas por intenção principal. A análise foi feita
localmente; nenhum conteúdo de conversa foi copiado para este repositório.
Percentuais sobre as conversas com conteúdo (83% da amostra):

| Intenção | % | Página hoje | Autoatendimento |
| --- | ---: | --- | --- |
| Boleto, pagamento, fatura, nota fiscal, vencimento | 17,7 | Financeiro (30/11) | sim (segunda via, Pix, em aberto); parcial em divergência |
| Configurar aparelho, softphone ou aplicativo | 13,7 | Conectar um aparelho (30/11) | parcial |
| Fila, URA, horário, feriado, mensagens | 12,0 | Fluxo de atendimento (30/11) | parcial |
| Não recebe chamadas | 10,4 | Problemas com chamadas (30/11) | checklist antes do suporte |
| Não consegue ligar / não completa | 7,6 | Problemas com chamadas (30/11) | checklist antes do suporte |
| Cancelamento | 3,2 | nenhuma | não (equipe) |
| Comercial: preços e planos | 3,2 | limites dos planos | parcial |
| WhatsApp: conectar, QR code, desconexão | 3,2 | Conectar e reconectar número (30/11) | parcial |
| Criar ou alterar ramal | 2,8 | nenhuma | parcial |
| Qualidade de áudio / chamada cai | 2,8 | servidores de voz | checklist |
| Recarga e saldo | 2,8 | Saldo para chamadas (30/11) | sim |
| Bina / número exibido | 2,4 | Identificação de chamadas (30/11) | explicar |
| Portabilidade | 2,0 | nenhuma | não (equipe) |
| Bloqueio por pagamento | 2,0 | nenhuma | parcial |
| Acesso ao painel / login | 1,6 | Acesso ao painel (30/11) | sim |
| Caixa postal, relatórios, 0800, número novo, gravação | ≤ 1,2 cada | existem (exceto relatórios) | — |

Hermes e agentes de IA não apareceram como intenção principal de clientes.
Pedido recorrente dentro de "URA": desligar a URA por um período para receber
uma ligação de verificação (por exemplo, a do WhatsApp).

## Checkpoints

Cada página segue o `AGENTS.md`: regra conferida no produto antes de publicar,
disponibilidade declarada, exemplo fictício, cabeçalho completo e entrada no
índice do domínio. Fontes técnicas indicadas para conferência.

1. FEITO 30/11/2026 — `Sufficit/Finance/` (novo domínio) — boletos e segunda via,
   formas de pagamento, vencimento e dia preferencial, notas fiscais.
   Fontes: skills `sufficit-api` (`bank-slips`, `customer-due-day`, `credits`)
   e `sufficit-fiscal-invoices`.
2. BLOQUEADO ATÉ A ATIVAÇÃO DAS RÉGUAS DE BLOQUEIO — Bloqueio e liberação por pagamento: o que acontece com o serviço
   em atraso e quando volta. Conferir a regra no produto antes de escrever (a
   telefonia não interrompe chamadas por falha de cobrança; confirmar o que
   existe de suspensão).
   Conferido: hoje nenhum bloqueio é automático por atraso (só avisos à equipe;
   réguas de bloqueio em rascunho); a saída por plano com validade para cerca
   de três dias após o fim da validade; números de entrada só param por decisão
   da gestão. O rascunho existe fora do repositório e não foi publicado: expor a
   política de cobrança e bloqueio é decisão do responsável.
   Decisão do responsável (30/11/2026): haverá bloqueio por atraso em breve,
   depois da migração do sistema. A mensagem de cobrança que pede para "evitar
   o bloqueio" fica como está. Publicar a página quando as réguas de bloqueio
   forem ativadas, com os prazos e a liberação reais, e então incluir o link da
   página na mensagem de cobrança.
3. FEITO 30/11/2026 — `Sufficit/Telephony/` configurar aparelho, softphone e
   aplicativo: endereço, transporte, senha do ramal, extensão do Chrome,
   Sufficit Phone, telefones IP. Fontes: skill
   `sufficit-telephony-extensions` (`registration`, `device-provisioning`,
   `customer-onboarding`, `nat-and-video`).
4. FEITO 30/11/2026 — Fluxo de atendimento: horário de expediente, feriados (nacional,
   estadual, da empresa), URA e mensagens, incluindo como desviar a URA por um
   período. Fonte: skill `sufficit-telephony-dialplan`.
5. FEITO 30/11/2026 — Checklists "Não recebo chamadas" e "Não consigo ligar": o que
   conferir (presença, aparelho registrado, limites e saldo, formato de
   discagem) e o que informar ao suporte. Ligam as páginas existentes.
6. FEITO 30/11/2026 — Recarga e saldo do tronco tarifado pela visão do cliente, e
   alertas de saldo baixo. Fonte: `sufficit-api` (`telephony-credit`,
   `low-balance-alerts`).
7. FEITO 30/11/2026 — Bina e nome exibido nas ligações de saída. Conferir a
   preferência de identificação por empresa no produto.
8. FEITO 30/11/2026 — Acesso ao painel: login, recuperação de senha, usuários da
   empresa.
9. FEITO 30/11/2026 — Relatórios de ligações. Fonte: skill
   `sufficit-telephony-reports`.
10. FEITO 30/11/2026 — WhatsApp: conectar e reconectar o número (QR code, código de
    pareamento, aparelhos conectados).
11. DECISÃO DO RESPONSÁVEL — Cancelamento e preços/planos: política comercial
    pública. Não escrever sem decisão explícita sobre o que pode ser publicado.

Ao concluir um checkpoint, atualizar a tabela de evidência (coluna "Página
hoje") e o README. Repetir a amostra em 90 dias para medir o efeito.
