# Fase 0 — Passo a passo de Tomas

Esta página tem tudo o que **Tomas** faz na Fase 0 (Arranque), por ordem. Cada passo diz o que fazer, onde, e o que deves ver no fim. Não saltes passos e não avances se o resultado não for o esperado.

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
| 1 a 7 | Rever e juntar a unidade 0.1 (de Fabio) | Quando Fabio avisar |
| 8 a 17 | Fazer a unidade 0.2 — Publicação no GitHub Pages e README | A seguir ao teu passo anterior |

---

## Rever e juntar a unidade 0.1 — Criar o site com o Docusaurus

Quem fez: Fabio. Tu confirmas que funciona e juntas o trabalho ao `develop`.

### Passo 1 — Abre o pull request de Fabio

Faz este passo quando Fabio te avisar que o pull request da unidade 0.1 está pronto.

Abre https://github.com/Blive77/ADC-Site/pulls e clica em **Criar o site com o Docusaurus**.

### Passo 2 — Lê as alterações

Clica no separador **Files changed**. A verde estão as linhas acrescentadas e a vermelho as retiradas.

Não precisas de perceber todas as linhas. Percorre os ficheiros e confirma que correspondem ao que a descrição do pull request diz. Se tiveres uma dúvida sobre uma linha, passa o rato por cima do número da linha, clica no `+` azul e escreve a pergunta.

### Passo 3 — Experimenta no teu computador

No terminal, dentro da pasta `ADC-Site`, atualiza a pasta de trabalho e traz o ramo de Fabio:

```bash
git -C ../ctesp-ADC pull
git fetch origin
git switch feature/0.1-criar-o-site
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho. Sem isto, o `verificar.py` não conhece as unidades desta fase |
| `git fetch origin` | Vai ver o que há de novo no GitHub, incluindo o ramo de Fabio. Não mexe nos teus ficheiros |
| `git switch feature/0.1-criar-o-site` | Cria no teu computador uma cópia desse ramo e muda para ela |

**Deves ver** `Switched to a new branch 'feature/0.1-criar-o-site'`.

Agora experimenta:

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

Confirma também:

- O `docusaurus.config.js` tem `baseUrl: '/ADC-Site/'` e `defaultLocale: 'pt-PT'`.
- O `.gitignore` tem as linhas `/node_modules` e `/build`.
- No separador **Files changed** não aparece a pasta `node_modules`.
- Este pull request ainda não tem verificações automáticas (chegam na unidade 0.2). Quando o passo do merge pedir para confirmar o visto verde, avança.

### Passo 4 — Aprova

**a)** Na página do pull request, separador **Files changed**, clica no botão verde **Review changes** (em alguns ecrãs chama-se *Submit review*).

**b)** Escreve o que verificaste, pelas tuas palavras. Por exemplo: que correste a aplicação, o que experimentaste e o que viste.

**c)** Escolhe **Approve** e clica em **Submit review**.

Se encontraste um problema, escolhe **Request changes** em vez de **Approve**, descreve o problema e avisa Fabio. Não avances para o passo seguinte.

### Passo 5 — Junta o pull request ao develop (merge)

**a)** Volta ao separador **Conversation** e desce até ao fundo da página.

**b)** Confirma que as verificações automáticas têm um visto verde.

**c)** O botão verde tem de dizer **Merge pull request**. Se disser *Squash and merge* ou *Rebase and merge*, clica na seta ao lado e escolhe **Create a merge commit**.

**d)** Clica em **Merge pull request** e depois em **Confirm merge**.

**e)** Clica em **Delete branch**. O ramo já não é preciso: os commits ficaram no `develop`.

**Deves ver** o símbolo roxo **Merged** no topo da página. As issues da unidade ficam fechadas sozinhas.

### Passo 6 — Atualiza o teu computador e confirma o resultado

```bash
git switch develop
git pull
git branch -d feature/0.1-criar-o-site
python ../ctesp-ADC/site/verificar.py 0.1
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` com o pull request já junto |
| `git branch -d feature/0.1-criar-o-site` | Apaga a cópia do ramo que criaste para experimentar |
| `python ../ctesp-ADC/site/verificar.py 0.1` | Confirma que o `develop` do repositório oficial ficou igual ao original no fim da unidade 0.1 |

**Deves ver** `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade 0.1.`

Se aparecer `ERRO`, não avancem. Copia a mensagem e passa-a a Fabio, para a enviar ao Claude.

### Passo 7 — Avisa o grupo

Diz a Fabio que o pull request está junto e que já pode arrumar o computador (passo 10 da [página de Fabio](fabio.md)).

A vez seguinte é tua: continua no passo 8.

---

## Fazer a unidade 0.2 — Publicação no GitHub Pages e README

Liga a publicação automática do site no GitHub Pages, faz o GitHub construir o site em cada pull request, e escreve o README, as regras de contribuição e os modelos de issues e de pull requests.

### Passo 8 — Confirma que podes começar

Esta unidade assenta na anterior. O pull request **Criar o site com o Docusaurus** (unidade 0.1) tem de estar junto ao `develop`.

Abre https://github.com/Blive77/ADC-Site/pulls?q=is%3Apr+is%3Amerged e confirma que ele está na lista, com o símbolo roxo **Merged**. Se não estiver, espera: ainda não podes começar.

### Passo 9 — Cria a issue da unidade 0.2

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

### Passo 10 — Atualiza as duas pastas e cria o ramo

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

### Passo 11 — Copia e grava os 3 commits

São 3 commits. Cada um faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.

| Comando | O que faz |
|---|---|
| `python ../ctesp-ADC/site/copiar.py 0.2 1` | Copia para esta pasta os ficheiros do commit 1 da unidade 0.2. Eles estão na pasta `ctesp-ADC/site/fase-0/ficheiros/0.2/commit-1`. Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |
| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |
| `git commit -m "mensagem"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |

