# Fase 0 — Passo a passo de Fabio

Esta página tem tudo o que **Fabio** faz na Fase 0 (Arranque), por ordem. Cada passo diz o que fazer, onde, e o que deves ver no fim. Não saltes passos e não avances se o resultado não for o esperado.

## Antes de começares

Tens duas pastas lado a lado no teu computador, criadas na [Preparação](../preparacao.md):

| Pasta | O que é | O que fazes lá |
|---|---|---|
| `ADC-Site` | O repositório oficial, o que é avaliado | **Tudo.** Todos os comandos desta página são corridos dentro desta pasta |
| `ctesp-ADC` | O repositório de trabalho, com os ficheiros preparados e estas páginas | Nada. Só se lê e se copia de lá |

Abre o terminal dentro da pasta `ADC-Site` e deixa-o lá até ao fim. Os comandos funcionam no terminal do VS Code, no PowerShell e no Git Bash.

Se algum termo não for claro, vê [O que é o quê](../../conceitos.md). A ordem geral da fase está na [página da fase](README.md).

## Os teus passos

| Passos | O que fazes | Quando |
|---|---|---|
| 1 a 10 | Fazer a unidade 0.1 — Criar o site com o Docusaurus | No início da fase |
| 11 a 20 | Fazer a unidade 0.2 — Publicação no GitHub Pages e README | Quando Ricardo avisar |
| 21 a 28 | Rever a release v0.1.0 e juntá-la ao main | Quando Ricardo avisar |
| 29 a 32 | Juntar a release v0.1.0 ao develop | Quando Ricardo avisar |

---

## Fazer a unidade 0.1 — Criar o site com o Docusaurus

Cria o site com o Docusaurus, configura-o em português de Portugal e para o GitHub Pages, e troca os exemplos que o Docusaurus traz pela marca do site: logótipo, cores, página inicial, primeira página do guia e primeiro artigo do blog.

### Passo 1 — Confirma que podes começar

A fase anterior tem de estar fechada: todos os pull requests juntos e o `develop` do teu computador atualizado. Se for a primeira fase, tens de ter feito a [Preparação](../preparacao.md).

### Passo 2 — Cria a issue da unidade 0.1

A issue é o registo, no GitHub, do trabalho que vai ser feito. Um pull request fecha-a sozinho mais à frente.

**a)** Abre https://github.com/Blive77/ADC-Site/issues e clica no botão verde **New issue**. Se aparecer uma lista de modelos, escolhe **Tarefa**.

**b)** No campo do título, apaga o que lá estiver e cola:

```text
[0.1] Criar o site com o Docusaurus
```

**c)** Na caixa grande de texto, apaga o que lá estiver e cola:

```markdown
## Objetivo

Criar o site do TP3 com o Docusaurus e deixá-lo pronto a receber conteúdo.

## O que inclui

- [ ] Site criado com o modelo `classic` do Docusaurus
- [ ] Configuração em português de Portugal e para o GitHub Pages
- [ ] Exemplos do Docusaurus retirados
- [ ] Logótipo, ícone e cores do site
- [ ] Primeira página do guia e primeiro artigo do blog
```

**d)** Na coluna da direita, escolhe:

- **Assignees:** tu (clica em *assign yourself*)
- **Labels:** `tarefa`
- **Milestone:** `Fase 0 — Arranque`

**e)** Clica no botão verde **Create** (em alguns ecrãs chama-se *Submit new issue*).

**f)** Repara no número que aparece a seguir ao título, por exemplo `#40`. Aponta-o: vais precisar dele mais à frente.

### Passo 3 — Atualiza as duas pastas e cria o ramo

No terminal, dentro da pasta `ADC-Site`:

