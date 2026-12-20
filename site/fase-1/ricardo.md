# Fase 1 — Passo a passo de Ricardo

Esta página tem tudo o que **Ricardo** faz na Fase 1 (Conteúdo e entrega), por ordem. Cada passo diz o que fazer, onde, e o que deves ver no fim. Não saltes passos e não avances se o resultado não for o esperado.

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
| 1 a 7 | Rever e juntar a unidade 1.1 (de Fabio) | Quando Fabio avisar |
| 8 a 17 | Fazer a unidade 1.2 — Página inicial e calculadora de métricas | A seguir ao teu passo anterior |
| 18 a 27 | Fazer a unidade 1.3 — Blog e página Sobre nós | Quando Fabio avisar |
| 28 a 36 | Preparar a release v1.0.0 | Quando Fabio avisar |
| 37 a 42 | Publicar a release v1.0.0 e pedir o regresso ao develop | Quando Fabio avisar |

---

## Rever e juntar a unidade 1.1 — Guia da gestão de campanhas

Quem fez: Fabio. Tu confirmas que funciona e juntas o trabalho ao `develop`.

### Passo 1 — Abre o pull request de Fabio

Faz este passo quando Fabio te avisar que o pull request da unidade 1.1 está pronto.

Abre https://github.com/Blive77/ADC-Site/pulls e clica em **Guia da gestão de campanhas**.

### Passo 2 — Lê as alterações

Clica no separador **Files changed**. A verde estão as linhas acrescentadas e a vermelho as retiradas.

Não precisas de perceber todas as linhas. Percorre os ficheiros e confirma que correspondem ao que a descrição do pull request diz. Se tiveres uma dúvida sobre uma linha, passa o rato por cima do número da linha, clica no `+` azul e escreve a pergunta.

### Passo 3 — Experimenta no teu computador

No terminal, dentro da pasta `ADC-Site`, atualiza a pasta de trabalho e traz o ramo de Fabio:

```bash
git -C ../ctesp-ADC pull
git fetch origin
git switch feature/1.1-guia
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho. Sem isto, o `verificar.py` não conhece as unidades desta fase |
| `git fetch origin` | Vai ver o que há de novo no GitHub, incluindo o ramo de Fabio. Não mexe nos teus ficheiros |
| `git switch feature/1.1-guia` | Cria no teu computador uma cópia desse ramo e muda para ela |

**Deves ver** `Switched to a new branch 'feature/1.1-guia'`.

Agora experimenta:

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

Instala as dependências (esta unidade acrescenta uma) e arranca o site:

```bash
npm ci
npm start
```

Abre http://localhost:3000/ADC-Site/guia/intro e confirma:

- o menu lateral tem **Introdução**, **O que é uma campanha**, **Ciclo de vida**, **Planear**, **Executar e medir**, **Glossário** e **A nossa aplicação**;
- em **Ciclo de vida** aparece um diagrama com as etapas, de cima para baixo;
- em **Planear → Canais** há separadores (*Redes sociais*, *Pesquisa*, *Email*, *Exterior*) que mudam o texto;
- em **Planear → Objetivos e público-alvo**, a linha *Exemplo de persona: a Marta* abre e fecha;
- em **Executar e medir → Métricas**, no fim da página, há uma nota de rodapé.

Para parar o site, carrega em **Ctrl+C** no terminal.

Confirma também:

- O `package.json` tem a linha `"@docusaurus/theme-mermaid": "3.10.2"`.
- Em **Files changed** aparecem as pastas `docs/planear` e `docs/executar-e-medir`, cada uma com um `_category_.json`.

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
git branch -d feature/1.1-guia
python ../ctesp-ADC/site/verificar.py 1.1
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` com o pull request já junto |
| `git branch -d feature/1.1-guia` | Apaga a cópia do ramo que criaste para experimentar |
| `python ../ctesp-ADC/site/verificar.py 1.1` | Confirma que o `develop` do repositório oficial ficou igual ao original no fim da unidade 1.1 |

**Deves ver** `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade 1.1.`

Se aparecer `ERRO`, não avancem. Copia a mensagem e passa-a a Fabio, para a enviar ao Claude.

### Passo 7 — Avisa o grupo

Diz a Fabio que o pull request está junto e que já pode arrumar o computador (passo 10 da [página de Fabio](fabio.md)).

A vez seguinte é tua: continua no passo 8.

---

## Fazer a unidade 1.2 — Página inicial e calculadora de métricas

Completa a página inicial, com as três etapas de uma campanha e uma faixa sobre a nossa aplicação, e cria a calculadora de métricas, uma página interativa que calcula o CTR, o CPC, o CPM, a taxa de conversão, o CPA, o ROI e o ROAS.

### Passo 8 — Confirma que podes começar

Esta unidade assenta na anterior. O pull request **Guia da gestão de campanhas** (unidade 1.1) tem de estar junto ao `develop`.

