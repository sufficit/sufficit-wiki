---
title: "Registrar o ramal por WSS (WebRTC): servidor, porta, domínio e usuário"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-12-22
revision_note: "Endereço, porta e caminho do WebSocket conferidos no servidor de voz."
---

# Registrar o ramal por WSS (WebRTC): servidor, porta, domínio e usuário

Use esta página quando o ramal for configurado em um sistema próprio, CRM, site ou aplicativo que usa **WSS** (WebSocket seguro), também chamado de **WebRTC** ou **SIP sobre WebSocket**.

**Como reconhecer:** a tela tem o transporte **WSS**, a porta **443**, o campo **Caminho WS** ou um usuário que começa com `wss-`. Basta um desses sinais para usar os dados desta página.

Os dados de WSS são diferentes dos de TCP e UDP. **Não use a porta `26498` em nenhum campo**, nem no Domínio: ela é só para [telefone IP e aplicativos em TCP ou UDP](registration.md#telefone-ip-ou-outro-aplicativo-dados-digitados), como o [MicroSIP](Softphone/microsip.md), que não usa WSS.

O [Sufficit Phone no Chrome](registration.md#sufficit-phone-no-chrome-recomendado) já faz essa configuração sozinho.

## O que preencher em cada campo

| Campo | O que colocar |
| --- | --- |
| **Servidor SIP** | `voip.sufficit.com.br` |
| **Porta** | `443` |
| **Domínio** (Domain, Realm ou Host SIP) | `voip.sufficit.com.br`, **sem porta**. Se a tela disser que o campo vazio usa o servidor, pode deixar em branco. |
| **Transporte** | `WSS` |
| **Caminho WS** (Path) | `/ws` |
| **URL do WebSocket**, se a tela pedir o endereço completo | `wss://voip.sufficit.com.br/ws` |
| **Usuário** e **login de autenticação** | `wss-` seguido do ID do ramal sem hífens. |
| **Senha** | A senha do ramal, a mesma do perfil PJSIP. |
| **URI SIP**, se a tela pedir | `sip:` + usuário WSS + `@voip.sufficit.com.br` |

## Como montar o usuário

1. Copie o **ID do ramal**. Veja [onde ficam os dados de conexão](registration.md#onde-ficam-os-dados-de-conexão).
2. Retire os hífens do ID. Restam 32 letras e números.
3. Coloque `wss-` na frente. Esse é o único hífen do usuário.

Exemplo fictício: o ID `12345678-1234-4abc-8def-1234567890ab` vira `wss-1234567812344abc8def1234567890ab`. O número curto, como `6001`, não serve como usuário.

**Se a tela tiver dois campos de usuário**, um comum e outro para WSS ou WebRTC, coloque o ID sem hífens no comum e o usuário com `wss-` no de WSS.

## Se algo der errado

| O que acontece | Causa provável | O que fazer |
| --- | --- | --- |
| Não conecta ao servidor | Porta `26498` no lugar da `443`, ou endereço sem WSS | Use a porta `443` e o caminho `/ws`. |
| **Senha incorreta** ou registro recusado | Usuário sem o prefixo `wss-`, com os hífens do ID ou com o número curto | Monte o usuário de novo, como mostrado acima, e confira a senha. |
| Conecta, mas não registra | Domínio com porta ou com outro endereço | Use `voip.sufficit.com.br`, sem porta. |
| Registra, mas fica sem áudio | O sistema não usa áudio WebRTC, ou o navegador está sem permissão de microfone | Libere o microfone e confirme com o fornecedor do sistema que ele usa WebRTC. |

Depois de registrar, ligue para [`*43`](echo.md) e confirme que você ouve a própria voz.

## Fluxos relacionados

- [Conectar um aparelho ao ramal](registration.md)
- [Transporte da conexão do aparelho: TCP, UDP e WSS](transport.md)
- [Configurar o ramal no MicroSIP](Softphone/microsip.md) — TCP, não WSS.
- [Voltar ao índice de Telefonia](index.md)
