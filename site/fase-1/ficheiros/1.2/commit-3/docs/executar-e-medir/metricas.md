---
sidebar_position: 2
title: Métricas
description: As métricas principais de uma campanha (CTR, CPC, CPM, taxa de conversão, CPA, ROI e ROAS), com fórmulas e exemplos.
toc_max_heading_level: 3
---

# Métricas

As métricas são os números que dizem se a campanha está a resultar. Há dezenas, mas estas são as que aparecem em quase todos os relatórios.

## As palavras base

- **Impressões** — quantas vezes o anúncio foi mostrado.
- **Cliques** — quantas vezes alguém clicou nele.
- **Conversões** — quantas vezes alguém fez a ação pretendida (comprou, inscreveu-se).
- **Custo** — quanto se gastou.
- **Receita** — quanto se vendeu por causa da campanha.

## As métricas

### CTR

**Taxa de cliques.** Que percentagem das pessoas que viram o anúncio clicou nele. Mede se o anúncio é **interessante**.

```text
CTR = cliques ÷ impressões × 100
```

### CPC

**Custo por clique.** Quanto custou, em média, cada clique.

```text
CPC = custo ÷ cliques
```

### CPM

**Custo por mil impressões.** Quanto custa mostrar o anúncio mil vezes. É a métrica habitual das campanhas de notoriedade.

```text
CPM = custo ÷ impressões × 1000
```

### Taxa de conversão

Que percentagem dos cliques acabou numa conversão. Mede se a **página de destino** convence.

```text
Taxa de conversão = conversões ÷ cliques × 100
```

### CPA

**Custo por aquisição.** Quanto custou, em média, cada conversão.

```text
CPA = custo ÷ conversões
```

### ROI

**Retorno do investimento.** Quanto se ganhou, em percentagem, por cada euro investido[^1].

```text
ROI = (receita − custo) ÷ custo × 100
```

### ROAS

**Retorno do investimento em anúncios.** Quantos euros de receita trouxe cada euro gasto em anúncios.

```text
ROAS = receita ÷ custo
```

## Um exemplo completo

A campanha dos cabazes de Natal, no fim:

| Valor | Resultado |
|---|--:|
| Impressões | 200 000 |
| Cliques | 4 000 |
| Conversões (cabazes vendidos) | 520 |
| Custo | 2 000 € |
| Receita | 18 200 € |

```js title="As contas, passo a passo" {6,7}
const ctr = (4000 / 200000) * 100;     // 2%
const cpc = 2000 / 4000;               // 0,50 €
const cpm = (2000 / 200000) * 1000;    // 10 €
const conversao = (520 / 4000) * 100;  // 13%
const cpa = 2000 / 520;                // 3,85 €
const roi = ((18200 - 2000) / 2000) * 100; // 810%
const roas = 18200 / 2000;             // 9,1
```

O objetivo era vender 500 cabazes: foram vendidos 520. Cada euro em anúncios trouxe 9,10 € de vendas.

:::tip Faça as contas com os seus números

A [calculadora de métricas](/calculadora) faz estas contas sozinha: escreva os valores da sua campanha e veja o resultado.

:::

:::note Qual é a métrica mais importante?

A que corresponde ao objetivo. Numa campanha de notoriedade olha-se para as impressões e o CPM; numa de conversão, para o CPA e o ROI.

:::

[^1]: Num cálculo completo de ROI entra também o custo dos produtos vendidos. Aqui, para simplificar, a receita é comparada só com o custo da campanha.