Abre https://github.com/Blive77/ADC-Site/pulls?q=is%3Apr+is%3Amerged e confirma que ele está na lista, com o símbolo roxo **Merged**. Se não estiver, espera: ainda não podes começar.

### Passo 9 — Cria a issue da unidade 1.2

A issue é o registo, no GitHub, do trabalho que vai ser feito. Um pull request fecha-a sozinho mais à frente.

**a)** Abre https://github.com/Blive77/ADC-Site/issues e clica no botão verde **New issue**. Se aparecer uma lista de modelos, escolhe **Tarefa**.

**b)** No campo do título, apaga o que lá estiver e cola:

```text
[1.2] Página inicial e calculadora de métricas
```

**c)** Na caixa grande de texto, apaga o que lá estiver e cola:

```markdown
## Objetivo

Tornar a página inicial mais completa e criar uma página interativa: a calculadora de métricas.

## O que inclui

- [ ] Cartões com as três etapas de uma campanha na página inicial
- [ ] Faixa sobre a aplicação do TP2 na página inicial
- [ ] Calculadora de métricas
- [ ] Ligações para a calculadora no menu, no rodapé, na página inicial e na página Métricas
```

**d)** Na coluna da direita, escolhe:

- **Assignees:** tu (clica em *assign yourself*)
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**e)** Clica no botão verde **Create** (em alguns ecrãs chama-se *Submit new issue*).

**f)** Repara no número que aparece a seguir ao título, por exemplo `#40`. Aponta-o: vais precisar dele mais à frente.

### Passo 10 — Atualiza as duas pastas e cria o ramo

No terminal, dentro da pasta `ADC-Site`:

```bash
git -C ../ctesp-ADC pull
git switch develop
git pull
git switch -c feature/1.2-pagina-inicial-e-calculadora
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho, sem saíres da pasta onde estás. É de lá que vais copiar os ficheiros |
| `git switch develop` | Muda para o ramo `develop` do repositório oficial |
| `git pull` | Atualiza o teu `develop` com o que o grupo já juntou no GitHub |
| `git switch -c feature/1.2-pagina-inicial-e-calculadora` | Cria um ramo novo a partir do `develop` e muda para ele. É neste ramo que vais trabalhar |

**Deves ver**, na última linha: `Switched to a new branch 'feature/1.2-pagina-inicial-e-calculadora'`.

**Se em vez disso aparecer** `fatal: a branch named 'feature/1.2-pagina-inicial-e-calculadora' already exists`, já tinhas criado este ramo noutra altura (por exemplo, antes de a unidade anterior estar junta). Continuas no `develop`, já atualizado. Vê se o ramo antigo tem commits:

```bash
git log --oneline develop..feature/1.2-pagina-inicial-e-calculadora
```

- **Se não aparecer nenhuma linha**, o ramo antigo está vazio. Apaga-o e cria-o outra vez, a partir do `develop` atualizado:

```bash
git branch -D feature/1.2-pagina-inicial-e-calculadora
git switch -c feature/1.2-pagina-inicial-e-calculadora
```

  **Deves ver** `Deleted branch feature/1.2-pagina-inicial-e-calculadora (was ...)` e depois `Switched to a new branch 'feature/1.2-pagina-inicial-e-calculadora'`.
- **Se aparecerem linhas**, são commits que já gravaste. Não apagues nada: muda para o ramo com `git switch feature/1.2-pagina-inicial-e-calculadora` e continua no passo seguinte. Se o `copiar.py` responder com `ERRO`, avisa o grupo antes de mexer em mais alguma coisa.

### Passo 11 — Copia e grava o commit

É um só commit. Faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.

| Comando | O que faz |
|---|---|
| `python ../ctesp-ADC/site/copiar.py 1.2 1` | Copia para esta pasta os ficheiros do commit 1 da unidade 1.2. Eles estão na pasta `ctesp-ADC/site/fase-1/ficheiros/1.2/commit-1`. Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |
| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |
| `git commit -m "mensagem"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |

Se o primeiro comando responder com `ERRO`, para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.

Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.

```bash
python ../ctesp-ADC/site/copiar.py 1.2 1
```

**Deves ver** `Copiados 9 ficheiros`: `docs/executar-e-medir/metricas.md`, `docusaurus.config.js`, `src/components/Calculadora/index.js`, `src/components/Calculadora/styles.module.css`, `src/components/Etapas/index.js`, `src/components/Etapas/styles.module.css`, `src/pages/calculadora.mdx`, `src/pages/index.js`, `src/pages/index.module.css`.

```bash
git add -A
git commit -m "feat: completar a página inicial e criar a calculadora de métricas"
```

**Deves ver** uma linha a terminar em `9 files changed, 357 insertions(+)`.


### Passo 12 — Confirma que ficou igual ao original