```bash
git -C ../ctesp-ADC pull
git switch develop
git pull
git switch -c feature/0.1-criar-o-site
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho, sem saíres da pasta onde estás. É de lá que vais copiar os ficheiros |
| `git switch develop` | Muda para o ramo `develop` do repositório oficial |
| `git pull` | Atualiza o teu `develop` com o que o grupo já juntou no GitHub |
| `git switch -c feature/0.1-criar-o-site` | Cria um ramo novo a partir do `develop` e muda para ele. É neste ramo que vais trabalhar |

**Deves ver**, na última linha: `Switched to a new branch 'feature/0.1-criar-o-site'`.

**Se em vez disso aparecer** `fatal: a branch named 'feature/0.1-criar-o-site' already exists`, já tinhas criado este ramo noutra altura (por exemplo, antes de a unidade anterior estar junta). Continuas no `develop`, já atualizado. Vê se o ramo antigo tem commits:

```bash
git log --oneline develop..feature/0.1-criar-o-site
```

- **Se não aparecer nenhuma linha**, o ramo antigo está vazio. Apaga-o e cria-o outra vez, a partir do `develop` atualizado:

```bash
git branch -D feature/0.1-criar-o-site
git switch -c feature/0.1-criar-o-site
```

  **Deves ver** `Deleted branch feature/0.1-criar-o-site (was ...)` e depois `Switched to a new branch 'feature/0.1-criar-o-site'`.
- **Se aparecerem linhas**, são commits que já gravaste. Não apagues nada: muda para o ramo com `git switch feature/0.1-criar-o-site` e continua no passo seguinte. Se o `copiar.py` responder com `ERRO`, avisa o grupo antes de mexer em mais alguma coisa.

### Passo 4 — Copia e grava o commit

É um só commit. Faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.

| Comando | O que faz |
|---|---|
| `python ../ctesp-ADC/site/copiar.py 0.1 1` | Copia para esta pasta os ficheiros do commit 1 da unidade 0.1. Eles estão na pasta `ctesp-ADC/site/fase-0/ficheiros/0.1/commit-1`. Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |
| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |
| `git commit -m "mensagem"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |

Se o primeiro comando responder com `ERRO`, para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.

Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.

```bash
python ../ctesp-ADC/site/copiar.py 0.1 1
```

**Deves ver** `Copiados 17 ficheiros`: `.gitattributes`, `.gitignore`, `README.md`, `blog/2026-12-20-bem-vindos.md`, `blog/authors.yml`, `blog/tags.yml`, `docs/intro.md`, `docusaurus.config.js`, `package-lock.json`, `package.json`, `sidebars.js`, `src/css/custom.css`, `src/pages/index.js`, `src/pages/index.module.css`, `static/.nojekyll`, `static/img/favicon.svg`, `static/img/logo.svg`.

```bash
git add -A
git commit -m "feat: criar o site com o Docusaurus e configurá-lo em português"
```

**Deves ver** uma linha a terminar em `17 files changed, 20033 insertions(+), 2 deletions(-)`.


### Passo 5 — Confirma que ficou igual ao original

```bash
python ../ctesp-ADC/site/verificar.py 0.1
git log --oneline -1
```

| Comando | O que deves ver |
|---|---|
| `python ../ctesp-ADC/site/verificar.py 0.1` | `Tudo certo: o ramo 'feature/0.1-criar-o-site' está igual ao original no fim da unidade 0.1.` Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |
| `git log --oneline -1` | O teu commit |

O `git log` deve mostrar esta linha. No lugar de `xxxxxxx` aparece um código, que é a identificação que o Git deu ao commit:

```text
xxxxxxx feat: criar o site com o Docusaurus e configurá-lo em português
```

### Passo 6 — Experimenta o que gravaste

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

Instala as dependências do site. Da primeira vez demora alguns minutos:

```bash
npm ci
```

**Deves ver**, no fim, uma linha como `added 1234 packages`. Avisos a começar por `npm warn` podem ser ignorados.

Constrói o site:

```bash
npm run build
```

**Deves ver**, no fim, `[SUCCESS] Generated static files in "build".`

Arranca o site no teu computador:

```bash
npm start
```

O browser abre em http://localhost:3000/ADC-Site/ (se não abrir, abre tu esse endereço). **Deves ver** uma faixa laranja com o título **Gestão de Campanhas** e o botão **Começar o guia**. Clica em **Guia** e em **Blog**, no topo, e confirma que as duas páginas abrem.

Para parar o site, volta ao terminal e carrega em **Ctrl+C** (se perguntar `Terminate batch job (Y/N)?`, responde `Y`).

Este pull request ainda não tem verificações automáticas: chegam na unidade 0.2. Se no fundo da página do pull request não aparecer nenhuma, é normal.

