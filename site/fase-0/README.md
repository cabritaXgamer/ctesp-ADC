# Fase 0 — Arranque

A Fase 0 cria o site com o Docusaurus, configura-o em português, liga a publicação automática no GitHub Pages e termina com a primeira release, a `v0.1.0`. No fim, o site está no ar em https://blive77.github.io/ADC-Site/, com a página inicial, a primeira página do guia e o primeiro artigo do blog.

Como no TP2, ninguém escreve código à mão. Cada pessoa copia para o repositório do site os commits preparados no repositório de trabalho, grava-os em seu nome e passa pelo ciclo completo: issue, ramo, commits, pull request, revisão e merge.

São três unidades: duas tarefas e a release.

**Antes de começar:** o site precisa do Node.js 20 ou superior (Preparação, passo A1). Da primeira vez que se corre `npm ci` numa pasta, a instalação demora alguns minutos.

**Se o `npm` der erro no PowerShell** (`npm.ps1 cannot be loaded because running scripts is disabled on this system`), escreve `npm.cmd` em vez de `npm`, em todos os comandos: `npm.cmd ci`, `npm.cmd run build`, `npm.cmd start`. É o mesmo programa, e não é preciso mudar nada no Windows. No Git Bash, o `npm` funciona sem isto.

## Páginas de cada um

Cada pessoa segue a sua página, do primeiro ao último passo.

| Pessoa | Página |
|---|---|
| Fabio | [fabio.md](fabio.md) |
| Ricardo | [ricardo.md](ricardo.md) |

Os termos usados estão explicados em [O que é o quê](../../conceitos.md).

## Ordem de trabalho

As unidades assentam umas nas outras, por isso o trabalho é feito à vez, por esta ordem. Cada linha só começa quando a anterior acabou.

| Vez | Quem | O que faz | Onde está explicado |
|---|---|---|---|
| 1 | Fabio | Fazer a unidade 0.1 — Criar o site com o Docusaurus | [fabio.md](fabio.md), passos 1 a 10 |
| 2 | Ricardo | Rever e juntar a unidade 0.1 (de Fabio) | [ricardo.md](ricardo.md), passos 1 a 7 |
| 3 | Fabio | Fazer a unidade 0.2 — Publicação no GitHub Pages e README | [fabio.md](fabio.md), passos 11 a 20 |
| 4 | Ricardo | Rever e juntar a unidade 0.2 (de Fabio) | [ricardo.md](ricardo.md), passos 8 a 14 |
| 5 | Ricardo | Preparar a release v0.1.0 | [ricardo.md](ricardo.md), passos 15 a 23 |
| 6 | Fabio | Rever a release v0.1.0 e juntá-la ao main | [fabio.md](fabio.md), passos 21 a 28 |
| 7 | Ricardo | Publicar a release v0.1.0 e pedir o regresso ao develop | [ricardo.md](ricardo.md), passos 24 a 29 |
| 8 | Fabio | Juntar a release v0.1.0 ao develop | [fabio.md](fabio.md), passos 29 a 32 |

## Onde estão os ficheiros

Os ficheiros de cada commit estão na pasta [`ficheiros`](ficheiros/), uma subpasta por unidade e, dentro dela, uma por commit:

```text
ctesp-ADC/site/fase-0/ficheiros/
  0.1/    Criar o site com o Docusaurus
    commit-1/    feat: criar o site com o Docusaurus e configurá-lo em português
  0.2/    Publicação no GitHub Pages e README
    commit-1/    ci: publicar o site no GitHub Pages e documentar o repositório
  0.3/    Release v0.1.0
    commit-1/    chore(release): preparar a versão 0.1.0
```

O comando `python ../ctesp-ADC/site/copiar.py` copia uma dessas pastas para dentro do repositório oficial. Copiar a pasta à mão, com o Explorador de Ficheiros, dá o mesmo resultado.

## Fecho da fase

