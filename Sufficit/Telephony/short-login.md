---
title: "Aparelhos que exigem login curto"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-12-15
revision_note: "TIP 120 passa a ter modelo próprio, que ativa o login curto ao salvar."
---

# Aparelhos que exigem login curto

O usuário padrão de um ramal é o ID do ramal, com 32 caracteres. Alguns aparelhos não registram com um usuário desse tamanho. Para eles existe o **login curto**: um segundo usuário do mesmo ramal, com **10 dígitos** e a **mesma senha**.

## Aparelhos conhecidos

| Aparelho | Observação |
| --- | --- |
| Cisco SEP | Aceita no máximo 31 caracteres. |
| Intelbras ATA 200 | Aceita no máximo 31 caracteres. |
| Intelbras TIP 120 | Recebe a configuração, mas não registra com o ID. Cadastre com o modelo **Intelbras TIP120**: o login curto é ativado ao salvar e o transporte já é UDP. |
| Outro aparelho com campo de usuário menor que 32 caracteres | Mesmo tratamento. |

## Sintoma

- O aparelho recebe a configuração, mas o ramal não aparece registrado.
- Ou o aparelho corta o usuário ao salvar.

## Solução

1. Quem administra os ramais ativa o **Login curto** no ramal.
2. Em telefone provisionado pelo MAC, escolha **Usuário SIP: Login curto** no cadastro do aparelho. O TIP 120 dispensa os passos 1 e 2: basta cadastrá-lo com o modelo **Intelbras TIP120**.
3. Em configuração manual, use o login curto nos campos de usuário e de autenticação, com a mesma senha.
4. Reinicie o aparelho e confira se o ramal registrou.

Ao desativar o login curto, os aparelhos que o usam perdem o registro.

O procedimento técnico está na habilidade [Provisionamento: aparelhos que exigem login curto](https://github.com/sufficit/sufficit-ai-skills/blob/main/skills/sufficit/sufficit-provisioning/references/device-provisioning.md#devices-that-need-the-short-login-10-digits), usada pelo suporte e pelos agentes de IA.

## Fluxos relacionados

- [Conectar um aparelho ao ramal](registration.md)
- [Não recebo ou não consigo fazer chamadas](troubleshooting.md)
- [Voltar ao índice de Telefonia](index.md)