### Passo 7 — Envia o ramo para o GitHub

```bash
git push -u origin feature/0.1-criar-o-site
```

O `push` envia o teu ramo e os teus commits para o repositório oficial no GitHub. O `-u` liga o ramo do teu computador ao do GitHub.

**Deves ver**, perto do fim: `* [new branch]      feature/0.1-criar-o-site -> feature/0.1-criar-o-site`.

### Passo 8 — Abre o pull request

O pull request é o pedido para juntar o teu ramo ao `develop`. É nele que Ricardo vai rever o teu trabalho.

**a)** Abre este link, que já traz o destino e o ramo escolhidos: https://github.com/Blive77/ADC-Site/compare/develop...feature/0.1-criar-o-site?expand=1

**b)** Confirma, no topo, que está **base: develop** e **compare: feature/0.1-criar-o-site**. Se a base for `main`, clica aí e escolhe `develop`.

**c)** No título, cola:

```text
Criar o site com o Docusaurus
```

**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. Troca `#N` pelo número da issue que apontaste:

```markdown
## O que muda

Cria o site com o Docusaurus 3 (modelo `classic`), configura-o em português e para o GitHub Pages, e troca os exemplos do Docusaurus pela marca do site.

Closes #N

## Como testar

1. `npm ci`
2. `npm run build` termina com `[SUCCESS]`
3. `npm start` e abrir http://localhost:3000/ADC-Site/
```

**e)** Na coluna da direita, escolhe:

