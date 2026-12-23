---
title: "Transporte da conexão do aparelho: TCP, UDP e WSS"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-12-23
revision_note: "Revisão dos transportes usados no registro do ramal."
pending:
  - text: "Escolha do transporte de um aparelho configurado automaticamente sem opção no painel; o ajuste é feito pelo suporte."
    section: "#como-trocar-o-transporte"
redirect_from:
  - /Sufficit/Telephony/transporte-sip.html
---

# Transporte da conexão do aparelho: TCP, UDP e WSS

O **transporte** é a forma como o aparelho conversa com o servidor de voz para se registrar e para combinar as chamadas (a *sinalização* SIP). Esta página explica as diferenças entre TCP, UDP e WSS, qual usar em cada caso e o que fazer quando um aparelho não registra ou não toca.

## Disponibilidade

- **TCP** é o transporte recomendado para telefones IP e o padrão do provisionamento automático da Sufficit.
- **UDP** está disponível para aparelhos e aplicativos configurados manualmente.
- **TLS** é o TCP com a sinalização criptografada, na porta `26500`. Use quando o roteador interfere nas chamadas; veja o passo a passo do [MicroSIP](Softphone/microsip.md#ligação-muda-usar-tls).
- **WSS** (WebSocket seguro) está disponível no softphone do navegador e em clientes SIP compatíveis.

## O que muda e o que não muda

O transporte vale só para a sinalização (registro, convite da chamada, desligamento). O **áudio** da chamada segue por outro caminho (RTP, *Real-time Transport Protocol*) e não depende da escolha entre TCP e UDP: a qualidade da voz é a mesma.

| | TCP | UDP | WSS |
| --- | --- | --- | --- |
| Onde é usado | Telefones IP e aplicativos (padrão) | Telefones IP e aplicativos configurados à mão | Softphone do navegador e clientes SIP compatíveis |
| Conexão | Fica aberta enquanto o aparelho está registrado | Mensagens avulsas, sem conexão | WebSocket protegido por TLS |
| Mensagens grandes | Sem problema | Podem ser divididas em pedaços que alguns roteadores descartam | Sem problema |
| Receber chamadas atrás do roteador (NAT) | Mais confiável: o servidor usa a conexão já aberta | Depende de o roteador manter a porta aberta entre os registros | Mais confiável, como no TCP |
| Interferência do roteador (SIP ALG) | Menos comum | Mais comum | Não se aplica |
| Áudio | RTP comum | RTP comum | Áudio criptografado, próprio do navegador |

**SIP ALG** é um recurso de alguns roteadores que reescreve as mensagens SIP. Quando está ativo, costuma causar falhas de registro ou chamadas sem áudio.

## Qual usar

- Prefira **TCP** para telefones IP e aplicativos com perfil PJSIP. Veja os [dados de registro do ramal](registration.md#telefone-ip-ou-outro-aplicativo-dados-digitados).
- Use **UDP** se o aparelho não aceitar TCP ou se o suporte recomendar a troca.
- O Sufficit Phone no Chrome usa **WSS** automaticamente. Em outros clientes SIP compatíveis, siga as instruções para [registrar o ramal por WSS](wss.md).

## Exceções e problemas comuns

| Sintoma | Causa provável | O que fazer |
| --- | --- | --- |
| Registra, mas às vezes não toca | Em UDP, o roteador fechou a porta do aparelho entre um registro e outro | Usar TCP, ou reduzir o intervalo de registro do aparelho |
| Cai o registro com frequência em TCP | A rede ou o roteador encerra conexões TCP paradas | Verificar o roteador; se persistir, o suporte pode passar o aparelho para UDP |
| Não registra em UDP com mensagens longas | Pedaços de mensagem descartados no caminho | Usar TCP |
| Registra, mas a ligação é recusada com "Bad Request" | Aplicativo no modo misto UDP+TCP, que troca de transporte no meio da chamada | Escolher só TCP. Veja o [MicroSIP](Softphone/microsip.md#se-algo-der-errado) |
| Chamada sem áudio ou registro instável | SIP ALG ativo no roteador | Desligar o SIP ALG no roteador. Se não for possível, usar TLS |

Durante o reinício do aparelho é normal ele ficar alguns instantes sem registro; as chamadas voltam a chegar assim que ele se registra de novo.

## Como trocar o transporte

- Ao alternar entre **TCP e UDP** na configuração manual, mantenha a porta do perfil PJSIP. Para usar **WSS**, troque também a porta (`443`), o domínio (sem porta) e o usuário (com `wss-`). Veja [Registrar o ramal por WSS](wss.md).
- Para aparelhos configurados automaticamente pela Sufficit, peça a troca ao suporte. O aparelho aplica a nova configuração na próxima busca, normalmente após reiniciar.

## Fluxos relacionados

- [Conectar um aparelho ao ramal](registration.md)
- [Servidores de voz](servers.md)
- [Problemas com chamadas](troubleshooting.md)
