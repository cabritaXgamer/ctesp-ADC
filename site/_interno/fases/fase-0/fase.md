---
numero: 0
titulo: Arranque
---

@@ entrega
A Fase 0 cria o site com o Docusaurus, configura-o em português, liga a publicação automática no GitHub Pages e termina com a primeira release, a `v0.1.0`. No fim, o site está no ar em https://blive77.github.io/ADC-Site/, com a página inicial, a primeira página do guia e o primeiro artigo do blog.

Como no TP2, ninguém escreve código à mão. Cada pessoa copia para o repositório do site os commits preparados no repositório de trabalho, grava-os em seu nome e passa pelo ciclo completo: issue, ramo, commits, pull request, revisão e merge.

São três unidades: duas tarefas e a release.

**Antes de começar:** o site precisa do Node.js 20 ou superior (Preparação, passo A1). Da primeira vez que se corre `npm ci` numa pasta, a instalação demora alguns minutos.

**Se o `npm` der erro no PowerShell** (`npm.ps1 cannot be loaded because running scripts is disabled on this system`), escreve `npm.cmd` em vez de `npm`, em todos os comandos: `npm.cmd ci`, `npm.cmd run build`, `npm.cmd start`. É o mesmo programa, e não é preciso mudar nada no Windows. No Git Bash, o `npm` funciona sem isto.

@@ verificacao
- A release `v0.1.0` publicada, com a tag no `main`
- O fluxo *Publicar o site* com um visto verde em {{REPO_B}}/actions
- O site abre em https://blive77.github.io/ADC-Site/

@@ fecho
Depois, confirma que o site é construído sem erros:

```bash
npm ci
npm run build
```

Deve terminar com `[SUCCESS] Generated static files in "build".`

Por fim, confirma que o site está publicado:

**a)** Abre {{REPO_B}}/actions. O fluxo **Publicar o site** do merge da release no `main` tem de ter um visto verde.

**b)** Abre https://blive77.github.io/ADC-Site/ e confirma que aparece a página laranja **Gestão de Campanhas**.

Se o fluxo **Publicar o site** tiver uma cruz vermelha e o erro disser `Branch "main" is not allowed to deploy to github-pages due to environment protection rules`, Fabio faz o passo B7 da [Preparação](../preparacao.md) (agora o ambiente `github-pages` já existe). Depois abre o fluxo que falhou, clica em **Re-run jobs** e em **Re-run all jobs**.

**c)** Fabio põe o endereço do site na página do repositório: em {{REPO_B}}, na caixa **About** à direita, clica na roda dentada, marca **Use your GitHub Pages website** e clica em **Save changes**.