- **Reviewers:** Ricardo (no GitHub, `CabritaXgamer`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 0 — Arranque`

**f)** Clica no botão verde **Create pull request**.

**g)** No fundo da página aparecem as verificações automáticas (*Verificar o site / Construir o site*). Espera um ou dois minutos até ficarem com um visto verde.

### Passo 9 — Avisa Ricardo

Diz a Ricardo que o pull request da unidade 0.1 está pronto para rever. A partir daqui é a vez de Ricardo: [página de Ricardo](ricardo.md), passos 1 a 7.

### Passo 10 — Quando Ricardo disser que juntou, arruma o teu computador

```bash
git switch develop
git pull
git branch -d feature/0.1-criar-o-site
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` já com o teu trabalho junto |
| `git branch -d feature/0.1-criar-o-site` | Apaga o ramo do teu computador. Já não é preciso: os commits estão no `develop` |

---

## Fazer a unidade 0.2 — Publicação no GitHub Pages e README

Liga a publicação automática do site no GitHub Pages, faz o GitHub construir o site em cada pull request, e escreve o README, as regras de contribuição e os modelos de issues e de pull requests.

### Passo 11 — Confirma que podes começar

Esta unidade assenta na anterior. O pull request **Criar o site com o Docusaurus** (unidade 0.1) tem de estar junto ao `develop`.

Abre https://github.com/Blive77/ADC-Site/pulls?q=is%3Apr+is%3Amerged e confirma que ele está na lista, com o símbolo roxo **Merged**. Se não estiver, espera: ainda não podes começar.

### Passo 12 — Cria a issue da unidade 0.2

A issue é o registo, no GitHub, do trabalho que vai ser feito. Um pull request fecha-a sozinho mais à frente.

**a)** Abre https://github.com/Blive77/ADC-Site/issues e clica no botão verde **New issue**. Se aparecer uma lista de modelos, escolhe **Tarefa**.

**b)** No campo do título, apaga o que lá estiver e cola:

```text
[0.2] Publicação no GitHub Pages e README
```

**c)** Na caixa grande de texto, apaga o que lá estiver e cola:

```markdown
## Objetivo

Publicar o site automaticamente e documentar o repositório.

## O que inclui

- [ ] Fluxo do GitHub Actions que publica o site quando o `main` recebe uma versão nova
- [ ] Fluxo que constrói o site em cada pull request
- [ ] README com o que é o site e como o correr
- [ ] `CONTRIBUTING.md` com os ramos, os commits e as releases
- [ ] Modelos de issues e de pull requests
```

**d)** Na coluna da direita, escolhe:

- **Assignees:** tu (clica em *assign yourself*)
- **Labels:** `tarefa`
- **Milestone:** `Fase 0 — Arranque`

**e)** Clica no botão verde **Create** (em alguns ecrãs chama-se *Submit new issue*).

**f)** Repara no número que aparece a seguir ao título, por exemplo `#40`. Aponta-o: vais precisar dele mais à frente.

### Passo 13 — Atualiza as duas pastas e cria o ramo

No terminal, dentro da pasta `ADC-Site`:

```bash
git -C ../ctesp-ADC pull
git switch develop
git pull
git switch -c feature/0.2-publicacao
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho, sem saíres da pasta onde estás. É de lá que vais copiar os ficheiros |
| `git switch develop` | Muda para o ramo `develop` do repositório oficial |
| `git pull` | Atualiza o teu `develop` com o que o grupo já juntou no GitHub |
| `git switch -c feature/0.2-publicacao` | Cria um ramo novo a partir do `develop` e muda para ele. É neste ramo que vais trabalhar |

**Deves ver**, na última linha: `Switched to a new branch 'feature/0.2-publicacao'`.

**Se em vez disso aparecer** `fatal: a branch named 'feature/0.2-publicacao' already exists`, já tinhas criado este ramo noutra altura (por exemplo, antes de a unidade anterior estar junta). Continuas no `develop`, já atualizado. Vê se o ramo antigo tem commits:

```bash
git log --oneline develop..feature/0.2-publicacao
```

- **Se não aparecer nenhuma linha**, o ramo antigo está vazio. Apaga-o e cria-o outra vez, a partir do `develop` atualizado:

```bash
git branch -D feature/0.2-publicacao
git switch -c feature/0.2-publicacao
```

  **Deves ver** `Deleted branch feature/0.2-publicacao (was ...)` e depois `Switched to a new branch 'feature/0.2-publicacao'`.
- **Se aparecerem linhas**, são commits que já gravaste. Não apagues nada: muda para o ramo com `git switch feature/0.2-publicacao` e continua no passo seguinte. Se o `copiar.py` responder com `ERRO`, avisa o grupo antes de mexer em mais alguma coisa.

### Passo 14 — Copia e grava o commit

É um só commit. Faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.

| Comando | O que faz |
|---|---|
| `python ../ctesp-ADC/site/copiar.py 0.2 1` | Copia para esta pasta os ficheiros do commit 1 da unidade 0.2. Eles estão na pasta `ctesp-ADC/site/fase-0/ficheiros/0.2/commit-1`. Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |
| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |
| `git commit -m "mensagem"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |

Se o primeiro comando responder com `ERRO`, para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.

Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.

```bash
python ../ctesp-ADC/site/copiar.py 0.2 1
```

**Deves ver** `Copiados 7 ficheiros`: `.github/ISSUE_TEMPLATE/bug.md`, `.github/ISSUE_TEMPLATE/tarefa.md`, `.github/pull_request_template.md`, `.github/workflows/publicar.yml`, `.github/workflows/verificar.yml`, `CONTRIBUTING.md`, `README.md`.

```bash
git add -A
git commit -m "ci: publicar o site no GitHub Pages e documentar o repositório"
```

**Deves ver** uma linha a terminar em `7 files changed, 263 insertions(+), 25 deletions(-)`.


### Passo 15 — Confirma que ficou igual ao original

```bash
python ../ctesp-ADC/site/verificar.py 0.2
git log --oneline -1
```

| Comando | O que deves ver |
|---|---|
| `python ../ctesp-ADC/site/verificar.py 0.2` | `Tudo certo: o ramo 'feature/0.2-publicacao' está igual ao original no fim da unidade 0.2.` Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |
| `git log --oneline -1` | O teu commit |

O `git log` deve mostrar esta linha. No lugar de `xxxxxxx` aparece um código, que é a identificação que o Git deu ao commit:

```text
xxxxxxx ci: publicar o site no GitHub Pages e documentar o repositório
```

### Passo 16 — Experimenta o que gravaste

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

Constrói o site:

```bash
npm ci
npm run build
```

**Deves ver**, no fim, `[SUCCESS] Generated static files in "build".`

Este pull request é o primeiro com a verificação automática: depois de o abrires, a verificação **Verificar o site / Construir o site** aparece no fundo da página e tem de ficar com um visto verde.

### Passo 17 — Envia o ramo para o GitHub

```bash
git push -u origin feature/0.2-publicacao
```

O `push` envia o teu ramo e os teus commits para o repositório oficial no GitHub. O `-u` liga o ramo do teu computador ao do GitHub.

**Deves ver**, perto do fim: `* [new branch]      feature/0.2-publicacao -> feature/0.2-publicacao`.

### Passo 18 — Abre o pull request

O pull request é o pedido para juntar o teu ramo ao `develop`. É nele que Ricardo vai rever o teu trabalho.

**a)** Abre este link, que já traz o destino e o ramo escolhidos: https://github.com/Blive77/ADC-Site/compare/develop...feature/0.2-publicacao?expand=1

