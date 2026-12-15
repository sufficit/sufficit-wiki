---
title: "Ramal em ONT Nokia ou Alcatel-Lucent"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-12-15
revision_note: "Comportamento conferido em ONTs que se identificam como \"NOKIA ONT\" e \"Alcatel-Lucent ONT\", atrás de CGNAT, registradas em UDP."
pending:
  - text: "O ajuste do ONT é feito pela equipe Sufficit; não há opção para o cliente no painel."
    section: "#como-ajustar"
---

# Ramal em ONT Nokia ou Alcatel-Lucent

A ONT é o equipamento da fibra que o provedor de internet instala na casa ou na empresa. Alguns modelos têm porta de telefone e se registram direto no ramal. Esta página explica a configuração **obrigatória** para os modelos Nokia e Alcatel-Lucent, sem a qual o ramal faz chamadas mas não recebe.

## Objetivo

Fazer um ramal registrado numa ONT Nokia ou Alcatel-Lucent receber chamadas.

## Disponibilidade

- Disponível em todos os servidores de voz.
- Vale para ONTs que aparecem no painel com o aparelho declarado **NOKIA ONT** ou **Alcatel-Lucent ONT**. A Nokia comprou a Alcatel-Lucent; os dois nomes usam o mesmo firmware de voz.
- O ajuste é feito pela equipe Sufficit (veja [Como ajustar](#como-ajustar)).

## Sintoma

- O ramal aparece registrado em **Registros SIP**, e as chamadas feitas pela ONT funcionam.
- As chamadas para o ramal não tocam e terminam como não atendidas.
- Na mesma rede, outro aparelho do mesmo ramal (um aplicativo, por exemplo) recebe normalmente.

## Por que acontece

São dois motivos, e os dois precisam do ajuste:

1. **CGNAT do provedor.** A ONT fica atrás de um NAT compartilhado do provedor (*Carrier-Grade NAT*, CGNAT). Esse NAT fecha em poucos minutos o caminho de volta até a ONT quando não passa nada por ele, e a ONT não manda sinal para mantê-lo aberto. A partir daí, a chamada para o ramal não chega à ONT.
2. **Endereço da chamada.** Quando o servidor manda a chamada para a ONT, ele escreve no pedido o endereço público visto do lado de fora. A ONT só aceita pedidos endereçados ao endereço interno dela e recusa os outros com o código **480 (Temporarily Unavailable)**, inclusive a verificação de presença do aparelho.

Os servidores antigos tratavam os dois pontos por padrão. Na migração dos ramais para os servidores atuais, esses dois ajustes passaram a ser feitos por ramal.

## Como ajustar

No ramal registrado na ONT, a equipe Sufficit liga duas opções:

| Onde | Opção | Efeito |
| --- | --- | --- |
| Detalhes do ramal | **Qualify** ligado | O servidor consulta o aparelho a cada 30 segundos e mantém aberto o caminho pelo CGNAT. |
| Detalhes do ramal → **Variáveis do ramal** | **Manter o endereço do aparelho nas chamadas recebidas** ligado | A chamada sai endereçada ao endereço interno da ONT, que passa a aceitá-la. |

As duas opções também podem ser gravadas pela API de ramais, por um usuário com perfil de gestor: o *qualify* pela atualização do ramal e a segunda opção pela propriedade `pjsip.restore_orig_contact_host` com valor `yes`.

As opções valem a partir do próximo registro da ONT, normalmente em poucos minutos. Não é preciso reiniciar a ONT nem mudar a configuração dela.

## Na instalação de uma ONT

1. Configure a porta de telefone da ONT com os [dados de registro do ramal](registration.md#onde-ficam-os-dados-de-conexão).
2. Confira em **Registros SIP** o aparelho declarado. Se for **NOKIA ONT** ou **Alcatel-Lucent ONT**, peça o ajuste desta página antes de entregar a linha.
3. Teste uma chamada **recebida**, não só uma feita: ligue para o ramal e confira que o telefone toca. Para o áudio, use o [teste de eco com `*43`](echo.md).

## Exceções

- **Continua sem tocar depois do ajuste.** Confira se a ONT renovou o registro depois da mudança (horário de atualização em **Registros SIP**). Se tocar e terminar logo, informe ao suporte o horário da tentativa.
- **Vários registros do mesmo aparelho.** A cada renovação a ONT pode sair do CGNAT por uma porta diferente, e o registro antigo some sozinho. Durante essa troca, uma chamada pode chegar só ao registro antigo e não tocar.
- **Outros modelos de ONT.** Esta página vale para Nokia e Alcatel-Lucent. Outros modelos podem ter outra limitação; veja [Não recebo ou não consigo fazer chamadas](troubleshooting.md).

## Exemplo fictício

Uma ONT Alcatel-Lucent é instalada para o ramal 6001 de um cliente fictício. Ela registra, e a primeira ligação feita por ela funciona. Ninguém consegue ligar para o 6001. O suporte confere **Alcatel-Lucent ONT** em **Registros SIP**, liga o **Qualify** e **Manter o endereço do aparelho nas chamadas recebidas**. Alguns minutos depois a ONT renova o registro, e a ligação para o 6001 toca e é atendida.

## Fluxos relacionados

- [Conectar um aparelho ao ramal](registration.md)
- [Transporte da conexão do aparelho: TCP, UDP e WSS](transport.md)
- [Não recebo ou não consigo fazer chamadas](troubleshooting.md)
- [Servidores de voz](servers.md)
- [Voltar ao índice de Telefonia](index.md)
