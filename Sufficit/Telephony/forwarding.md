---
title: "Trocar o número do siga-me"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-12-23
---

# Trocar o número do siga-me

## Objetivo

Mudar o número que recebe as ligações desviadas pelo **siga-me**, por exemplo
quando muda o celular do plantão. No painel, o siga-me aparece como
**Encaminhamentos de Chamada**.

O siga-me não é uma opção do ramal: é uma etapa do caminho da ligação. Veja
[Ramal, caixa postal e siga-me](extensions.md).

## Disponibilidade

Disponível no painel, em **Telefonia › Ramais & Chamadas › Encaminhamentos de Chamada**.

## Pré-requisitos

- Selecionar a empresa correta no painel.
- Ter permissão para alterar o plano de discagem da empresa. Sem ela, a alteração
  não é salva. Peça a mudança a quem administra a telefonia ou ao suporte.
- Saber o número novo com DDD.

## Passos

1. Abra **Encaminhamentos de Chamada** e encontre a regra. A coluna **Destino**
   mostra o número atual.
2. Clique em **Editar encaminhamento**.
3. Em **Tipo de destino**, mantenha **Número externo** para um celular ou telefone fixo.
4. Em **Número de telefone**, digite o número novo com DDD. Se o campo **DDD**
   aparecer, preencha o código de área.
5. Não mude **CallerID de saída** nem o tempo de toque, a menos que queira alterá-los.
6. Clique em **Salvar**. O painel mostra "Encaminhamento salvo com sucesso."
7. Confira o número novo na coluna **Destino**.

## Testar

Ligue de outro telefone para o número da empresa, em um momento em que o siga-me
esteja valendo, e confirme onde tocou e se os dois lados se ouviram.

- Se o siga-me só vale fora do expediente, teste fora do expediente.
- Ligar direto para o celular novo não testa o siga-me.
- O botão **Diagnosticar encaminhamento** confere a configuração, mas não
  confirma uma ligação real.

## Regras

- A mesma regra pode ser usada por mais de um número da empresa. A troca vale para
  todos os caminhos que usam essa regra.
- Criar uma regra nova não desvia ligações sozinha: o caminho da ligação precisa
  apontar para ela. Veja [Fluxo de atendimento](routing.md). Para trocar o destino
  de um número de entrada, fale com o suporte.
- **CallerID de saída** define o número exibido para quem recebe a ligação
  desviada. Veja [Identificação de chamadas de saída](Outbound/identification.md).

## Exceções

| O que aparece | O que fazer |
| --- | --- |
| "Nenhum encaminhamento cadastrado" | Confira a empresa selecionada. Se estiver certa, ela não tem siga-me; fale com o suporte. |
| "Número não reconhecido" | Digite o número completo, com DDD. |
| "Não foi possível confirmar o salvamento" | Volte à lista e confira o **Destino** antes de tentar de novo. Se não mudou, sua conta pode não ter a permissão. |
| O número está certo, mas a ligação não chega | Informe ao suporte o número discado, o dia e a hora, e o que ouviu. |

## Exemplo fictício

A "Clínica Exemplo" desvia as ligações da noite para o celular do plantão. O
plantão mudou de `(21) 98765-4321` para `(21) 91234-5678`. A gerente edita a
regra "Plantão", troca o número e, às 20h, liga de outro telefone para a clínica
para confirmar que tocou no celular novo.

## Fluxos relacionados

- [Ramal, caixa postal e siga-me](extensions.md)
- [Fluxo de atendimento: horários, feriados e URA](routing.md)
- [Não recebo ou não consigo fazer chamadas](troubleshooting.md)
- [Voltar ao índice de Telefonia](index.md)
