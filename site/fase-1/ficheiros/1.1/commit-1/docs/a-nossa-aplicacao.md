---
sidebar_position: 20
title: A nossa aplicação
description: O Gestor de Campanhas, a aplicação de consola que o grupo desenvolveu no TP2.
---

# A nossa aplicação

Este site é sobre o tema da aplicação que o grupo desenvolveu no segundo trabalho prático: o **Gestor de Campanhas**, uma aplicação de linha de comandos, em Python, para uma agência gerir as campanhas dos seus clientes.

## O que faz

| Perfil | O que pode fazer |
|---|---|
| Administrador | Gerir clientes e marketeers, aprovar pedidos de campanha, definir e alterar budgets, ver a carga de trabalho dos marketeers |
| Marketeer | Criar campanhas e criativos, definir custos e prazos, dar parecer sobre pedidos de budget, responder a comentários |
| Cliente | Pedir campanhas e alterações de budget, acompanhar, comentar e aprovar os criativos, exportar um relatório |

As etapas descritas no [Ciclo de vida](ciclo-de-vida.md) são as mesmas que a aplicação segue: o pedido do cliente, a aprovação do administrador, os criativos e a sua aprovação pelo cliente.

## Experimentar

É preciso o Python 3.10 ou superior.

```bash title="No terminal"
git clone https://github.com/Blive77/ADC-TrabGrupo
cd ADC-TrabGrupo
python -m gestor_campanhas.dados_demo
python -m gestor_campanhas
```

O segundo comando cria contas e campanhas de demonstração. A conta `cliente@empresa.pt`, com a password `cliente12345`, tem um criativo à espera de aprovação.

O código, a documentação e a forma como o grupo trabalhou estão no [repositório da aplicação](https://github.com/Blive77/ADC-TrabGrupo).