**b)** Confirma, no topo, que está **base: develop** e **compare: feature/0.2-publicacao**. Se a base for `main`, clica aí e escolhe `develop`.

**c)** No título, cola:

```text
Publicação no GitHub Pages e README
```

**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. Troca `#N` pelo número da issue que apontaste:

```markdown
## O que muda

- Fluxo *Publicar o site*: constrói o site e publica-o no GitHub Pages sempre que o `main` recebe uma versão nova
- Fluxo *Verificar o site*: constrói o site em cada pull request
- README, `CONTRIBUTING.md` e modelos de issues (*Tarefa* e *Erro*) e de pull requests

Closes #N

## Como testar

1. `npm run build` termina com `[SUCCESS]`
2. Neste pull request, a verificação *Construir o site* fica com um visto verde
```

**e)** Na coluna da direita, escolhe:

- **Reviewers:** Ricardo (no GitHub, `CabritaXgamer`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 0 — Arranque`

**f)** Clica no botão verde **Create pull request**.

**g)** No fundo da página aparecem as verificações automáticas (*Verificar o site / Construir o site*). Espera um ou dois minutos até ficarem com um visto verde.

### Passo 19 — Avisa Ricardo

Diz a Ricardo que o pull request da unidade 0.2 está pronto para rever. A partir daqui é a vez de Ricardo: [página de Ricardo](ricardo.md), passos 8 a 14.

### Passo 20 — Quando Ricardo disser que juntou, arruma o teu computador

```bash
git switch develop
git pull
git branch -d feature/0.2-publicacao
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` já com o teu trabalho junto |
| `git branch -d feature/0.2-publicacao` | Apaga o ramo do teu computador. Já não é preciso: os commits estão no `develop` |

---

## Rever a release v0.1.0 e juntá-la ao main

Quem fez: Ricardo. Tu confirmas que a versão está pronta e juntas o ramo da release ao `main`.

### Passo 21 — Abre o pull request de Ricardo

Faz este passo quando Ricardo te avisar que o pull request da unidade 0.3 está pronto.

Abre https://github.com/Blive77/ADC-Site/pulls e clica em **Release v0.1.0**.

### Passo 22 — Lê as alterações

Clica no separador **Files changed**. A verde estão as linhas acrescentadas e a vermelho as retiradas.

Não precisas de perceber todas as linhas. Percorre os ficheiros e confirma que correspondem ao que a descrição do pull request diz. Se tiveres uma dúvida sobre uma linha, passa o rato por cima do número da linha, clica no `+` azul e escreve a pergunta.

### Passo 23 — Experimenta no teu computador

No terminal, dentro da pasta `ADC-Site`, atualiza a pasta de trabalho e traz o ramo de Ricardo:

```bash
git -C ../ctesp-ADC pull
git fetch origin
git switch release/v0.1.0
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho. Sem isto, o `verificar.py` não conhece as unidades desta fase |
| `git fetch origin` | Vai ver o que há de novo no GitHub, incluindo o ramo de Ricardo. Não mexe nos teus ficheiros |
| `git switch release/v0.1.0` | Cria no teu computador uma cópia desse ramo e muda para ela |

**Deves ver** `Switched to a new branch 'release/v0.1.0'`.

Agora experimenta:

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

```bash
npm ci
npm run build
```

**Deves ver**, no fim, `[SUCCESS] Generated static files in "build".`

Confirma também:

- No separador **Files changed** aparecem quatro ficheiros: `package.json`, `package-lock.json`, `CHANGELOG.md` e `README.md`.
- No `package.json`, a linha `"version"` passa de `0.0.0` para `0.1.0`.

### Passo 24 — Aprova

**a)** Na página do pull request, separador **Files changed**, clica no botão verde **Review changes** (em alguns ecrãs chama-se *Submit review*).

