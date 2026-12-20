# Fase 0 — Passo a passo de Ricardo

Esta página tem tudo o que **Ricardo** faz na Fase 0 (Arranque), por ordem. Cada passo diz o que fazer, onde, e o que deves ver no fim. Não saltes passos e não avances se o resultado não for o esperado.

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
| 8 a 14 | Rever e juntar a unidade 0.2 (de Fabio) | Quando Fabio avisar |
| 15 a 23 | Preparar a release v0.1.0 | A seguir ao teu passo anterior |
| 24 a 29 | Publicar a release v0.1.0 e pedir o regresso ao develop | Quando Fabio avisar |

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

Diz também a Fabio que já pode avançar ([página de Fabio](fabio.md), passos 11 a 20).

---

## Rever e juntar a unidade 0.2 — Publicação no GitHub Pages e README

Quem fez: Fabio. Tu confirmas que funciona e juntas o trabalho ao `develop`.

### Passo 8 — Abre o pull request de Fabio

Faz este passo quando Fabio te avisar que o pull request da unidade 0.2 está pronto.

Abre https://github.com/Blive77/ADC-Site/pulls e clica em **Publicação no GitHub Pages e README**.

### Passo 9 — Lê as alterações

Clica no separador **Files changed**. A verde estão as linhas acrescentadas e a vermelho as retiradas.

Não precisas de perceber todas as linhas. Percorre os ficheiros e confirma que correspondem ao que a descrição do pull request diz. Se tiveres uma dúvida sobre uma linha, passa o rato por cima do número da linha, clica no `+` azul e escreve a pergunta.

### Passo 10 — Experimenta no teu computador

No terminal, dentro da pasta `ADC-Site`, atualiza a pasta de trabalho e traz o ramo de Fabio:

```bash
git -C ../ctesp-ADC pull
git fetch origin
git switch feature/0.2-publicacao
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho. Sem isto, o `verificar.py` não conhece as unidades desta fase |
| `git fetch origin` | Vai ver o que há de novo no GitHub, incluindo o ramo de Fabio. Não mexe nos teus ficheiros |
| `git switch feature/0.2-publicacao` | Cria no teu computador uma cópia desse ramo e muda para ela |

**Deves ver** `Switched to a new branch 'feature/0.2-publicacao'`.

Agora experimenta:

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

Constrói o site:

```bash
npm ci
npm run build
```

**Deves ver**, no fim, `[SUCCESS] Generated static files in "build".`

Este pull request é o primeiro com a verificação automática: depois de o abrires, a verificação **Verificar o site / Construir o site** aparece no fundo da página e tem de ficar com um visto verde.

Confirma também:

- No separador **Checks** do pull request, a verificação **Construir o site** tem um visto verde.
- O README abre bem: no separador **Files changed**, clica nos três pontos **…** do `README.md` e em **View file**. A caixa **Important** aparece no topo.

### Passo 11 — Aprova

**a)** Na página do pull request, separador **Files changed**, clica no botão verde **Review changes** (em alguns ecrãs chama-se *Submit review*).

**b)** Escreve o que verificaste, pelas tuas palavras. Por exemplo: que correste a aplicação, o que experimentaste e o que viste.

**c)** Escolhe **Approve** e clica em **Submit review**.

Se encontraste um problema, escolhe **Request changes** em vez de **Approve**, descreve o problema e avisa Fabio. Não avances para o passo seguinte.

### Passo 12 — Junta o pull request ao develop (merge)

**a)** Volta ao separador **Conversation** e desce até ao fundo da página.

**b)** Confirma que as verificações automáticas têm um visto verde.

**c)** O botão verde tem de dizer **Merge pull request**. Se disser *Squash and merge* ou *Rebase and merge*, clica na seta ao lado e escolhe **Create a merge commit**.

**d)** Clica em **Merge pull request** e depois em **Confirm merge**.

**e)** Clica em **Delete branch**. O ramo já não é preciso: os commits ficaram no `develop`.

**Deves ver** o símbolo roxo **Merged** no topo da página. As issues da unidade ficam fechadas sozinhas.

### Passo 13 — Atualiza o teu computador e confirma o resultado

```bash
git switch develop
git pull
git branch -d feature/0.2-publicacao
python ../ctesp-ADC/site/verificar.py 0.2
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` com o pull request já junto |
| `git branch -d feature/0.2-publicacao` | Apaga a cópia do ramo que criaste para experimentar |
| `python ../ctesp-ADC/site/verificar.py 0.2` | Confirma que o `develop` do repositório oficial ficou igual ao original no fim da unidade 0.2 |

**Deves ver** `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade 0.2.`

Se aparecer `ERRO`, não avancem. Copia a mensagem e passa-a a Fabio, para a enviar ao Claude.

### Passo 14 — Avisa o grupo

Diz a Fabio que o pull request está junto e que já pode arrumar o computador (passo 20 da [página de Fabio](fabio.md)).

A vez seguinte é tua: continua no passo 15.

---

## Preparar a release v0.1.0

Fecha a Fase 0 com a versão 0.1.0: sobe o número da versão, cria o registo de alterações e atualiza o README. Esta unidade vai para o `main`, e é o merge no `main` que publica o site pela primeira vez.

### Passo 15 — Confirma que podes começar

Esta unidade assenta na anterior. O pull request **Publicação no GitHub Pages e README** (unidade 0.2) tem de estar junto ao `develop`.

Abre https://github.com/Blive77/ADC-Site/pulls?q=is%3Apr+is%3Amerged e confirma que ele está na lista, com o símbolo roxo **Merged**. Se não estiver, espera: ainda não podes começar.

### Passo 16 — Cria a issue da unidade 0.3

A issue é o registo, no GitHub, do trabalho que vai ser feito. Um pull request fecha-a sozinho mais à frente.

**a)** Abre https://github.com/Blive77/ADC-Site/issues e clica no botão verde **New issue**. Se aparecer uma lista de modelos, escolhe **Tarefa**.

**b)** No campo do título, apaga o que lá estiver e cola:

```text
[0.3] Release v0.1.0
```

**c)** Na caixa grande de texto, apaga o que lá estiver e cola:

```markdown
## Objetivo