```bash
python ../ctesp-ADC/site/verificar.py 1.2
git log --oneline -1
```

| Comando | O que deves ver |
|---|---|
| `python ../ctesp-ADC/site/verificar.py 1.2` | `Tudo certo: o ramo 'feature/1.2-pagina-inicial-e-calculadora' está igual ao original no fim da unidade 1.2.` Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |
| `git log --oneline -1` | O teu commit |

O `git log` deve mostrar esta linha. No lugar de `xxxxxxx` aparece um código, que é a identificação que o Git deu ao commit:

```text
xxxxxxx feat: completar a página inicial e criar a calculadora de métricas
```

### Passo 13 — Experimenta o que gravaste

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

```bash
npm ci
npm start
```

Abre http://localhost:3000/ADC-Site/ e confirma:

- por baixo da faixa laranja aparecem três cartões: **Planear**, **Criar** e **Medir**. Cada um abre a página do guia respetiva;
- mais abaixo, a faixa **Do guia à prática** com o botão **Conhecer a aplicação**;
- no topo, o menu tem **Calculadora**.

Abre a **Calculadora**. Com os valores iniciais, a linha do **ROAS** mostra `9,1` e a do **CPA** mostra `3,85 €`. Muda os **Cliques** para `0`: o CPC e a taxa de conversão passam a `—`. Clica em **Repor o exemplo**.

Para parar o site, carrega em **Ctrl+C** no terminal.

### Passo 14 — Envia o ramo para o GitHub

```bash
git push -u origin feature/1.2-pagina-inicial-e-calculadora
```

O `push` envia o teu ramo e os teus commits para o repositório oficial no GitHub. O `-u` liga o ramo do teu computador ao do GitHub.

**Deves ver**, perto do fim: `* [new branch]      feature/1.2-pagina-inicial-e-calculadora -> feature/1.2-pagina-inicial-e-calculadora`.

### Passo 15 — Abre o pull request

O pull request é o pedido para juntar o teu ramo ao `develop`. É nele que Fabio vai rever o teu trabalho.

**a)** Abre este link, que já traz o destino e o ramo escolhidos: https://github.com/Blive77/ADC-Site/compare/develop...feature/1.2-pagina-inicial-e-calculadora?expand=1

**b)** Confirma, no topo, que está **base: develop** e **compare: feature/1.2-pagina-inicial-e-calculadora**. Se a base for `main`, clica aí e escolhe `develop`.

**c)** No título, cola:

```text
Página inicial e calculadora de métricas
```

**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. Troca `#N` pelo número da issue que apontaste:

```markdown
## O que muda

- Página inicial com três cartões (Planear, Criar, Medir) e uma faixa sobre a aplicação do TP2
- Página `/calculadora`, com um componente React que calcula as métricas de uma campanha
- Ligações para a calculadora no menu do topo, no rodapé, na página inicial e na página Métricas

Closes #N

## Como testar

1. `npm ci`
2. `npm start` e abrir http://localhost:3000/ADC-Site/
3. Abrir a calculadora e mudar os valores
```

**e)** Na coluna da direita, escolhe:

- **Reviewers:** Fabio (no GitHub, `blive77`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**f)** Clica no botão verde **Create pull request**.

**g)** No fundo da página aparecem as verificações automáticas (*Verificar o site / Construir o site*). Espera um ou dois minutos até ficarem com um visto verde.

### Passo 16 — Avisa Fabio

Diz a Fabio que o pull request da unidade 1.2 está pronto para rever. A partir daqui é a vez de Fabio: [página de Fabio](fabio.md), passos 11 a 17.

### Passo 17 — Quando Fabio disser que juntou, arruma o teu computador

```bash
git switch develop
git pull
git branch -d feature/1.2-pagina-inicial-e-calculadora
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` já com o teu trabalho junto |
| `git branch -d feature/1.2-pagina-inicial-e-calculadora` | Apaga o ramo do teu computador. Já não é preciso: os commits estão no `develop` |

---

## Fazer a unidade 1.3 — Blog e página Sobre nós

Escreve dois artigos no blog (os cinco erros que estragam uma campanha e um estudo de caso, com diagramas) e cria a página Sobre nós, com a equipa e a forma como o site foi feito.

### Passo 18 — Confirma que podes começar

Esta unidade assenta na anterior. O pull request **Página inicial e calculadora de métricas** (unidade 1.2) tem de estar junto ao `develop`.

Abre https://github.com/Blive77/ADC-Site/pulls?q=is%3Apr+is%3Amerged e confirma que ele está na lista, com o símbolo roxo **Merged**. Se não estiver, espera: ainda não podes começar.

### Passo 19 — Cria a issue da unidade 1.3

A issue é o registo, no GitHub, do trabalho que vai ser feito. Um pull request fecha-a sozinho mais à frente.