**b)** Escreve o que verificaste, pelas tuas palavras. Por exemplo: que correste a aplicação, o que experimentaste e o que viste.

**c)** Escolhe **Approve** e clica em **Submit review**.

Se encontraste um problema, escolhe **Request changes** em vez de **Approve**, descreve o problema e avisa Ricardo. Não avances para o passo seguinte.

### Passo 25 — Confirma que o pull request vai para o main

Este é o único pull request da fase que não vai para o `develop`. Se for junto ao ramo errado, o `main` fica sem a versão e a tag fica no sítio errado.

Por baixo do título do pull request tem de estar escrito `... wants to merge 1 commit into main from release/v0.1.0`.

Se disser `into develop`, **não juntes**. Avisa Ricardo, que corrige o destino no botão **Edit**, à direita do título. Depois de corrigido, atualiza a página e confirma outra vez.

### Passo 26 — Junta o pull request ao main (merge)

**a)** Volta ao separador **Conversation** e desce até ao fundo da página.

**b)** Confirma que as verificações automáticas têm um visto verde.

**c)** O botão verde tem de dizer **Merge pull request**. Se disser *Squash and merge* ou *Rebase and merge*, clica na seta ao lado e escolhe **Create a merge commit**.

**d)** Clica em **Merge pull request** e depois em **Confirm merge**.

**e)** Clica em **Delete branch**. O ramo já não é preciso: os commits ficaram no `main`.

**Deves ver** o símbolo roxo **Merged** no topo da página.

### Passo 27 — Arruma o teu computador

```bash
git switch develop
git branch -D release/v0.1.0
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git branch -D release/v0.1.0` | Apaga a cópia do ramo que criaste para experimentar. O `-D` maiúsculo é preciso porque o `develop` ainda não tem estes commits: chegam lá no pull request seguinte |

### Passo 28 — Avisa Ricardo

Diz a Ricardo que a release v0.1.0 já está no `main`. A partir daqui é a vez de Ricardo: [página de Ricardo](ricardo.md), passos 24 a 29.

---

## Juntar a release v0.1.0 ao develop

É o último pull request da fase.

### Passo 29 — Aprova o pull request que leva a release para o develop

Faz este passo quando Ricardo te avisar.

**a)** Abre https://github.com/Blive77/ADC-Site/pulls e clica em **Juntar a release v0.1.0 ao develop**.

**b)** Confirma que na descrição está `Closes #` seguido do número da issue da release, e não `#N`. Se estiver `#N`, pede a Ricardo para editar a descrição antes de juntares.

**c)** No separador **Files changed**, confirma que as alterações são as da release: o número da versão, o `CHANGELOG.md` e o `README.md`.

**d)** Clica em **Review changes**, escolhe **Approve** e clica em **Submit review**.

### Passo 30 — Junta o pull request ao develop (merge)

**a)** Volta ao separador **Conversation** e desce até ao fundo da página.

**b)** Confirma que as verificações automáticas têm um visto verde.

**c)** O botão verde tem de dizer **Merge pull request**. Se disser *Squash and merge* ou *Rebase and merge*, clica na seta ao lado e escolhe **Create a merge commit**.

**d)** Clica em **Merge pull request** e depois em **Confirm merge**.

**e)** **Não cliques em Delete branch.** O ramo deste pull request é o `main`, que tem de continuar a existir.

**Deves ver** o símbolo roxo **Merged** no topo da página. A issue da release fica fechada sozinha.

### Passo 31 — Atualiza o teu computador e confirma o resultado

```bash
git switch develop
git pull
python ../ctesp-ADC/site/verificar.py 0.3
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` com o pull request já junto |
| `python ../ctesp-ADC/site/verificar.py 0.3` | Confirma que o `develop` do repositório oficial ficou igual ao original no fim da unidade 0.3 |

**Deves ver** `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade 0.3.`

Se aparecer `ERRO`, não avancem. Copia a mensagem e passa-a a Fabio, para a enviar ao Claude.

