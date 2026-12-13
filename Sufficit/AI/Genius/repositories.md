---
title: Genius | Repositórios compartilhados entre conversas
namespace: Sufficit.AI.Genius
area: Sufficit AI
revised: 2026-12-07
redirect_from:
  - /Sufficit/AI/Genius/repositorios.html
---

# Genius — Repositórios compartilhados entre conversas

Quando o agente trabalha com código, cada repositório Git fica em um **workspace**: uma pasta persistente que as conversas do mesmo dispositivo ou do mesmo agente na nuvem enxergam. Assim, uma conversa encontra o repositório que outra conversa já baixou, e uma compilação que depende de vários repositórios tem todos eles à mão.

**Disponibilidade:** Genius 0.204.0 ou mais recente. Em versões anteriores, cada pedido de clone cria um workspace novo e a conversa usa um workspace por vez.

- [Como o agente obtém um repositório](#como-o-agente-obtém-um-repositório)
- [Vários repositórios na mesma conversa](#vários-repositórios-na-mesma-conversa)
- [Caminho fixo para compilar](#caminho-fixo-para-compilar)
- [Git no Android](#git-no-android)
- [Resolver problemas](#resolver-problemas)

## Como o agente obtém um repositório

Peça ao agente o repositório pelo endereço, por exemplo: “Clone o repositório `https://github.com/exemplo/biblioteca` e compile o projeto.”

- Se algum workspace já tiver esse repositório, o agente **reaproveita** a cópia existente. Ele só busca as novidades do servidor e não troca de branch nem descarta alterações, porque outra conversa pode estar trabalhando nela. O resultado informa a branch atual e se há alterações pendentes.
- Se ninguém tiver o repositório, o agente o clona uma vez, com histórico e branches.
- Para trabalhar em outra branch sem afetar a cópia compartilhada, peça uma **cópia separada** (“faça uma cópia só para esta conversa”). Ela é criada a partir da cópia local e continua ligada ao servidor original.

O mesmo repositório é reconhecido em qualquer forma de endereço, como `https://github.com/exemplo/biblioteca.git` e `git@github.com:exemplo/biblioteca`.

Repositórios privados do GitHub usam a conta conectada em **Configurações → Catálogo → Integrações → GitHub**. A credencial fica no serviço do Genius e não aparece nos comandos.

Um `git clone` digitado no terminal continua funcionando, mas essa cópia não vira um workspace: as outras conversas não a encontram e repositórios privados não recebem a autorização da integração. O Genius mostra um aviso nesse caso.

## Vários repositórios na mesma conversa

Cada conversa tem um workspace **principal** e pode **anexar** outros, por exemplo o produto como principal e uma biblioteca compartilhada como anexo.

1. Peça ao agente para anexar o repositório: “Anexe também o repositório da biblioteca, só para leitura.”
2. Na conversa, abra a aba **Workspace**. O principal aparece como **Workspace ativo** e cada anexo como **Também: nome**. Os anexos somente leitura mostram **(somente leitura)**.
3. Para tirar um anexo, use o **X** ao lado dele. Os arquivos continuam no workspace e outras conversas não são afetadas.

| Modo do anexo | Efeito |
| --- | --- |
| Escrita (padrão) | O agente pode alterar e registrar mudanças nesse workspace. |
| Somente leitura | O agente compila e lê, mas as ferramentas de workspace recusam alterações. Comandos de terminal não são bloqueados por esse modo. |

Remover o workspace principal da conversa também remove os anexos dela. Trocar o principal mantém os anexos.

## Caminho fixo para compilar

Além da pasta do workspace, o Genius mantém um caminho fixo para cada repositório compartilhado, no formato `repos/<servidor>/<dono>/<repositório>` dentro da pasta de dados do Genius. Projetos que fazem referência a repositórios vizinhos, como `../biblioteca`, funcionam por esse caminho. Os comandos de terminal sem pasta definida rodam na pasta do workspace principal da conversa.

No Windows, o caminho fixo depende da permissão para criar links simbólicos; sem ela, use a pasta do workspace informada pelo agente.

## Git no Android

No celular e no tablet, o Git vem do aplicativo complementar **Sufficit AI Genius Git**, publicado pela Sufficit. Ele não tem tela própria: aparece apenas nas configurações de aplicativos do Android e serve para o Genius executar o Git.

1. Peça ao agente para clonar um repositório. Se o Git não estiver disponível, ele orienta a instalação do **Sufficit AI Genius Git**.
2. Autorize a instalação. Se o Android pedir, permita que o Genius instale aplicativos e peça a instalação novamente.
3. Confirme em **Instalar**. Se o Google Play Protect pedir uma verificação, escolha **Verificar app** e depois **Instalar**.
4. Peça o clone de novo. O Genius passa a usar o Git sem precisar ser reiniciado, inclusive depois de atualizações do Sufficit AI Genius Git.

O Genius só usa o Sufficit AI Genius Git quando ele tem a mesma assinatura digital do Genius. O complemento está disponível para aparelhos ARM de 64 bits. A edição do Genius distribuída pela Google Play não instala aplicativos externos; nela, use uma [conversa na nuvem](devices.md) para clonar repositórios.

Os comandos `gh` e `rad` continuam rodando no executor na nuvem. Veja [GitHub CLI e Radicle](toolchain.md).

## Resolver problemas

| Sintoma | O que fazer |
| --- | --- |
| O agente diz que o Git não está instalado no Android. | Instale o **Sufficit AI Genius Git** como descrito em [Git no Android](#git-no-android) e repita o pedido. |
| O repositório foi reaproveitado, mas está em outra branch. | Peça uma cópia separada para a conversa. A cópia compartilhada não é trocada de branch automaticamente. |
| Duas conversas alteram o mesmo repositório ao mesmo tempo. | Use uma cópia separada para cada trabalho que muda arquivos, ou anexe o repositório como somente leitura onde ele é apenas dependência. |
| O clone de um repositório privado falha. | Confira se a conta conectada em **Integrações → GitHub** tem acesso ao repositório. |

[Voltar ao guia do Genius](index.md) · [Conversas, contexto e arquivos](conversations.md) · [GitHub CLI e Radicle](toolchain.md)