**a)** Abre https://github.com/Blive77/ADC-Site/issues e clica no botão verde **New issue**. Se aparecer uma lista de modelos, escolhe **Tarefa**.

**b)** No campo do título, apaga o que lá estiver e cola:

```text
[1.3] Blog e página Sobre nós
```

**c)** Na caixa grande de texto, apaga o que lá estiver e cola:

```markdown
## Objetivo

Completar o blog e apresentar a equipa.

## O que inclui

- [ ] Etiquetas novas no blog
- [ ] Artigo "Cinco erros que estragam uma campanha"
- [ ] Artigo "Estudo de caso: os cabazes de Natal", com diagramas
- [ ] Página Sobre nós, com ligação no menu e no rodapé
```

**d)** Na coluna da direita, escolhe:

- **Assignees:** tu (clica em *assign yourself*)
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**e)** Clica no botão verde **Create** (em alguns ecrãs chama-se *Submit new issue*).

**f)** Repara no número que aparece a seguir ao título, por exemplo `#40`. Aponta-o: vais precisar dele mais à frente.

### Passo 20 — Atualiza as duas pastas e cria o ramo

No terminal, dentro da pasta `ADC-Site`:

```bash
git -C ../ctesp-ADC pull
git switch develop
git pull
git switch -c feature/1.3-blog-e-sobre-nos
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho, sem saíres da pasta onde estás. É de lá que vais copiar os ficheiros |
| `git switch develop` | Muda para o ramo `develop` do repositório oficial |
| `git pull` | Atualiza o teu `develop` com o que o grupo já juntou no GitHub |
| `git switch -c feature/1.3-blog-e-sobre-nos` | Cria um ramo novo a partir do `develop` e muda para ele. É neste ramo que vais trabalhar |

**Deves ver**, na última linha: `Switched to a new branch 'feature/1.3-blog-e-sobre-nos'`.

**Se em vez disso aparecer** `fatal: a branch named 'feature/1.3-blog-e-sobre-nos' already exists`, já tinhas criado este ramo noutra altura (por exemplo, antes de a unidade anterior estar junta). Continuas no `develop`, já atualizado. Vê se o ramo antigo tem commits:

```bash
git log --oneline develop..feature/1.3-blog-e-sobre-nos
```

- **Se não aparecer nenhuma linha**, o ramo antigo está vazio. Apaga-o e cria-o outra vez, a partir do `develop` atualizado:

```bash
git branch -D feature/1.3-blog-e-sobre-nos
git switch -c feature/1.3-blog-e-sobre-nos
```

  **Deves ver** `Deleted branch feature/1.3-blog-e-sobre-nos (was ...)` e depois `Switched to a new branch 'feature/1.3-blog-e-sobre-nos'`.
- **Se aparecerem linhas**, são commits que já gravaste. Não apagues nada: muda para o ramo com `git switch feature/1.3-blog-e-sobre-nos` e continua no passo seguinte. Se o `copiar.py` responder com `ERRO`, avisa o grupo antes de mexer em mais alguma coisa.

### Passo 21 — Copia e grava o commit

É um só commit. Faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.

| Comando | O que faz |
|---|---|
| `python ../ctesp-ADC/site/copiar.py 1.3 1` | Copia para esta pasta os ficheiros do commit 1 da unidade 1.3. Eles estão na pasta `ctesp-ADC/site/fase-1/ficheiros/1.3/commit-1`. Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |
| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |
| `git commit -m "mensagem"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |

Se o primeiro comando responder com `ERRO`, para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.

Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.

```bash
python ../ctesp-ADC/site/copiar.py 1.3 1
```

**Deves ver** `Copiados 5 ficheiros`: `blog/2026-12-20-campanha-de-natal.md`, `blog/2026-12-20-cinco-erros.md`, `blog/tags.yml`, `docusaurus.config.js`, `src/pages/sobre.md`.

```bash
git add -A
git commit -m "docs: escrever dois artigos no blog e a página Sobre nós"
```

**Deves ver** uma linha a terminar em `5 files changed, 174 insertions(+)`.


### Passo 22 — Confirma que ficou igual ao original

```bash
python ../ctesp-ADC/site/verificar.py 1.3
git log --oneline -1
```

| Comando | O que deves ver |
|---|---|
| `python ../ctesp-ADC/site/verificar.py 1.3` | `Tudo certo: o ramo 'feature/1.3-blog-e-sobre-nos' está igual ao original no fim da unidade 1.3.` Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |
| `git log --oneline -1` | O teu commit |

O `git log` deve mostrar esta linha. No lugar de `xxxxxxx` aparece um código, que é a identificação que o Git deu ao commit:

```text
xxxxxxx docs: escrever dois artigos no blog e a página Sobre nós
```

### Passo 23 — Experimenta o que gravaste

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

```bash
npm ci
npm start
```

