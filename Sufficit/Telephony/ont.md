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

No ramal registrado na ONT, a equipe Sufficit liga o **CGNAT** em **Detalhes do ramal → Rede e NAT**. O CGNAT já inclui os dois ajustes que a ONT precisa:

| Ajuste | Efeito |
| --- | --- |
| **Qualify** a cada 25 segundos | O servidor consulta o aparelho e mantém aberto o caminho pelo CGNAT. |
| **Manter o endereço do aparelho nas chamadas recebidas** | A chamada sai endereçada ao endereço interno da ONT, que passa a aceitá-la. |

Os dois ajustes também podem ser ligados separadamente, sem o restante do CGNAT: o **Qualify** em **Detalhes do ramal** e **Manter o endereço do aparelho nas chamadas recebidas** em **Detalhes do ramal → Variáveis do ramal**. Pela API de ramais, um usuário com perfil de gestor grava o *qualify* pela atualização do ramal e a segunda opção pela propriedade `pjsip.restore_orig_contact_host` com valor `yes`.

### Quando o ajuste passa a valer

- **ONT ainda não registrada:** vale desde o primeiro registro.
- **ONT já registrada:** o ajuste só vale para um registro **novo**. A renovação automática mantém o registro antigo, sem o ajuste, e reiniciar a ONT nem sempre resolve, porque ela pode voltar pelo mesmo endereço e o servidor tratar como renovação. Depois de ligar o CGNAT, a equipe Sufficit descarta o registro atual no servidor de voz. No registro seguinte, a ONT passa a receber chamadas.
- Entre o descarte e o novo registro, a ONT não recebe chamadas. Ela registra de novo sozinha, em até uma hora.

Não é preciso mudar a configuração da ONT.

## Na instalação de uma ONT

1. Configure a porta de telefone da ONT com os [dados de registro do ramal](registration.md#onde-ficam-os-dados-de-conexão).
2. Confira em **Registros SIP** o aparelho declarado. Se for **NOKIA ONT** ou **Alcatel-Lucent ONT**, peça o ajuste desta página antes de entregar a linha. Como a ONT já está registrada, o ajuste só vale depois que a equipe Sufficit descartar o registro atual (veja [Quando o ajuste passa a valer](#quando-o-ajuste-passa-a-valer)).
3. Teste uma chamada **recebida**, não só uma feita: ligue para o ramal e confira que o telefone toca. Para o áudio, use o [teste de eco com `*43`](echo.md).

## Exceções

- **Continua sem tocar depois do ajuste.** Confira se o registro foi descartado depois da mudança e se a ONT já registrou de novo (horário em **Registros SIP**). Uma simples renovação do registro antigo não aplica o ajuste. Se tocar e terminar logo, informe ao suporte o horário da tentativa.
- **Vários registros do mesmo aparelho.** A cada renovação a ONT pode sair do CGNAT por uma porta diferente, e o registro antigo some sozinho. Durante essa troca, uma chamada pode chegar só ao registro antigo e não tocar.
- **Outros modelos de ONT.** Esta página vale para Nokia e Alcatel-Lucent. Outros modelos podem ter outra limitação; veja [Não recebo ou não consigo fazer chamadas](troubleshooting.md).

## Exemplo fictício

Uma ONT Alcatel-Lucent é instalada para o ramal 6001 de um cliente fictício. Ela registra, e a primeira ligação feita por ela funciona. Ninguém consegue ligar para o 6001. O suporte confere **Alcatel-Lucent ONT** em **Registros SIP**, liga o **CGNAT** do ramal e descarta o registro atual. A ONT registra de novo, e a ligação para o 6001 toca e é atendida.

## Fluxos relacionados

- [Conectar um aparelho ao ramal](registration.md)
- [Transporte da conexão do aparelho: TCP, UDP e WSS](transport.md)
- [Não recebo ou não consigo fazer chamadas](troubleshooting.md)
- [Servidores de voz](servers.md)
- [Voltar ao índice de Telefonia](index.md)