Quando todas as vezes estiverem feitas, uma pessoa qualquer confirma que o repositório oficial ficou igual ao original. No terminal, dentro da pasta `ADC-Site`:

```bash
git switch develop
git pull
python ../ctesp-ADC/site/verificar.py 0.3
```

Deve aparecer `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade 0.3.`

Depois, confirma que o site é construído sem erros:

```bash
npm ci
npm run build
```

Deve terminar com `[SUCCESS] Generated static files in "build".`

Por fim, confirma que o site está publicado:

**a)** Abre https://github.com/Blive77/ADC-Site/actions. O fluxo **Publicar o site** do merge da release no `main` tem de ter um visto verde.

**b)** Abre https://blive77.github.io/ADC-Site/ e confirma que aparece a página laranja **Gestão de Campanhas**.

Se o fluxo **Publicar o site** tiver uma cruz vermelha e o erro disser `Branch "main" is not allowed to deploy to github-pages due to environment protection rules`, Fabio faz o passo B7 da [Preparação](../preparacao.md) (agora o ambiente `github-pages` já existe). Depois abre o fluxo que falhou, clica em **Re-run jobs** e em **Re-run all jobs**.

**c)** Fabio põe o endereço do site na página do repositório: em https://github.com/Blive77/ADC-Site, na caixa **About** à direita, clica na roda dentada, marca **Use your GitHub Pages website** e clica em **Save changes**.

### Lista de verificação

- [ ] A release `v0.1.0` publicada, com a tag no `main`
- [ ] O fluxo *Publicar o site* com um visto verde em https://github.com/Blive77/ADC-Site/actions
- [ ] O site abre em https://blive77.github.io/ADC-Site/
- [ ] Todos os pull requests da fase juntos, cada um aprovado por outra pessoa do grupo (ver https://github.com/Blive77/ADC-Site/pulls?q=is%3Apr+is%3Amerged)
- [ ] `verificar.py 0.3` responde `Tudo certo`
- [ ] `npm run build` termina com `[SUCCESS]`

Quando estiver tudo, Fabio diz ao Claude **"avança para a Fase 1"** e conta os problemas que o grupo teve.

## Se algo correr mal

| O que aconteceu | O que fazer |
|---|---|
| O `copiar.py` responde `ERRO` | Lê a mensagem: diz o que está mal e o que fazer. Os casos mais comuns são estar no ramo errado, ter um commit anterior por gravar, ou a unidade anterior ainda não estar junta ao `develop` |
| `can't open file ... copiar.py` | As duas pastas não estão lado a lado, ou o terminal não está dentro de `ADC-Site`. Vê o passo A4 da Preparação |
| O `copiar.py` diz que não existe a unidade | A pasta do repositório de trabalho está desatualizada. Corre `git -C ../ctesp-ADC pull` e repete |
| Enganei-me num commit e ainda não fiz `push` | Corre `git reset --hard develop` (o ramo volta a ficar igual ao `develop` e os commits que fizeste nele desaparecem) e recomeça no passo "Copia e grava os commits" |
| O commit ficou com o nome ou o email errado e ainda não fiz `push` | Corrige o nome e o email (Preparação, passo A2) e corre `git commit --amend --reset-author --no-edit` |
| `fatal: not a git repository` | O terminal não está na pasta do repositório. Usa `cd` para entrar nela |
| O `git push` é recusado com `403` ou `Permission denied` | A tua conta não é colaboradora do repositório oficial, ou não aceitaste o convite (Preparação, passo A3) |
| O `verificar.py` responde `ERRO` | Não avancem. Copiem a mensagem e passem-na a Fabio, para a enviar ao Claude |
| Uma verificação automática fica com uma cruz vermelha | Clica em *Details* ao lado da verificação, copia o erro e passa-o a Fabio, para o enviar ao Claude |
| O `python` não é reconhecido | Experimenta `py` em vez de `python` |
