---
title: "Identificação de chamadas de saída (BINA)"
namespace: Sufficit.Telephony.Outbound
area: Telefonia
revised: 2026-11-30
revision_note: "Regras conferidas no código e nos testes automatizados; a exibição no aparelho de destino depende da operadora e não foi verificada por esta revisão."
pending:
  - text: "Número padrão da empresa para chamadas de saída: sem tela no painel; alteração pela API ou pelo atendimento."
    section: "#escolher-qual-número-aparece"
  - text: "Nome da empresa no aparelho de destino: não garantido."
    section: "#nome-da-empresa"
redirect_from:
  - /Sufficit/Telephony/Outbound/identificacao-de-chamadas.html
---

# Identificação de chamadas de saída (BINA)

## Objetivo

Entender qual número aparece para quem recebe uma ligação feita pela empresa,
como escolher esse número entre os números da própria empresa e o que conferir
quando aparece um número diferente do esperado. BINA é o nome popular da
identificação do número de quem liga.

## Disponibilidade

Disponível na telefonia Sufficit. A identificação depende de a empresa ter um
número (DID, o número de entrada contratado) cadastrado como BINA e de uma rota
de saída compatível com esse número. A apresentação final no aparelho de
destino é feita pela rede da operadora de quem recebe a chamada.

## Quem vê o quê em cada plano

| Plano de saída | Identificação | Número apresentado |
| --- | --- | --- |
| Individual (SINGLE) | Sempre ativa | BINA configurada da empresa ou do ramal |
| Flexível (FLEX) | Sempre ativa | BINA configurada da empresa ou do ramal |
| Flexível+ (FLEX+) | Sempre ativa | BINA configurada da empresa ou do ramal |
| Fixo ilimitado, Móvel ilimitado | Conforme a preferência **BINA** | BINA configurada, quando a ligação é identificada |
| Tarifado | Conforme a preferência **BINA** | BINA configurada, quando a ligação é identificada |

Nos planos Individual, Flexível e Flexível+ a identificação é obrigatória:

- vale para toda ligação de saída, mesmo que a preferência **BINA** esteja como
  **Falso** ou **Forçadamente Falso**;
- discar com ou sem o zero antes do DDD (por exemplo, `0 21 98765-4321` ou
  `21 98765-4321`) não muda o resultado: o número apresentado é o mesmo;
- a ligação só usa rotas que transmitem a identificação; rotas sem
  identificação não servem de alternativa;
- a regra acompanha a ligação quando ela segue pelo tarifado, e deixa de valer
  quando o serviço Individual ou Flexível está vencido.

Os limites e canais de cada plano estão em
[Limites dos planos de saída](limits.md).

## Preferência BINA (planos sem identificação obrigatória)

No painel, em **Telefonia** > **Preferências**, a seção **BINA** tem o campo
**Identificação de saída**. A escolha vale para a empresa selecionada e é
salva ao alterar o campo. Se a empresa nunca escolheu, aparece a nota
"Valor herdado do sistema".

| Opção | Discagem normal (sem zero) | Discagem com zero antes do DDD |
| --- | --- | --- |
| **Não definido** | Sem identificação | Com identificação |
| **Verdadeiro** | Com identificação | Sem identificação |
| **Falso** | Sem identificação | Com identificação |
| **Forçadamente Verdadeiro** | Com identificação | Com identificação |
| **Forçadamente Falso** | Sem identificação | Sem identificação |

Com a nota "Valor herdado do sistema", a empresa segue a configuração geral da
Sufficit, que pode ser qualquer uma das opções acima. Para saber se as ligações
saem identificadas nesse caso, faça uma ligação de teste ou consulte o
atendimento; para fixar o comportamento, escolha uma opção.

Essa preferência não tem efeito nos planos Individual, Flexível e Flexível+,
que sempre identificam. Quando a ligação sai sem identificação, o número da
empresa não é enviado; o que o destino vê nesse caso depende da operadora.

## Escolher qual número aparece

O número apresentado é escolhido nesta ordem:

