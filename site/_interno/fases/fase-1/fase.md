---
numero: 1
titulo: Conteúdo e entrega
ultima: sim
compacto: sim
---

@@ entrega
A Fase 1 escreve o conteúdo do site e termina com a versão de entrega, a `v1.0.0`. No fim, o site publicado tem:

- o **guia** completo: introdução, o que é uma campanha, ciclo de vida, Planear (objetivos e público, canais, budget), Executar e medir (criativos e aprovação, métricas), glossário e a página da nossa aplicação;
- a **página inicial** com as três etapas de uma campanha;
- a **calculadora de métricas**;
- dois artigos novos no **blog** e a página **Sobre nós**.

São três unidades: duas de conteúdo e a release. O método é o mesmo da Fase 0.

**Antes de cada experiência:** a unidade 1.1 acrescenta uma dependência (os diagramas Mermaid). Por isso, nos passos de experimentar, corre sempre `npm ci` antes de `npm start`.

**Se o `npm` der erro no PowerShell** (`npm.ps1 cannot be loaded because running scripts is disabled on this system`), escreve `npm.cmd` em vez de `npm`, em todos os comandos: `npm.cmd ci`, `npm.cmd run build`, `npm.cmd start`. É o mesmo programa, e não é preciso mudar nada no Windows. No Git Bash, o `npm` funciona sem isto.

@@ verificacao
- A release `v1.0.0` publicada, com a tag no `main`
- O fluxo *Publicar o site* do merge da release com um visto verde
- As duas milestones fechadas

@@ fecho
Depois, confirma que o site é construído sem erros:

```bash
npm ci
npm run build
```

Deve terminar com `[SUCCESS] Generated static files in "build".`

Por fim, abre https://blive77.github.io/ADC-Site/ (se ainda mostrar a versão antiga, espera um minuto e carrega em Ctrl+F5) e confirma:

- no topo aparecem **Guia**, **Calculadora**, **Blog** e **Sobre nós**;
- a calculadora mostra `9,1` na linha do ROAS;
- o blog tem três artigos.
