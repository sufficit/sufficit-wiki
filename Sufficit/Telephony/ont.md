---
title: "Ramal em ONT Nokia ou Alcatel-Lucent"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-12-15
revision_note: "Comportamento conferido em ONTs que se identificam como \"NOKIA ONT\" e \"Alcatel-Lucent ONT\", atrás de CGNAT."
pending:
  - text: "O ajuste é feito pela equipe Sufficit; não há opção para o cliente no painel."
    section: "#solução"
---

# Ramal em ONT Nokia ou Alcatel-Lucent

A ONT é o equipamento da fibra que o provedor de internet instala. Alguns modelos têm porta de telefone e se registram direto no ramal. Os modelos **Nokia** e **Alcatel-Lucent** precisam de um ajuste no ramal para receber chamadas.

## Sintoma

- O ramal aparece registrado, e as chamadas feitas pela ONT funcionam.
- As chamadas para o ramal não tocam.
- Em **Registros SIP**, o aparelho declarado é **NOKIA ONT** ou **Alcatel-Lucent ONT**.

## Causa

A ONT fica atrás do NAT compartilhado do provedor (CGNAT) e só aceita chamadas endereçadas do jeito que ela espera. Os servidores de voz atuais precisam de um ajuste por ramal para manter o caminho aberto e endereçar a chamada corretamente.

## Solução

Existe uma solução, aplicada pela equipe Sufficit no ramal, sem mudar a configuração da ONT. Na instalação de uma ONT desses modelos, peça o ajuste antes de entregar a linha e teste uma chamada **recebida**, não só uma feita.

O procedimento técnico está na habilidade [Ramais: ONT Nokia / Alcatel-Lucent](https://github.com/sufficit/sufficit-ai-skills/blob/main/skills/sufficit/sufficit-telephony-extensions/references/nat-and-video.md#ont-nokia--alcatel-lucent-places-calls-but-does-not-receive), usada pelo suporte e pelos agentes de IA.

## Fluxos relacionados

- [Conectar um aparelho ao ramal](registration.md)
- [Não recebo ou não consigo fazer chamadas](troubleshooting.md)
- [Voltar ao índice de Telefonia](index.md)