1. **Número específico do ramal**, quando a equipe Sufficit configurou um. Na
   tela do ramal, o campo **Identificador de chamada de saída** mostra
   "Alterado somente pela equipe Sufficit." para os clientes.
2. **Número padrão da empresa para chamadas de saída**, quando definido.
3. **BINA geral** cadastrada para a empresa.
4. Sem nenhuma dessas configurações, um número padrão do sistema, que não é
   necessariamente um número da empresa.

Regras do número padrão da empresa:

- Precisa ser um número da própria empresa, informado com 55, DDD e número,
  somente dígitos (por exemplo, `5521987654321`). Números de outras empresas ou
  fora desse formato são recusados.
- Muda apenas o número apresentado; a rota de saída e as regras do plano
  continuam as mesmas.
- Se o número deixar de pertencer à empresa (por exemplo, numa transferência
  de número), a preferência deixa de valer sozinha e volta a seleção automática.
- Hoje não há tela no painel para essa escolha. Peça ao atendimento ou, em
  integrações, use a operação `Telephony/Outbound/CallerId` da API (consulta
  com `GET` e alteração com `PUT`, informando o contexto da empresa e o número;
  número vazio volta à seleção automática). A alteração exige permissão de
  administração da telefonia e de edição do plano de discagem da empresa.

Nos **Encaminhamentos de chamada**, cada regra tem o seu próprio campo
**CallerID de saída** (**Automático**, **Anônimo** ou um dos números da
empresa), que vale só para as chamadas encaminhadas por aquela regra.

## Nome da empresa

A identificação garantida é o número. O sistema não oferece uma opção para
exibir o nome da empresa no aparelho de quem recebe a ligação, e a exibição de
nome em ligações para telefones fixos e celulares depende da operadora e do
aparelho do destino. Não conte com a exibição do nome.

## Quando aparece o número errado

1. Confira o plano de saída usado. Nos planos Individual, Flexível e
   Flexível+ a ligação é sempre identificada; nos demais, confira a preferência
   **BINA** e se o número foi discado com ou sem o zero antes do DDD.
2. Confira se o ramal tem um número específico configurado pela equipe
   Sufficit: ele vale antes do número padrão da empresa.
3. Confira se o número padrão da empresa ainda pertence à empresa. Se nada
   estiver configurado, a ligação pode sair com o número padrão do sistema.
4. Se a ligação foi encaminhada por uma regra de encaminhamento, confira o
   **CallerID de saída** daquela regra.
5. Faça uma ligação de teste para um aparelho combinado e anote data, hora,
   ramal de origem, número discado e o número exibido. Só uma ligação real
   confirma o que a operadora apresentou.
6. Envie essas informações ao suporte, como indicado em
   [O que informar ao suporte](../troubleshooting.md#o-que-informar-ao-suporte).

## Exemplo ilustrativo

A Clínica Exemplo tem dois números, `(21) 3000-0000` e `(21) 98765-4321`, e o
plano Flexível. Ela pede que as ligações saiam com o celular. Depois da
alteração, todos os ramais passam a mostrar `(21) 98765-4321`, com ou sem o zero
na discagem, exceto o ramal da recepção, que tem um número específico
configurado pela equipe Sufficit e continua mostrando `(21) 3000-0000`.

## Limitações desta página

- A obrigatoriedade nos planos Individual, Flexível e Flexível+ foi conferida
  nos testes do serviço de chamadas; isso não comprova a exibição no aparelho
  de destino, que depende da operadora.
- O que o destino vê numa ligação sem identificação não é definido pela
  Sufficit.
- Esta página não define prazo nem procedimento para cadastrar ou trocar a BINA
  geral da empresa; peça ao atendimento.

## Páginas relacionadas

- [Limites dos planos de saída](limits.md)
- [Tronco individual](trunk.md)
- [Tronco tarifado: recargas, validade e compromisso](../../Sales/trunks.md)
- [Não recebo ou não consigo fazer chamadas](../troubleshooting.md)
- [Saída de chamadas](index.md)