Abre http://localhost:3000/ADC-Site/blog e confirma:

- aparecem três artigos, cada um com o autor e as etiquetas;
- no artigo **Estudo de caso: os cabazes de Natal** aparecem um gráfico circular com a divisão do budget e um calendário;
- ao clicar numa etiqueta (por exemplo **Dicas**), aparece a lista dos artigos com essa etiqueta.

No topo, à direita, clica em **Sobre nós** e confirma que aparece a tabela da equipa.

Para parar o site, carrega em **Ctrl+C** no terminal.

### Passo 24 — Envia o ramo para o GitHub

```bash
git push -u origin feature/1.3-blog-e-sobre-nos
```

O `push` envia o teu ramo e os teus commits para o repositório oficial no GitHub. O `-u` liga o ramo do teu computador ao do GitHub.

**Deves ver**, perto do fim: `* [new branch]      feature/1.3-blog-e-sobre-nos -> feature/1.3-blog-e-sobre-nos`.

### Passo 25 — Abre o pull request

O pull request é o pedido para juntar o teu ramo ao `develop`. É nele que Fabio vai rever o teu trabalho.

**a)** Abre este link, que já traz o destino e o ramo escolhidos: https://github.com/Blive77/ADC-Site/compare/develop...feature/1.3-blog-e-sobre-nos?expand=1

**b)** Confirma, no topo, que está **base: develop** e **compare: feature/1.3-blog-e-sobre-nos**. Se a base for `main`, clica aí e escolhe `develop`.

**c)** No título, cola:

```text
Blog e página Sobre nós
```

**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. Troca `#N` pelo número da issue que apontaste:

```markdown
## O que muda

- Quatro etiquetas novas no blog: Dicas, Planeamento, Métricas e Estudo de caso
- Artigo "Cinco erros que estragam uma campanha"
- Artigo "Estudo de caso: os cabazes de Natal", com um gráfico circular e um calendário em Mermaid
- Página Sobre nós, com ligação no menu do topo e no rodapé

Closes #N

## Como testar

1. `npm ci`
2. `npm start` e abrir http://localhost:3000/ADC-Site/blog
3. Abrir os dois artigos novos e a página Sobre nós
```

**e)** Na coluna da direita, escolhe:

- **Reviewers:** Fabio (no GitHub, `blive77`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**f)** Clica no botão verde **Create pull request**.

**g)** No fundo da página aparecem as verificações automáticas (*Verificar o site / Construir o site*). Espera um ou dois minutos até ficarem com um visto verde.

### Passo 26 — Avisa Fabio

Diz a Fabio que o pull request da unidade 1.3 está pronto para rever. A partir daqui é a vez de Fabio: [página de Fabio](fabio.md), passos 18 a 24.

### Passo 27 — Quando Fabio disser que juntou, arruma o teu computador

```bash
git switch develop
git pull
git branch -d feature/1.3-blog-e-sobre-nos
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` já com o teu trabalho junto |
| `git branch -d feature/1.3-blog-e-sobre-nos` | Apaga o ramo do teu computador. Já não é preciso: os commits estão no `develop` |

---

## Preparar a release v1.0.0

Fecha o site com a versão 1.0.0, a que é entregue: sobe o número da versão, acrescenta a secção desta versão ao registo de alterações e atualiza o README. O merge no `main` publica o site completo.

### Passo 28 — Confirma que podes começar

Esta unidade assenta na anterior. O pull request **Blog e página Sobre nós** (unidade 1.3) tem de estar junto ao `develop`.

Abre https://github.com/Blive77/ADC-Site/pulls?q=is%3Apr+is%3Amerged e confirma que ele está na lista, com o símbolo roxo **Merged**. Se não estiver, espera: ainda não podes começar.

### Passo 29 — Cria a issue da unidade 1.4

A issue é o registo, no GitHub, do trabalho que vai ser feito. Um pull request fecha-a sozinho mais à frente.

**a)** Abre https://github.com/Blive77/ADC-Site/issues e clica no botão verde **New issue**. Se aparecer uma lista de modelos, escolhe **Tarefa**.

**b)** No campo do título, apaga o que lá estiver e cola:

```text
[1.4] Release v1.0.0
```

**c)** Na caixa grande de texto, apaga o que lá estiver e cola:

```markdown
## Objetivo

Publicar a versão 1.0.0 do site, a versão de entrega.

## O que inclui

- [ ] Versão 1.0.0 no `package.json`
- [ ] Registo de alterações (`CHANGELOG.md`)
- [ ] README atualizado
- [ ] Pull request para `main`, que publica o site
- [ ] Tag e release `v1.0.0` no GitHub
- [ ] `main` de volta ao `develop`
```

**d)** Na coluna da direita, escolhe:

- **Assignees:** tu (clica em *assign yourself*)
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**e)** Clica no botão verde **Create** (em alguns ecrãs chama-se *Submit new issue*).

