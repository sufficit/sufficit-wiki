---
title: "Tronco individual"
namespace: Sufficit.Telephony.Outbound
area: Telefonia
revised: 2026-10-30
redirect_from:
  - /Sufficit/Telephony/Outbound/tronco-individual.html
  - /Sufficit/Telephony/tronco-individual.html
---

# Tronco individual

O tronco individual é o serviço de saída mais simples da telefonia Sufficit. Ele permite que a empresa faça ligações para números externos por um canal, com identificação de chamada e um limite de ligações por período.

## Disponibilidade e pré-requisitos

Disponível na telefonia Sufficit para empresas que contrataram o tronco individual. A empresa pode ter apenas um tronco individual ativo.

O tronco individual não pode ser combinado com os troncos flexíveis (Flex ou Flex+). A empresa precisa escolher entre eles.

## Regras

| Regra | Valor |
| --- | --- |
| Canais | 1 ligação externa por vez |
| Duração das ligações | Sem limite de minutos |
| Ligações externas | 30 por dia, contadas como 90 a cada 3 dias (72 horas) |
| Destinos | Qualquer número válido |
| Identificação de chamada | Sempre ativa: o destino vê o número da empresa |

### Por que a conta é feita em 3 dias

O limite é de 30 chamadas por dia, mas a contagem soma as últimas 72 horas. Assim a empresa tem flexibilidade: pode fazer mais de 30 ligações num dia movimentado, desde que o total dos últimos 3 dias não passe de 90. O que entra na contagem e como a janela anda estão em [Como funciona a janela de 72 horas](limits.md#como-funciona-a-janela-de-72-horas).

## Exceções

- Ao atingir o limite, novas ligações externas não saem pelo tronco individual até que chamadas antigas deixem a janela de 72 horas. A ligação pode seguir por outro serviço de saída contratado e compatível, como um plano ilimitado ou o tarifado, quando houver rota habilitada para ele (veja [Ao atingir um limite](limits.md#ao-atingir-um-limite)). Flexível e Flexível+ não convivem com o tronco individual.
- Uma segunda ligação externa simultânea não sai pelo tronco individual, porque ele tem um único canal.
- Falhas temporárias nos sistemas internos de cobrança ou contagem não bloqueiam ligações autorizadas pelo serviço contratado.

## Exemplo ilustrativo

Uma empresa fictícia faz 20 ligações na segunda-feira e 20 na terça. Na quarta, tem um dia de muitas ligações e consegue fazer até 50, porque o total dos 3 dias chega a 90. Na quinta, a capacidade começa a voltar à medida que cada tentativa de segunda completa 72 horas; não há liberação de toda a franquia à meia-noite.

## Páginas relacionadas

- [Limites dos planos de saída](limits.md)
- [Saída de chamadas](index.md)
- [Telefonia](../index.md)
- [Wiki Sufficit](../../../README.md)