Faz um commit de cada vez, pela ordem em que estão aqui. Se o primeiro comando responder com `ERRO`, para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.

Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.

**Commit 1 de 3**

```bash
python ../ctesp-ADC/site/copiar.py 0.2 1
```

**Deves ver** `Copiados 1 ficheiro`: `.github/workflows/publicar.yml`.

```bash
git add -A
git commit -m "ci: publicar o site no GitHub Pages"
```

**Deves ver** uma linha a terminar em `1 file changed, 55 insertions(+)`.

**Commit 2 de 3**

```bash
python ../ctesp-ADC/site/copiar.py 0.2 2
```

**Deves ver** `Copiados 1 ficheiro`: `.github/workflows/verificar.yml`.

```bash
git add -A
git commit -m "ci: construir o site em cada pull request"
```

**Deves ver** uma linha a terminar em `1 file changed, 27 insertions(+)`.

**Commit 3 de 3**

```bash
python ../ctesp-ADC/site/copiar.py 0.2 3
```

**Deves ver** `Copiados 5 ficheiros`: `.github/ISSUE_TEMPLATE/bug.md`, `.github/ISSUE_TEMPLATE/tarefa.md`, `.github/pull_request_template.md`, `CONTRIBUTING.md`, `README.md`.

```bash
git add -A
git commit -m "docs: escrever o README, as regras de contribuição e os modelos"
```

**Deves ver** uma linha a terminar em `5 files changed, 182 insertions(+), 25 deletions(-)`.


### Passo 12 — Confirma que ficou igual ao original

```bash
python ../ctesp-ADC/site/verificar.py 0.2
git log --oneline -3
```

| Comando | O que deves ver |
|---|---|
| `python ../ctesp-ADC/site/verificar.py 0.2` | `Tudo certo: o ramo 'feature/0.2-publicacao' está igual ao original no fim da unidade 0.2.` Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |
| `git log --oneline -3` | Os teus 3 commits, do mais recente para o mais antigo |

A lista do `git log` deve ser esta. No lugar de `xxxxxxx` aparece um código diferente em cada commit, que é a identificação que o Git lhe deu:

```text
xxxxxxx docs: escrever o README, as regras de contribuição e os modelos
xxxxxxx ci: construir o site em cada pull request
xxxxxxx ci: publicar o site no GitHub Pages
```

### Passo 13 — Experimenta o que gravaste

Constrói o site:

```bash
npm ci
npm run build
```

**Deves ver**, no fim, `[SUCCESS] Generated static files in "build".`

Este pull request é o primeiro com a verificação automática: depois de o abrires, a verificação **Verificar o site / Construir o site** aparece no fundo da página e tem de ficar com um visto verde.

### Passo 14 — Envia o ramo para o GitHub

```bash
git push -u origin feature/0.2-publicacao
```

O `push` envia o teu ramo e os teus commits para o repositório oficial no GitHub. O `-u` liga o ramo do teu computador ao do GitHub.

**Deves ver**, perto do fim: `* [new branch]      feature/0.2-publicacao -> feature/0.2-publicacao`.

### Passo 15 — Abre o pull request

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

### Passo 16 — Avisa Ricardo

Diz a Ricardo que o pull request da unidade 0.2 está pronto para rever. A partir daqui é a vez de Ricardo: [página de Ricardo](ricardo.md), passos 1 a 7.

### Passo 17 — Quando Ricardo disser que juntou, arruma o teu computador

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

## O código que gravaste, explicado

Os commits ficam em teu nome, por isso convém saberes explicar o que está neles. Lê com os ficheiros abertos ao lado.

### Unidade 0.2 — Publicação no GitHub Pages e README

- **`.github/workflows/publicar.yml`** é um fluxo do GitHub Actions: uma lista de passos que o GitHub corre sozinho num computador dele. `on: push: branches: [main]` diz quando corre: sempre que o `main` recebe commits, ou seja, em cada release. O trabalho `construir` obtém o código, instala o Node.js 22, instala as dependências com `npm ci`, constrói o site e guarda a pasta `build`. O trabalho `publicar` (`needs: construir`, só corre depois do outro) entrega essa pasta ao GitHub Pages. `permissions` dá ao fluxo autorização para publicar, e `concurrency` impede duas publicações ao mesmo tempo.
- **`.github/workflows/verificar.yml`** corre em cada pull request para o `develop` ou para o `main` e só constrói o site. Como o `docusaurus.config.js` tem `onBrokenLinks: 'throw'`, uma ligação partida faz a verificação ficar vermelha, e o erro é apanhado antes do merge.
- **`README.md`** é a primeira página do repositório: o que é o site, onde está publicado, como o correr no computador, a estrutura das pastas e a equipa. A caixa `> [!IMPORTANT]` é um aviso do GitHub.
- **`CONTRIBUTING.md`** é a forma de trabalhar do grupo: Git Flow, nomes dos ramos, formato das mensagens de commit e passos de uma release. É o mesmo do TP2, adaptado ao site.
- **`.github/ISSUE_TEMPLATE/`** e **`.github/pull_request_template.md`** são os modelos que o GitHub mostra ao criar uma issue ou um pull request.