**f)** Repara no número que aparece a seguir ao título, por exemplo `#40`. Aponta-o: vais precisar dele mais à frente.

### Passo 30 — Atualiza as duas pastas e cria o ramo

No terminal, dentro da pasta `ADC-Site`:

```bash
git -C ../ctesp-ADC pull
git switch develop
git pull
git switch -c release/v1.0.0
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho, sem saíres da pasta onde estás. É de lá que vais copiar os ficheiros |
| `git switch develop` | Muda para o ramo `develop` do repositório oficial |
| `git pull` | Atualiza o teu `develop` com o que o grupo já juntou no GitHub |
| `git switch -c release/v1.0.0` | Cria um ramo novo a partir do `develop` e muda para ele. É neste ramo que vais trabalhar |

**Deves ver**, na última linha: `Switched to a new branch 'release/v1.0.0'`.

**Se em vez disso aparecer** `fatal: a branch named 'release/v1.0.0' already exists`, já tinhas criado este ramo noutra altura (por exemplo, antes de a unidade anterior estar junta). Continuas no `develop`, já atualizado. Vê se o ramo antigo tem commits:

```bash
git log --oneline develop..release/v1.0.0
```

- **Se não aparecer nenhuma linha**, o ramo antigo está vazio. Apaga-o e cria-o outra vez, a partir do `develop` atualizado:

```bash
git branch -D release/v1.0.0
git switch -c release/v1.0.0
```

  **Deves ver** `Deleted branch release/v1.0.0 (was ...)` e depois `Switched to a new branch 'release/v1.0.0'`.
- **Se aparecerem linhas**, são commits que já gravaste. Não apagues nada: muda para o ramo com `git switch release/v1.0.0` e continua no passo seguinte. Se o `copiar.py` responder com `ERRO`, avisa o grupo antes de mexer em mais alguma coisa.

### Passo 31 — Copia e grava o commit

É um só commit. Faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.

| Comando | O que faz |
|---|---|
| `python ../ctesp-ADC/site/copiar.py 1.4 1` | Copia para esta pasta os ficheiros do commit 1 da unidade 1.4. Eles estão na pasta `ctesp-ADC/site/fase-1/ficheiros/1.4/commit-1`. Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |
| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |
| `git commit -m "mensagem"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |

Se o primeiro comando responder com `ERRO`, para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.

Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.

```bash
python ../ctesp-ADC/site/copiar.py 1.4 1
```

**Deves ver** `Copiados 4 ficheiros`: `CHANGELOG.md`, `README.md`, `package-lock.json`, `package.json`.

```bash
git add -A
git commit -m "chore(release): preparar a versão 1.0.0"
```

**Deves ver** uma linha a terminar em `4 files changed, 28 insertions(+), 7 deletions(-)`.


### Passo 32 — Confirma que ficou igual ao original

```bash
python ../ctesp-ADC/site/verificar.py 1.4
git log --oneline -1
```

| Comando | O que deves ver |
|---|---|
| `python ../ctesp-ADC/site/verificar.py 1.4` | `Tudo certo: o ramo 'release/v1.0.0' está igual ao original no fim da unidade 1.4.` Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |
| `git log --oneline -1` | O teu commit |

O `git log` deve mostrar esta linha. No lugar de `xxxxxxx` aparece um código, que é a identificação que o Git deu ao commit:

```text
xxxxxxx chore(release): preparar a versão 1.0.0
```

### Passo 33 — Experimenta o que gravaste

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

```bash
npm ci
npm run build
```

**Deves ver**, no fim, `[SUCCESS] Generated static files in "build".`

### Passo 34 — Envia o ramo para o GitHub

```bash
git push -u origin release/v1.0.0
```

O `push` envia o teu ramo e os teus commits para o repositório oficial no GitHub. O `-u` liga o ramo do teu computador ao do GitHub.

**Deves ver**, perto do fim: `* [new branch]      release/v1.0.0 -> release/v1.0.0`.

### Passo 35 — Abre o pull request

O pull request é o pedido para juntar o teu ramo ao `main`. É nele que Fabio vai rever o teu trabalho.

**a)** Abre este link, que já traz o destino e o ramo escolhidos: https://github.com/Blive77/ADC-Site/compare/main...release/v1.0.0?expand=1

**b)** Confirma, no topo, que está **base: main** e **compare: release/v1.0.0**. O link do ponto a) já abre com o `main` escolhido. Se estiver **base: develop**, clica aí e escolhe `main`. Uma release vai para o `main`, que é o ramo das versões entregues.

**c)** No título, cola:

```text
Release v1.0.0
```

**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. Não é preciso trocar nada:

```markdown
## O que muda

Prepara a versão 1.0.0 do site, a versão de entrega.

- Versão passa de 0.1.0 para 1.0.0
- `CHANGELOG.md` com a secção da versão 1.0.0
- README com as secções do site e a tabela de versões

Este pull request vai para o `main`. Depois do merge, o fluxo *Publicar o site* publica o site completo. A issue da release é fechada pelo pull request que leva a release de volta ao `develop`.

## Como testar

1. `npm run build` termina com `[SUCCESS]`
```

**e)** Na coluna da direita, escolhe:

- **Reviewers:** Fabio (no GitHub, `blive77`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**f)** Clica no botão verde **Create pull request**.

**g)** No fundo da página aparecem as verificações automáticas (*Verificar o site / Construir o site*). Espera um ou dois minutos até ficarem com um visto verde.

**h)** Confirma o destino. Por baixo do título do pull request tem de estar escrito `... wants to merge 1 commit into main from release/v1.0.0`. Se disser `into develop`, **não avises ninguém ainda**: clica em **Edit**, à direita do título, clica em **base: develop**, escolhe `main`, confirma em **Change base** e clica em **Save**.

### Passo 36 — Avisa Fabio

Diz a Fabio que o pull request da release v1.0.0 está pronto para rever. A partir daqui é a vez de Fabio: [página de Fabio](fabio.md), passos 25 a 32.

---

## Publicar a release v1.0.0 e pedir o regresso ao develop

Com a release no `main`, falta marcá-la com uma tag e levar os commits dela de volta ao `develop`.

### Passo 37 — Confirma que o main já tem a versão 1.0.0

Faz este passo quando Fabio te avisar que a release está no `main`.

A tag vai ser criada no `main`. Se o `main` ainda não tiver a versão nova, a tag fica a marcar o código da versão anterior.

Abre https://github.com/Blive77/ADC-Site/blob/main/package.json

**Deves ver** a linha `"version": "1.0.0",`.

Se vires outra versão, **não publiques a release**. O pull request foi junto ao `develop` em vez do `main`. Avisa Fabio e corrijam assim: abre https://github.com/Blive77/ADC-Site/compare/main...develop?expand=1, cria um pull request com o título `Release v1.0.0`, Fabio aprova e junta, e só depois voltas a este passo.

### Passo 38 — Publica a release v1.0.0 no GitHub

Publicar a release cria a **tag**, uma etiqueta que marca para sempre o commit desta versão.

**a)** Abre https://github.com/Blive77/ADC-Site/releases/new

**b)** Clica em **Choose a tag**, escreve `v1.0.0` e clica em **Create new tag: v1.0.0 on publish**.

**c)** Em **Target**, escolhe `main`.

**d)** Em **Release title**, cola:

```text
v1.0.0 — Conteúdo e entrega
```

**e)** Na caixa de texto, cola:

```markdown
## Conteúdo e entrega

Versão de entrega do site **Gestão de Campanhas**, publicada em https://blive77.github.io/ADC-Site/

### Acrescentado

- Guia da gestão de campanhas: introdução, o que é uma campanha, ciclo de vida, Planear (objetivos e público-alvo, canais, budget), Executar e medir (criativos e aprovação, métricas), glossário e a aplicação do TP2
- Diagramas Mermaid no guia e no blog
- Página inicial com as três etapas de uma campanha
- Calculadora de métricas: CTR, CPC, CPM, taxa de conversão, CPA, ROI e ROAS
- Dois artigos no blog, incluindo um estudo de caso
- Página Sobre nós

### Versões anteriores

v0.1.0 (arranque: site criado, configurado e publicado). O detalhe está no `CHANGELOG.md`.
```

**f)** Clica em **Publish release**.

**Deves ver** a página da release, e a tag `v1.0.0` em https://github.com/Blive77/ADC-Site/tags. Na linha da tag aparece o commit `Merge pull request ... from .../release/v1.0.0`. Se aparecer outro commit, o **Target** ficou errado: avisa o grupo antes de continuar.

### Passo 39 — Abre o pull request que leva a release para o develop

A release está no `main`, mas o `develop` ainda não tem os commits dela (a versão nova e o registo de alterações). Este pull request leva-os para lá, para os dois ramos ficarem alinhados.

**a)** Abre https://github.com/Blive77/ADC-Site/compare/develop...main

**b)** Confirma, no topo, que está **base: develop** e **compare: main**, e clica em **Create pull request**.

**c)** No título, cola:

```text
Juntar a release v1.0.0 ao develop
```

**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. Troca `#N` pelo número da issue da release, que apontaste no início:

```markdown
## O que muda

Traz para o `develop` os commits da release v1.0.0, que já estão no `main`: a versão nova, o registo de alterações e o README.

Closes #N
```

**e)** Na coluna da direita, escolhe:

- **Reviewers:** Fabio (no GitHub, `blive77`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**f)** Clica em **Create pull request**.

### Passo 40 — Avisa Fabio