### Passo 32 — Avisa o grupo

Diz a Ricardo que a release está no `develop` e que já pode arrumar o computador (passo 29 da [página de Ricardo](ricardo.md)).

Esta era a última vez da fase. Falta o fecho, descrito na [página da fase](README.md).

---

## O código que gravaste, explicado

Os commits ficam em teu nome, por isso convém saberes explicar o que está neles. Lê com os ficheiros abertos ao lado.

### Unidade 0.1 — Criar o site com o Docusaurus

- **O ponto de partida.** O comando `npx create-docusaurus@latest site classic` gera um site completo, com páginas de exemplo em inglês. Este commit parte desse site gerado, configura-o e troca os exemplos pela marca do site.
- **`package.json`** lista as dependências (o Docusaurus e o React) e os comandos: `npm start`, `npm run build`, `npm run serve`. **`package-lock.json`** fixa a versão exata de cada dependência. É por causa dele que o `npm ci` instala as mesmas versões em todos os computadores e no GitHub Actions.
- **`.gitignore`** deixa de fora a pasta `node_modules` (as dependências instaladas, centenas de megabytes) e a pasta `build` (o site construído). As duas geram-se a partir do código.
- **`docusaurus.config.js`** é a configuração do site. `url` e `baseUrl` dizem onde o site fica publicado: `https://blive77.github.io/ADC-Site/`. `organizationName` e `projectName` são o dono e o nome do repositório. `i18n` põe o site em português de Portugal, o que traduz os textos do próprio Docusaurus (por exemplo "Editar esta página"). `routeBasePath: 'guia'` faz as páginas do guia ficarem em `/guia/...`. `onBrokenLinks: 'throw'` faz a construção falhar se houver uma ligação partida. `editUrl` acrescenta a cada página uma ligação para a editar no GitHub.
- **`sidebars.js`** define o menu lateral do guia. É gerado a partir dos ficheiros da pasta `docs`.
- **`.gitattributes`** obriga a que os ficheiros fiquem com fins de linha LF em qualquer sistema, como no TP2.
- **Os exemplos do Docusaurus** foram apagados e substituídos pela marca do site. **`static/img/logo.svg`** é o logótipo, um megafone desenhado em SVG (texto que descreve formas), que serve também de ícone do separador. **`src/css/custom.css`** muda a cor principal para laranja, com um tom mais claro no modo escuro. **`src/pages/index.js`** é a página inicial, um componente React. **`docs/intro.md`** é a primeira página do guia, com uma caixa de aviso (`:::info`). **`blog/authors.yml`** define os dois autores e **`blog/tags.yml`** as etiquetas que os artigos podem usar.

### Unidade 0.2 — Publicação no GitHub Pages e README

- **`.github/workflows/publicar.yml`** é um fluxo do GitHub Actions: uma lista de passos que o GitHub corre sozinho num computador dele. `on: push: branches: [main]` diz quando corre: sempre que o `main` recebe commits, ou seja, em cada release. O trabalho `construir` obtém o código, instala o Node.js 22, instala as dependências com `npm ci`, constrói o site e guarda a pasta `build`. O trabalho `publicar` (`needs: construir`, só corre depois do outro) entrega essa pasta ao GitHub Pages. `permissions` dá ao fluxo autorização para publicar, e `concurrency` impede duas publicações ao mesmo tempo.
- **`.github/workflows/verificar.yml`** corre em cada pull request para o `develop` ou para o `main` e só constrói o site. Como o `docusaurus.config.js` tem `onBrokenLinks: 'throw'`, uma ligação partida faz a verificação ficar vermelha, e o erro é apanhado antes do merge.
- **`README.md`** é a primeira página do repositório: o que é o site, onde está publicado, como o correr no computador, a estrutura das pastas e a equipa. A caixa `> [!IMPORTANT]` é um aviso do GitHub.
- **`CONTRIBUTING.md`** é a forma de trabalhar do grupo: Git Flow, nomes dos ramos, formato das mensagens de commit e passos de uma release. É o mesmo do TP2, adaptado ao site.
- **`.github/ISSUE_TEMPLATE/`** e **`.github/pull_request_template.md`** são os modelos que o GitHub mostra ao criar uma issue ou um pull request.