Publicar a versão 0.1.0 do site.

## O que inclui

- [ ] Versão 0.1.0 no `package.json`
- [ ] Registo de alterações (`CHANGELOG.md`)
- [ ] README com a tabela de versões
- [ ] Pull request para `main`, que publica o site
- [ ] Tag e release `v0.1.0` no GitHub
- [ ] `main` de volta ao `develop`
```

**d)** Na coluna da direita, escolhe:

- **Assignees:** tu (clica em *assign yourself*)
- **Labels:** `tarefa`
- **Milestone:** `Fase 0 — Arranque`

**e)** Clica no botão verde **Create** (em alguns ecrãs chama-se *Submit new issue*).

**f)** Repara no número que aparece a seguir ao título, por exemplo `#40`. Aponta-o: vais precisar dele mais à frente.

### Passo 17 — Atualiza as duas pastas e cria o ramo

No terminal, dentro da pasta `ADC-Site`:

```bash
git -C ../ctesp-ADC pull
git switch develop
git pull
git switch -c release/v0.1.0
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho, sem saíres da pasta onde estás. É de lá que vais copiar os ficheiros |
| `git switch develop` | Muda para o ramo `develop` do repositório oficial |
| `git pull` | Atualiza o teu `develop` com o que o grupo já juntou no GitHub |
| `git switch -c release/v0.1.0` | Cria um ramo novo a partir do `develop` e muda para ele. É neste ramo que vais trabalhar |

**Deves ver**, na última linha: `Switched to a new branch 'release/v0.1.0'`.

**Se em vez disso aparecer** `fatal: a branch named 'release/v0.1.0' already exists`, já tinhas criado este ramo noutra altura (por exemplo, antes de a unidade anterior estar junta). Continuas no `develop`, já atualizado. Vê se o ramo antigo tem commits:

```bash
git log --oneline develop..release/v0.1.0
```

- **Se não aparecer nenhuma linha**, o ramo antigo está vazio. Apaga-o e cria-o outra vez, a partir do `develop` atualizado:

```bash
git branch -D release/v0.1.0
git switch -c release/v0.1.0
```

  **Deves ver** `Deleted branch release/v0.1.0 (was ...)` e depois `Switched to a new branch 'release/v0.1.0'`.
- **Se aparecerem linhas**, são commits que já gravaste. Não apagues nada: muda para o ramo com `git switch release/v0.1.0` e continua no passo seguinte. Se o `copiar.py` responder com `ERRO`, avisa o grupo antes de mexer em mais alguma coisa.

### Passo 18 — Copia e grava o commit

É um só commit. Faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.

| Comando | O que faz |
|---|---|
| `python ../ctesp-ADC/site/copiar.py 0.3 1` | Copia para esta pasta os ficheiros do commit 1 da unidade 0.3. Eles estão na pasta `ctesp-ADC/site/fase-0/ficheiros/0.3/commit-1`. Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |
| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |
| `git commit -m "mensagem"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |

Se o primeiro comando responder com `ERRO`, para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.

Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.

```bash
python ../ctesp-ADC/site/copiar.py 0.3 1
```

**Deves ver** `Copiados 4 ficheiros`: `CHANGELOG.md`, `README.md`, `package-lock.json`, `package.json`.

```bash
git add -A
git commit -m "chore(release): preparar a versão 0.1.0"
```

**Deves ver** uma linha a terminar em `4 files changed, 27 insertions(+), 3 deletions(-)`.


### Passo 19 — Confirma que ficou igual ao original

```bash
python ../ctesp-ADC/site/verificar.py 0.3
git log --oneline -1
```

| Comando | O que deves ver |
|---|---|
| `python ../ctesp-ADC/site/verificar.py 0.3` | `Tudo certo: o ramo 'release/v0.1.0' está igual ao original no fim da unidade 0.3.` Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |
| `git log --oneline -1` | O teu commit |

O `git log` deve mostrar esta linha. No lugar de `xxxxxxx` aparece um código, que é a identificação que o Git deu ao commit:

```text
xxxxxxx chore(release): preparar a versão 0.1.0
```

### Passo 20 — Experimenta o que gravaste

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

```bash
npm ci
npm run build
```

**Deves ver**, no fim, `[SUCCESS] Generated static files in "build".`

### Passo 21 — Envia o ramo para o GitHub

```bash
git push -u origin release/v0.1.0
```

O `push` envia o teu ramo e os teus commits para o repositório oficial no GitHub. O `-u` liga o ramo do teu computador ao do GitHub.

**Deves ver**, perto do fim: `* [new branch]      release/v0.1.0 -> release/v0.1.0`.

### Passo 22 — Abre o pull request

O pull request é o pedido para juntar o teu ramo ao `main`. É nele que Fabio vai rever o teu trabalho.

**a)** Abre este link, que já traz o destino e o ramo escolhidos: https://github.com/Blive77/ADC-Site/compare/main...release/v0.1.0?expand=1

**b)** Confirma, no topo, que está **base: main** e **compare: release/v0.1.0**. O link do ponto a) já abre com o `main` escolhido. Se estiver **base: develop**, clica aí e escolhe `main`. Uma release vai para o `main`, que é o ramo das versões entregues.

**c)** No título, cola:

```text
Release v0.1.0
```

**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. Não é preciso trocar nada:

```markdown
## O que muda

Prepara a versão 0.1.0 do site.

- Versão passa de 0.0.0 para 0.1.0
- `CHANGELOG.md` com a secção da versão 0.1.0
- README com a tabela de versões

Este pull request vai para o `main`. Depois do merge, o fluxo *Publicar o site* publica o site no GitHub Pages. A issue da release é fechada pelo pull request que leva a release de volta ao `develop`.

## Como testar

1. `npm run build` termina com `[SUCCESS]`
```

**e)** Na coluna da direita, escolhe:

- **Reviewers:** Fabio (no GitHub, `blive77`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 0 — Arranque`

**f)** Clica no botão verde **Create pull request**.

**g)** No fundo da página aparecem as verificações automáticas (*Verificar o site / Construir o site*). Espera um ou dois minutos até ficarem com um visto verde.

**h)** Confirma o destino. Por baixo do título do pull request tem de estar escrito `... wants to merge 1 commit into main from release/v0.1.0`. Se disser `into develop`, **não avises ninguém ainda**: clica em **Edit**, à direita do título, clica em **base: develop**, escolhe `main`, confirma em **Change base** e clica em **Save**.

### Passo 23 — Avisa Fabio

Diz a Fabio que o pull request da release v0.1.0 está pronto para rever. A partir daqui é a vez de Fabio: [página de Fabio](fabio.md), passos 21 a 28.

---

## Publicar a release v0.1.0 e pedir o regresso ao develop

Com a release no `main`, falta marcá-la com uma tag e levar os commits dela de volta ao `develop`.

### Passo 24 — Confirma que o main já tem a versão 0.1.0

Faz este passo quando Fabio te avisar que a release está no `main`.

A tag vai ser criada no `main`. Se o `main` ainda não tiver a versão nova, a tag fica a marcar o código da versão anterior.

Abre https://github.com/Blive77/ADC-Site/blob/main/package.json

**Deves ver** a linha `"version": "0.1.0",`.

Se vires outra versão, **não publiques a release**. O pull request foi junto ao `develop` em vez do `main`. Avisa Fabio e corrijam assim: abre https://github.com/Blive77/ADC-Site/compare/main...develop?expand=1, cria um pull request com o título `Release v0.1.0`, Fabio aprova e junta, e só depois voltas a este passo.

### Passo 25 — Publica a release v0.1.0 no GitHub

Publicar a release cria a **tag**, uma etiqueta que marca para sempre o commit desta versão.

**a)** Abre https://github.com/Blive77/ADC-Site/releases/new

**b)** Clica em **Choose a tag**, escreve `v0.1.0` e clica em **Create new tag: v0.1.0 on publish**.

**c)** Em **Target**, escolhe `main`.

**d)** Em **Release title**, cola:

```text
v0.1.0 — Arranque
```

**e)** Na caixa de texto, cola:

```markdown
## Arranque

Primeira versão do site **Gestão de Campanhas**, publicada em https://blive77.github.io/ADC-Site/

### Acrescentado

- Site criado com o Docusaurus 3, configurado em português de Portugal
- Logótipo, ícone e cores do site
- Primeira página do guia e primeiro artigo do blog
- Publicação automática no GitHub Pages quando o `main` recebe uma versão nova
- Construção do site em cada pull request
- README, regras de contribuição e modelos de issues e de pull requests

O detalhe está no `CHANGELOG.md`.
```

**f)** Clica em **Publish release**.

**Deves ver** a página da release, e a tag `v0.1.0` em https://github.com/Blive77/ADC-Site/tags. Na linha da tag aparece o commit `Merge pull request ... from .../release/v0.1.0`. Se aparecer outro commit, o **Target** ficou errado: avisa o grupo antes de continuar.

### Passo 26 — Abre o pull request que leva a release para o develop

A release está no `main`, mas o `develop` ainda não tem os commits dela (a versão nova e o registo de alterações). Este pull request leva-os para lá, para os dois ramos ficarem alinhados.

**a)** Abre https://github.com/Blive77/ADC-Site/compare/develop...main

**b)** Confirma, no topo, que está **base: develop** e **compare: main**, e clica em **Create pull request**.

**c)** No título, cola:

```text
Juntar a release v0.1.0 ao develop
```

**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. Troca `#N` pelo número da issue da release, que apontaste no início:

```markdown
## O que muda

Traz para o `develop` os commits da release v0.1.0, que já estão no `main`: a versão nova, o registo de alterações e o README.

Closes #N
```

**e)** Na coluna da direita, escolhe:

- **Reviewers:** Fabio (no GitHub, `blive77`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 0 — Arranque`

**f)** Clica em **Create pull request**.

### Passo 27 — Avisa Fabio

Diz a Fabio que o pull request que leva a release v0.1.0 para o `develop` está aberto. A partir daqui é a vez de Fabio: [página de Fabio](fabio.md), passos 29 a 32.

### Passo 28 — Quando Fabio disser que juntou, arruma o teu computador

```bash
git switch develop
git pull
git branch -d release/v0.1.0
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` já com o teu trabalho junto |
| `git branch -d release/v0.1.0` | Apaga o ramo do teu computador. Já não é preciso: os commits estão no `develop` |

### Passo 29 — Fecha a milestone da fase

Faz este passo depois de Fabio juntar o último pull request. Nessa altura a issue da release já está fechada, e a milestone fica com todas as issues fechadas.

**a)** Abre https://github.com/Blive77/ADC-Site/milestones

**b)** Na linha `Fase 0 — Arranque`, confirma que a barra está a 100% e clica em **Close**.

Se a barra não estiver a 100%, clica no nome da milestone para ver que issues estão abertas. Uma issue fica aberta quando o pull request dela foi junto sem `Closes #número`. Para a fechar à mão, abre a issue, escreve na caixa de comentário `Resolvida pelo pull request #N` (com o número do pull request) e clica em **Close with comment**. Depois volta a este passo.

---

## O código que gravaste, explicado

Os commits ficam em teu nome, por isso convém saberes explicar o que está neles. Lê com os ficheiros abertos ao lado.

### Unidade 0.3 — Release v0.1.0

- **`package.json` e `package-lock.json`**: a versão passa para `0.1.0`. O comando `npm version 0.1.0 --no-git-tag-version` muda os dois ficheiros de uma vez.
- **`CHANGELOG.md`** é o registo de alterações: uma secção por versão, com o que foi acrescentado.
- **`README.md`** ganha a tabela de versões.
- **O caminho de uma release** é o mesmo do TP2: o pull request do ramo `release/v0.1.0` para o `main`; a publicação da release, que cria a tag no `main`; o pull request do `main` para o `develop`; e o fecho da milestone. A diferença é que aqui o merge no `main` também publica o site: o fluxo *Publicar o site* arranca sozinho.