Diz a Fabio que o pull request que leva a release v1.0.0 para o `develop` está aberto. A partir daqui é a vez de Fabio: [página de Fabio](fabio.md), passos 33 a 36.

### Passo 41 — Quando Fabio disser que juntou, arruma o teu computador

```bash
git switch develop
git pull
git branch -d release/v1.0.0
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` já com o teu trabalho junto |
| `git branch -d release/v1.0.0` | Apaga o ramo do teu computador. Já não é preciso: os commits estão no `develop` |

### Passo 42 — Fecha a milestone da fase

Faz este passo depois de Fabio juntar o último pull request. Nessa altura a issue da release já está fechada, e a milestone fica com todas as issues fechadas.

**a)** Abre https://github.com/Blive77/ADC-Site/milestones

**b)** Na linha `Fase 1 — Conteúdo e entrega`, confirma que a barra está a 100% e clica em **Close**.

Se a barra não estiver a 100%, clica no nome da milestone para ver que issues estão abertas. Uma issue fica aberta quando o pull request dela foi junto sem `Closes #número`. Para a fechar à mão, abre a issue, escreve na caixa de comentário `Resolvida pelo pull request #N` (com o número do pull request) e clica em **Close with comment**. Depois volta a este passo.

---

## O código que gravaste, explicado

Os commits ficam em teu nome, por isso convém saberes explicar o que está neles. Lê com os ficheiros abertos ao lado.

### Unidade 1.2 — Página inicial e calculadora de métricas

- **`src/components/Etapas/index.js`** é um componente React: uma função que devolve o HTML (em JSX) dos três cartões. Os dados de cada cartão (título, texto, ligação e ícone) estão na lista `ETAPAS`, e o `ETAPAS.map(...)` cria um cartão por cada elemento. Os ícones são desenhados em SVG. **`styles.module.css`** é um módulo CSS: as classes ficam só para este componente, sem colidir com as do resto do site. Usa variáveis do Infima, como `--ifm-color-primary`, para as cores mudarem no modo escuro.
- **`src/pages/index.js`** passa a mostrar o componente `Etapas` e uma faixa nova, `Aplicacao`, que liga à página do guia sobre a aplicação do TP2.
- **`src/components/Calculadora/index.js`** guarda os valores escritos com `useState`, o "estado" do React: sempre que um valor muda, o componente volta a desenhar-se com as métricas recalculadas. A função `calcular` faz as contas das fórmulas da página Métricas e devolve `null` quando uma conta divide por zero, para mostrar `—`. `Intl.NumberFormat('pt-PT')` escreve os números à portuguesa (`3,85 €`).
- **`src/pages/calculadora.mdx`** é uma página MDX: Markdown que pode importar e usar componentes React. Fica no endereço `/calculadora` por estar em `src/pages`.
- **As ligações para a calculadora:** um item no menu do topo e dois no rodapé (no `docusaurus.config.js`), um botão na página inicial e uma caixa `:::tip` na página Métricas.

### Unidade 1.3 — Blog e página Sobre nós

- **`blog/tags.yml`** passa a ter cinco etiquetas. Cada uma tem um nome (`label`), um endereço (`permalink`) e uma descrição. O Docusaurus cria uma página por etiqueta com os artigos que a usam. **`blog/2026-12-20-cinco-erros.md`** é um artigo: o nome do ficheiro começa pela data, e o cabeçalho tem o `slug` (o endereço), o título, os autores (definidos em `blog/authors.yml`) e as etiquetas. O `{/* truncate */}` marca até onde vai o resumo que aparece na lista do blog.
- **`blog/2026-12-20-campanha-de-natal.md`** tem dois diagramas Mermaid: `pie` desenha um gráfico circular e `gantt` um calendário com barras. O título leva aspas no cabeçalho porque tem dois pontos (`Estudo de caso: ...`), que no formato YAML teriam outro significado.
- **`src/pages/sobre.md`** é uma página em Markdown simples, fora do guia: fica no endereço `/sobre` por estar em `src/pages`. O `docusaurus.config.js` acrescenta a ligação no menu do topo (à direita, `position: 'right'`) e duas no rodapé.

### Unidade 1.4 — Release v1.0.0

- **`package.json` e `package-lock.json`**: a versão passa para `1.0.0`, com `npm version 1.0.0 --no-git-tag-version`. O primeiro número passa a 1 porque é a primeira versão completa.
- **`CHANGELOG.md`** ganha a secção `v1.0.0`, por cima da anterior.
- **`README.md`**: a tabela "O que tem o site" passa a ter a calculadora e a página Sobre nós, e a tabela de versões ganha a linha `v1.0.0`, a negrito por ser a versão de entrega.
- **O caminho da release** é o mesmo da `v0.1.0`. Por ser a última, a milestone `Fase 1 — Conteúdo e entrega` é a última a fechar.
