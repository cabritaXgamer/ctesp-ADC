---
sidebar_position: 3
title: Ciclo de vida
description: As etapas de uma campanha de marketing, do pedido do cliente ao relatório final.
---

# Ciclo de vida de uma campanha

Todas as campanhas passam pelas mesmas etapas. O diagrama mostra o caminho completo, com as decisões em que o trabalho pode voltar atrás.

```mermaid
flowchart TD
    A([Pedido do cliente]) --> B{Aprovado?}
    B -- Não --> X([Pedido rejeitado])
    B -- Sim --> C[Planeamento]
    C --> D[Criação dos anúncios]
    D --> E{Cliente aprova?}
    E -- Não, pede alterações --> D
    E -- Sim --> F[Publicação]
    F --> G[Acompanhamento]
    G --> H([Relatório final])
```

## As etapas, uma a uma

### 1. Pedido

O cliente descreve o que quer: o produto, o objetivo, as datas e o orçamento disponível. Este documento chama-se **briefing**.

### 2. Aprovação

A agência confirma que consegue fazer a campanha com aquele prazo e orçamento. Se não conseguir, o pedido é rejeitado ou renegociado.

### 3. Planeamento

Define-se o objetivo em detalhe, o público, os canais e a divisão do orçamento. Está tudo na parte **Planear** deste guia.

### 4. Criação

O marketeer produz os anúncios. Cada um passa por estados até estar pronto:

```text
Em preparação  →  Em revisão  →  Aprovado  →  Publicado
                       ↓
                  Rejeitado  →  (volta a Em preparação)
```

### 5. Publicação

Os anúncios aprovados vão para o ar, nos canais escolhidos e nas datas combinadas.

### 6. Acompanhamento

Enquanto a campanha corre, acompanham-se os números todos os dias ou todas as semanas, para corrigir o que não está a resultar: trocar um anúncio, mudar o público, passar orçamento de um canal para outro.

### 7. Relatório

No fim, compara-se o resultado com o objetivo. O relatório diz o que correu bem, o que correu mal e o que fazer na próxima campanha.

:::warning Não salte o relatório

É a etapa mais esquecida e a mais útil. Sem relatório, a campanha seguinte começa do zero.

:::
