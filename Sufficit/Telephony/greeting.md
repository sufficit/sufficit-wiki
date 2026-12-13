---
title: "Saudação da fila de espera"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-11-26
redirect_from:
  - /Sufficit/Telephony/saudacao-da-fila.html
---

# Saudação da fila de espera

A saudação apresenta o atendimento antes de os ramais começarem a tocar. A fila registra a entrada assim que recebe a chamada. O tempo total na linha inclui a saudação, a espera e a conversa, quando houver atendimento.

## Configurar o áudio

Para editar uma fila, é preciso ter permissão para gerenciar sua telefonia. Use um áudio publicado e disponível na lista da fila.

1. Abra **Filas**, escolha a fila e entre na edição.
2. Na etapa de áudio, selecione o arquivo em **Saudação de entrada**.
3. Confira o **Tempo máximo de espera**, salve e faça uma chamada de teste.

## Contar a espera após a saudação

Este comportamento depende da versão do editor e do serviço de filas. Em uma versão compatível, ao salvar uma fila com saudação, o tempo máximo de espera começa quando o áudio termina ou é pulado. Se a reprodução falhar, a fila inicia a espera assim que retoma o fluxo. Em versões anteriores, o prazo começa na entrada e o áudio usa parte dele.

A opção **Permitir pular a saudação com qualquer tecla** interrompe o áudio e mantém a chamada na fila. Depois da saudação, voltam a valer as teclas de saída e de menu configuradas.

Uma saudação de 4 segundos e uma espera máxima de 15 segundos permitem até 19 segundos entre a entrada e o fim da espera. Se a pessoa pular o áudio após 1 segundo, a fila começa a contar os 15 segundos nesse ponto.

## O que acompanhar

- **Entrada na fila** registra o momento em que a chamada é aceita pela aplicação, antes de tocar a saudação. A chamada conta como uma entrada mesmo se a pessoa desligar durante o áudio.
- **Tempo de espera** começa quando a saudação termina, é pulada ou a fila retoma o fluxo após uma falha no áudio. Termina no atendimento ou na saída da fila. Se a chamada terminar durante a saudação, ela terá uma entrada registrada e nenhuma amostra de espera. Em uma fila sem saudação, a medição começa assim que a chamada fica disponível para atendimento.

Se a entrada tiver apenas um canal, a saudação também ocupa esse canal.

Um anúncio colocado antes da fila pertence ao plano de entrada. O áudio toca antes de o sistema registrar a entrada na fila. Use a saudação da própria fila quando precisar medir a entrada antes de tocar o áudio.

## Páginas relacionadas

- [Chamadas simultâneas no 0800](concurrency.md)
- [Filas: ramal ocupado, sem resposta e sem aparelho](queues.md)
- [Voltar ao índice de Telefonia](index.md)
