---
title: "Teste de eco com *43 para chamadas mudas"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-12-23
redirect_from:
  - /Sufficit/Telephony/teste-de-eco.html
---

# Teste de eco com *43 para chamadas mudas

Se a ligação completa e ninguém ouve nada, ou se só um lado ouve, disque
`*43` no ramal afetado. A central devolve a sua voz. Assim você confere se
o áudio vai do aparelho até a central e volta.

## Como fazer o teste

O código está disponível nos ramais configurados para o teste de eco.
Use o mesmo telefone ou aplicativo, fone de ouvido e rede da chamada com
problema. O [ramal precisa estar conectado](registration.md).

1. Confira o volume e se o microfone está ligado.
2. Disque `*43` (asterisco, quatro, três) e inicie a chamada.
3. Aguarde o fim da orientação da central. Diga “um, dois, três” e faça
   uma pausa. Você deve ouvir sua voz de volta com um pequeno atraso.
4. Se o som costuma sumir depois de algum tempo, repita a frase durante
   esse intervalo. Anote quando o áudio parou.
5. Pressione `#` para sair do teste ou desligue.

## Como interpretar o resultado

| O que você ouviu | O que conferir |
| --- | --- |
| A orientação e a minha voz | O áudio funcionou nos dois sentidos durante o teste. Se a falha ocorre só em chamadas externas ou encaminhadas, informe ao suporte um exemplo desse tipo de chamada. |
| Só a orientação | O som da central chegou ao aparelho. Confira se o aplicativo tem acesso ao microfone e se usa o microfone correto. Se persistir, o suporte pode verificar se a sua voz chega à central. |
| Silêncio desde o início | Confira a saída de áudio, o volume e o fone selecionado. Diga ao suporte se a chamada chegou a ser atendida. No MicroSIP, se a chamada foi atendida e ficou muda, [teste o TLS](Softphone/microsip.md#ligação-muda-usar-tls). |
| Minha voz voltou no início e depois sumiu | Anote quantos segundos se passaram e se a ligação continuou conectada. Repita para conferir se o corte acontece no mesmo momento. |

Se o aparelho recusar o código ou a central informar que o número é inválido,
peça ao suporte que confira se o `*43` está habilitado para o ramal. Nesse
caso, o teste de áudio ainda não começou.

## Pode ser um problema de NAT?

A tradução de endereços de rede (NAT) permite que vários aparelhos compartilhem
um endereço de internet. Em algumas redes, a chamada conecta, mas o roteador ou
o firewall impede a passagem do áudio em um ou nos dois sentidos.

O resultado do `*43` sozinho não identifica a causa. Uma ligação externa ou
[encaminhada entre servidores](servers.md#áudio-das-chamadas-encaminhadas)
pode usar um caminho diferente. Se puder, repita o teste no mesmo aparelho
em outra rede, como a rede móvel em vez do Wi-Fi, e compare os resultados.

## O que informar ao suporte

Informe o ramal, o aparelho ou aplicativo, a rede usada, o horário do teste
e o que ouviu. Inclua o horário de uma chamada com falha, se você ligou ou
recebeu a ligação e quem conseguia ouvir quem.

**Exemplo fictício** — “No ramal 6002, recebi uma ligação às 14h10. Eu ouvia
a outra pessoa, mas ela não me ouvia. Às 14h12, no mesmo celular e Wi-Fi,
ouvi a orientação do `*43` e minha voz voltou normalmente.”

[Outros problemas com chamadas](troubleshooting.md) · [Índice de Telefonia](index.md)
