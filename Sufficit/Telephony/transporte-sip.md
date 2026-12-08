---
title: "Transporte da conexão do aparelho: TCP, UDP e WSS"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-12-08
pending:
  - text: "Escolha do transporte de um aparelho configurado automaticamente sem opção no painel; o ajuste é feito pelo suporte."
    section: "#como-trocar-o-transporte"
---

# Transporte da conexão do aparelho: TCP, UDP e WSS

O **transporte** é a forma como o aparelho conversa com o servidor de voz para se registrar e para combinar as chamadas (a *sinalização* SIP). Esta página explica as diferenças entre TCP, UDP e WSS, qual usar em cada caso e o que fazer quando um aparelho não registra ou não toca.

## Disponibilidade

- **TCP**: disponível; é o transporte indicado na tela do ramal e o padrão dos aparelhos configurados automaticamente pela Sufficit.
- **UDP**: disponível; continua aceito para aparelhos e aplicativos configurados à mão.
- **WSS**: disponível; usado pelo softphone do navegador, sem configuração manual.

## O que muda e o que não muda

O transporte vale só para a sinalização (registro, convite da chamada, desligamento). O **áudio** da chamada segue por outro caminho (RTP, *Real-time Transport Protocol*) e não depende da escolha entre TCP e UDP: a qualidade da voz é a mesma.

| | TCP | UDP | WSS |
| --- | --- | --- | --- |
| Onde é usado | Telefones IP e aplicativos (padrão) | Telefones IP e aplicativos configurados à mão | Softphone do navegador |
| Conexão | Fica aberta enquanto o aparelho está registrado | Mensagens avulsas, sem conexão | Conexão segura (TLS) aberta pelo navegador |
| Mensagens grandes | Sem problema | Podem ser divididas em pedaços que alguns roteadores descartam | Sem problema |
| Receber chamadas atrás do roteador (NAT) | Mais confiável: o servidor usa a conexão já aberta | Depende de o roteador manter a porta aberta entre os registros | Mais confiável, como no TCP |
| Interferência do roteador (SIP ALG) | Menos comum | Mais comum | Não se aplica |
| Áudio | RTP comum | RTP comum | Áudio criptografado, próprio do navegador |

**SIP ALG** é um recurso de alguns roteadores que reescreve as mensagens SIP. Quando está ativo, costuma causar falhas de registro ou chamadas sem áudio.

## Qual usar

- **Telefone IP ou aplicativo**: use o transporte mostrado na tela do ramal (TCP), junto com o servidor, a porta e o usuário da mesma tela. Veja [Conectar um aparelho ao ramal](configurar-aparelho.md).
- **Navegador**: o softphone do navegador já usa WSS; não há o que configurar.
- **UDP**: use apenas quando o aparelho não suporta TCP ou quando o suporte indicar, por exemplo em uma rede que derruba conexões TCP.

## Exceções e problemas comuns

| Sintoma | Causa provável | O que fazer |
| --- | --- | --- |
| Registra, mas às vezes não toca | Em UDP, o roteador fechou a porta do aparelho entre um registro e outro | Usar TCP, ou reduzir o intervalo de registro do aparelho |
| Cai o registro com frequência em TCP | A rede ou o roteador encerra conexões TCP paradas | Verificar o roteador; se persistir, o suporte pode passar o aparelho para UDP |
| Não registra em UDP com mensagens longas | Pedaços de mensagem descartados no caminho | Usar TCP |
| Chamada sem áudio ou registro instável | SIP ALG ativo no roteador | Desligar o SIP ALG no roteador |

Durante o reinício do aparelho é normal ele ficar alguns instantes sem registro; as chamadas voltam a chegar assim que ele se registra de novo.

## Como trocar o transporte

- **Aparelho configurado à mão**: altere o campo **Transporte** na configuração do aparelho ou do aplicativo e mantenha a porta mostrada na tela do ramal.
- **Aparelho configurado automaticamente pela Sufficit**: o transporte vem da configuração automática; peça a troca ao suporte. O aparelho aplica a nova configuração ao buscá-la de novo, normalmente após reiniciar.

## Fluxos relacionados

- [Conectar um aparelho ao ramal](configurar-aparelho.md)
- [Servidores de voz](servidores-voz.md)
- [Problemas com chamadas](problemas-com-chamadas.md)
