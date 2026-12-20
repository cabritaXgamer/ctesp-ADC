# Fase 1 — Passo a passo de Fabio

Esta página tem tudo o que **Fabio** faz na Fase 1 (Conteúdo e entrega), por ordem. Cada passo diz o que fazer, onde, e o que deves ver no fim. Não saltes passos e não avances se o resultado não for o esperado.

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
| 1 a 10 | Fazer a unidade 1.1 — Guia da gestão de campanhas | No início da fase |
| 11 a 17 | Rever e juntar a unidade 1.2 (de Ricardo) | Quando Ricardo avisar |
| 18 a 24 | Rever e juntar a unidade 1.3 (de Ricardo) | Quando Ricardo avisar |
| 25 a 32 | Rever a release v1.0.0 e juntá-la ao main | Quando Ricardo avisar |
| 33 a 36 | Juntar a release v1.0.0 ao develop | Quando Ricardo avisar |

---

## Fazer a unidade 1.1 — Guia da gestão de campanhas

Escreve o guia do site: a introdução, o que é uma campanha, o ciclo de vida (com um diagrama), a parte Planear (objetivos e público, canais, budget), a parte Executar e medir (criativos e aprovação, métricas), o glossário e a página da nossa aplicação. Acrescenta os diagramas Mermaid ao site.

### Passo 1 — Confirma que podes começar

A fase anterior tem de estar fechada: todos os pull requests juntos e o `develop` do teu computador atualizado. Se for a primeira fase, tens de ter feito a [Preparação](../preparacao.md).

### Passo 2 — Cria a issue da unidade 1.1

A issue é o registo, no GitHub, do trabalho que vai ser feito. Um pull request fecha-a sozinho mais à frente.

**a)** Abre https://github.com/Blive77/ADC-Site/issues e clica no botão verde **New issue**. Se aparecer uma lista de modelos, escolhe **Tarefa**.

**b)** No campo do título, apaga o que lá estiver e cola:

```text
[1.1] Guia da gestão de campanhas
```

**c)** Na caixa grande de texto, apaga o que lá estiver e cola:

```markdown
## Objetivo

Escrever o guia da gestão de campanhas de marketing, o conteúdo principal do site.

## O que inclui

- [ ] Introdução, o que é uma campanha e ciclo de vida (com diagrama Mermaid)
- [ ] Planear: objetivos e público-alvo, canais, budget
- [ ] Executar e medir: criativos e aprovação, métricas
- [ ] Glossário
- [ ] Página sobre a aplicação do TP2
```

**d)** Na coluna da direita, escolhe:

- **Assignees:** tu (clica em *assign yourself*)
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**e)** Clica no botão verde **Create** (em alguns ecrãs chama-se *Submit new issue*).

**f)** Repara no número que aparece a seguir ao título, por exemplo `#40`. Aponta-o: vais precisar dele mais à frente.

### Passo 3 — Atualiza as duas pastas e cria o ramo

No terminal, dentro da pasta `ADC-Site`:

```bash
git -C ../ctesp-ADC pull
git switch develop
git pull
git switch -c feature/1.1-guia
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho, sem saíres da pasta onde estás. É de lá que vais copiar os ficheiros |
| `git switch develop` | Muda para o ramo `develop` do repositório oficial |
| `git pull` | Atualiza o teu `develop` com o que o grupo já juntou no GitHub |
| `git switch -c feature/1.1-guia` | Cria um ramo novo a partir do `develop` e muda para ele. É neste ramo que vais trabalhar |

**Deves ver**, na última linha: `Switched to a new branch 'feature/1.1-guia'`.

**Se em vez disso aparecer** `fatal: a branch named 'feature/1.1-guia' already exists`, já tinhas criado este ramo noutra altura (por exemplo, antes de a unidade anterior estar junta). Continuas no `develop`, já atualizado. Vê se o ramo antigo tem commits:

```bash
git log --oneline develop..feature/1.1-guia
```

- **Se não aparecer nenhuma linha**, o ramo antigo está vazio. Apaga-o e cria-o outra vez, a partir do `develop` atualizado:

```bash
git branch -D feature/1.1-guia
git switch -c feature/1.1-guia
```

  **Deves ver** `Deleted branch feature/1.1-guia (was ...)` e depois `Switched to a new branch 'feature/1.1-guia'`.
- **Se aparecerem linhas**, são commits que já gravaste. Não apagues nada: muda para o ramo com `git switch feature/1.1-guia` e continua no passo seguinte. Se o `copiar.py` responder com `ERRO`, avisa o grupo antes de mexer em mais alguma coisa.

### Passo 4 — Copia e grava o commit

É um só commit. Faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.

| Comando | O que faz |
|---|---|
| `python ../ctesp-ADC/site/copiar.py 1.1 1` | Copia para esta pasta os ficheiros do commit 1 da unidade 1.1. Eles estão na pasta `ctesp-ADC/site/fase-1/ficheiros/1.1/commit-1`. Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |
| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |
| `git commit -m "mensagem"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |

Se o primeiro comando responder com `ERRO`, para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.

Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.

```bash
python ../ctesp-ADC/site/copiar.py 1.1 1
```

**Deves ver** `Copiados 15 ficheiros`: `docs/a-nossa-aplicacao.md`, `docs/ciclo-de-vida.md`, `docs/executar-e-medir/_category_.json`, `docs/executar-e-medir/criativos-e-aprovacao.md`, `docs/executar-e-medir/metricas.md`, `docs/glossario.md`, `docs/intro.md`, `docs/o-que-e-uma-campanha.md`, `docs/planear/_category_.json`, `docs/planear/budget.md`, `docs/planear/canais.md`, `docs/planear/objetivos-e-publico.md`, `docusaurus.config.js`, `package-lock.json`, `package.json`.

```bash
git add -A
git commit -m "docs: escrever o guia da gestão de campanhas"
```

**Deves ver** uma linha a terminar em `15 files changed, 1105 insertions(+), 3 deletions(-)`.


### Passo 5 — Confirma que ficou igual ao original

```bash
python ../ctesp-ADC/site/verificar.py 1.1
git log --oneline -1
```

| Comando | O que deves ver |
|---|---|
| `python ../ctesp-ADC/site/verificar.py 1.1` | `Tudo certo: o ramo 'feature/1.1-guia' está igual ao original no fim da unidade 1.1.` Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |
| `git log --oneline -1` | O teu commit |

O `git log` deve mostrar esta linha. No lugar de `xxxxxxx` aparece um código, que é a identificação que o Git deu ao commit:

```text
xxxxxxx docs: escrever o guia da gestão de campanhas
```

### Passo 6 — Experimenta o que gravaste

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

### Passo 7 — Envia o ramo para o GitHub

```bash
git push -u origin feature/1.1-guia
```

O `push` envia o teu ramo e os teus commits para o repositório oficial no GitHub. O `-u` liga o ramo do teu computador ao do GitHub.

**Deves ver**, perto do fim: `* [new branch]      feature/1.1-guia -> feature/1.1-guia`.

### Passo 8 — Abre o pull request

O pull request é o pedido para juntar o teu ramo ao `develop`. É nele que Ricardo vai rever o teu trabalho.

**a)** Abre este link, que já traz o destino e o ramo escolhidos: https://github.com/Blive77/ADC-Site/compare/develop...feature/1.1-guia?expand=1

**b)** Confirma, no topo, que está **base: develop** e **compare: feature/1.1-guia**. Se a base for `main`, clica aí e escolhe `develop`.

**c)** No título, cola:

```text
Guia da gestão de campanhas
```

**d)** Na descrição, apaga o que lá estiver e cola o texto seguinte. Troca `#N` pelo número da issue que apontaste:

```markdown
## O que muda

Escreve o guia do site, com nove páginas organizadas em duas categorias (Planear e Executar e medir), e acrescenta o suporte a diagramas Mermaid.

As páginas usam vários elementos de Markdown e MDX: tabelas, listas de tarefas, caixas de aviso, separadores (*tabs*), secções que abrem e fecham, blocos de código com título e linhas destacadas, notas de rodapé e diagramas.

Closes #N

## Como testar

1. `npm ci` (há uma dependência nova)
2. `npm start` e abrir http://localhost:3000/ADC-Site/guia/intro
3. Percorrer as páginas pelo menu lateral
```

**e)** Na coluna da direita, escolhe:

- **Reviewers:** Ricardo (no GitHub, `CabritaXgamer`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**f)** Clica no botão verde **Create pull request**.

**g)** No fundo da página aparecem as verificações automáticas (*Verificar o site / Construir o site*). Espera um ou dois minutos até ficarem com um visto verde.

### Passo 9 — Avisa Ricardo

Diz a Ricardo que o pull request da unidade 1.1 está pronto para rever. A partir daqui é a vez de Ricardo: [página de Ricardo](ricardo.md), passos 1 a 7.

### Passo 10 — Quando Ricardo disser que juntou, arruma o teu computador

```bash
git switch develop
git pull
git branch -d feature/1.1-guia
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` já com o teu trabalho junto |
| `git branch -d feature/1.1-guia` | Apaga o ramo do teu computador. Já não é preciso: os commits estão no `develop` |

---

## Rever e juntar a unidade 1.2 — Página inicial e calculadora de métricas

Quem fez: Ricardo. Tu confirmas que funciona e juntas o trabalho ao `develop`.

### Passo 11 — Abre o pull request de Ricardo

Faz este passo quando Ricardo te avisar que o pull request da unidade 1.2 está pronto.

Abre https://github.com/Blive77/ADC-Site/pulls e clica em **Página inicial e calculadora de métricas**.

### Passo 12 — Lê as alterações

Clica no separador **Files changed**. A verde estão as linhas acrescentadas e a vermelho as retiradas.

Não precisas de perceber todas as linhas. Percorre os ficheiros e confirma que correspondem ao que a descrição do pull request diz. Se tiveres uma dúvida sobre uma linha, passa o rato por cima do número da linha, clica no `+` azul e escreve a pergunta.

### Passo 13 — Experimenta no teu computador

No terminal, dentro da pasta `ADC-Site`, atualiza a pasta de trabalho e traz o ramo de Ricardo:

```bash
git -C ../ctesp-ADC pull
git fetch origin
git switch feature/1.2-pagina-inicial-e-calculadora
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho. Sem isto, o `verificar.py` não conhece as unidades desta fase |
| `git fetch origin` | Vai ver o que há de novo no GitHub, incluindo o ramo de Ricardo. Não mexe nos teus ficheiros |
| `git switch feature/1.2-pagina-inicial-e-calculadora` | Cria no teu computador uma cópia desse ramo e muda para ela |

**Deves ver** `Switched to a new branch 'feature/1.2-pagina-inicial-e-calculadora'`.

Agora experimenta:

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

Confirma também:

- Na página **Métricas** do guia aparece uma caixa verde a ligar para a calculadora.
- No rodapé, na coluna **Guia**, aparecem **Métricas** e **Calculadora**.

### Passo 14 — Aprova

**a)** Na página do pull request, separador **Files changed**, clica no botão verde **Review changes** (em alguns ecrãs chama-se *Submit review*).

**b)** Escreve o que verificaste, pelas tuas palavras. Por exemplo: que correste a aplicação, o que experimentaste e o que viste.

**c)** Escolhe **Approve** e clica em **Submit review**.

Se encontraste um problema, escolhe **Request changes** em vez de **Approve**, descreve o problema e avisa Ricardo. Não avances para o passo seguinte.

### Passo 15 — Junta o pull request ao develop (merge)

**a)** Volta ao separador **Conversation** e desce até ao fundo da página.

**b)** Confirma que as verificações automáticas têm um visto verde.

**c)** O botão verde tem de dizer **Merge pull request**. Se disser *Squash and merge* ou *Rebase and merge*, clica na seta ao lado e escolhe **Create a merge commit**.

**d)** Clica em **Merge pull request** e depois em **Confirm merge**.

**e)** Clica em **Delete branch**. O ramo já não é preciso: os commits ficaram no `develop`.

**Deves ver** o símbolo roxo **Merged** no topo da página. As issues da unidade ficam fechadas sozinhas.

### Passo 16 — Atualiza o teu computador e confirma o resultado

```bash
git switch develop
git pull
git branch -d feature/1.2-pagina-inicial-e-calculadora
python ../ctesp-ADC/site/verificar.py 1.2
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` com o pull request já junto |
| `git branch -d feature/1.2-pagina-inicial-e-calculadora` | Apaga a cópia do ramo que criaste para experimentar |
| `python ../ctesp-ADC/site/verificar.py 1.2` | Confirma que o `develop` do repositório oficial ficou igual ao original no fim da unidade 1.2 |

**Deves ver** `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade 1.2.`

Se aparecer `ERRO`, não avancem. Copia a mensagem e passa-a a Fabio, para a enviar ao Claude.

### Passo 17 — Avisa o grupo

Diz a Ricardo que o pull request está junto e que já pode arrumar o computador (passo 17 da [página de Ricardo](ricardo.md)).

Diz também a Ricardo que já pode avançar ([página de Ricardo](ricardo.md), passos 18 a 27).

---

## Rever e juntar a unidade 1.3 — Blog e página Sobre nós

Quem fez: Ricardo. Tu confirmas que funciona e juntas o trabalho ao `develop`.

### Passo 18 — Abre o pull request de Ricardo

Faz este passo quando Ricardo te avisar que o pull request da unidade 1.3 está pronto.

Abre https://github.com/Blive77/ADC-Site/pulls e clica em **Blog e página Sobre nós**.

### Passo 19 — Lê as alterações

Clica no separador **Files changed**. A verde estão as linhas acrescentadas e a vermelho as retiradas.

Não precisas de perceber todas as linhas. Percorre os ficheiros e confirma que correspondem ao que a descrição do pull request diz. Se tiveres uma dúvida sobre uma linha, passa o rato por cima do número da linha, clica no `+` azul e escreve a pergunta.

### Passo 20 — Experimenta no teu computador

No terminal, dentro da pasta `ADC-Site`, atualiza a pasta de trabalho e traz o ramo de Ricardo:

```bash
git -C ../ctesp-ADC pull
git fetch origin
git switch feature/1.3-blog-e-sobre-nos
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho. Sem isto, o `verificar.py` não conhece as unidades desta fase |
| `git fetch origin` | Vai ver o que há de novo no GitHub, incluindo o ramo de Ricardo. Não mexe nos teus ficheiros |
| `git switch feature/1.3-blog-e-sobre-nos` | Cria no teu computador uma cópia desse ramo e muda para ela |

**Deves ver** `Switched to a new branch 'feature/1.3-blog-e-sobre-nos'`.

Agora experimenta:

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

Confirma também:

- Os dois artigos novos usam só etiquetas que estão no `blog/tags.yml`.
- No rodapé, na coluna **Mais**, aparecem **Sobre nós** e **A aplicação no GitHub**.

### Passo 21 — Aprova

**a)** Na página do pull request, separador **Files changed**, clica no botão verde **Review changes** (em alguns ecrãs chama-se *Submit review*).

**b)** Escreve o que verificaste, pelas tuas palavras. Por exemplo: que correste a aplicação, o que experimentaste e o que viste.

**c)** Escolhe **Approve** e clica em **Submit review**.

Se encontraste um problema, escolhe **Request changes** em vez de **Approve**, descreve o problema e avisa Ricardo. Não avances para o passo seguinte.

### Passo 22 — Junta o pull request ao develop (merge)

**a)** Volta ao separador **Conversation** e desce até ao fundo da página.

**b)** Confirma que as verificações automáticas têm um visto verde.

**c)** O botão verde tem de dizer **Merge pull request**. Se disser *Squash and merge* ou *Rebase and merge*, clica na seta ao lado e escolhe **Create a merge commit**.

**d)** Clica em **Merge pull request** e depois em **Confirm merge**.

**e)** Clica em **Delete branch**. O ramo já não é preciso: os commits ficaram no `develop`.

**Deves ver** o símbolo roxo **Merged** no topo da página. As issues da unidade ficam fechadas sozinhas.

### Passo 23 — Atualiza o teu computador e confirma o resultado

```bash
git switch develop
git pull
git branch -d feature/1.3-blog-e-sobre-nos
python ../ctesp-ADC/site/verificar.py 1.3
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` com o pull request já junto |
| `git branch -d feature/1.3-blog-e-sobre-nos` | Apaga a cópia do ramo que criaste para experimentar |
| `python ../ctesp-ADC/site/verificar.py 1.3` | Confirma que o `develop` do repositório oficial ficou igual ao original no fim da unidade 1.3 |

**Deves ver** `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade 1.3.`

Se aparecer `ERRO`, não avancem. Copia a mensagem e passa-a a Fabio, para a enviar ao Claude.

### Passo 24 — Avisa o grupo

Diz a Ricardo que o pull request está junto e que já pode arrumar o computador (passo 27 da [página de Ricardo](ricardo.md)).

Diz também a Ricardo que já pode avançar ([página de Ricardo](ricardo.md), passos 28 a 36).

---

## Rever a release v1.0.0 e juntá-la ao main

Quem fez: Ricardo. Tu confirmas que a versão está pronta e juntas o ramo da release ao `main`.

### Passo 25 — Abre o pull request de Ricardo

Faz este passo quando Ricardo te avisar que o pull request da unidade 1.4 está pronto.

Abre https://github.com/Blive77/ADC-Site/pulls e clica em **Release v1.0.0**.

### Passo 26 — Lê as alterações

Clica no separador **Files changed**. A verde estão as linhas acrescentadas e a vermelho as retiradas.

Não precisas de perceber todas as linhas. Percorre os ficheiros e confirma que correspondem ao que a descrição do pull request diz. Se tiveres uma dúvida sobre uma linha, passa o rato por cima do número da linha, clica no `+` azul e escreve a pergunta.

### Passo 27 — Experimenta no teu computador

No terminal, dentro da pasta `ADC-Site`, atualiza a pasta de trabalho e traz o ramo de Ricardo:

```bash
git -C ../ctesp-ADC pull
git fetch origin
git switch release/v1.0.0
```

| Comando | O que faz |
|---|---|
| `git -C ../ctesp-ADC pull` | Atualiza a pasta do repositório de trabalho. Sem isto, o `verificar.py` não conhece as unidades desta fase |
| `git fetch origin` | Vai ver o que há de novo no GitHub, incluindo o ramo de Ricardo. Não mexe nos teus ficheiros |
| `git switch release/v1.0.0` | Cria no teu computador uma cópia desse ramo e muda para ela |

**Deves ver** `Switched to a new branch 'release/v1.0.0'`.

Agora experimenta:

No PowerShell, se o `npm` der o erro `running scripts is disabled on this system`, escreve `npm.cmd` em vez de `npm` (por exemplo, `npm.cmd ci`).

```bash
npm ci
npm run build
```

**Deves ver**, no fim, `[SUCCESS] Generated static files in "build".`

Confirma também:

- No separador **Files changed** aparecem quatro ficheiros: `package.json`, `package-lock.json`, `CHANGELOG.md` e `README.md`.
- O `CHANGELOG.md` tem a secção `v1.0.0 — Conteúdo e entrega` por cima da `v0.1.0`.

### Passo 28 — Aprova

**a)** Na página do pull request, separador **Files changed**, clica no botão verde **Review changes** (em alguns ecrãs chama-se *Submit review*).

**b)** Escreve o que verificaste, pelas tuas palavras. Por exemplo: que correste a aplicação, o que experimentaste e o que viste.

**c)** Escolhe **Approve** e clica em **Submit review**.

Se encontraste um problema, escolhe **Request changes** em vez de **Approve**, descreve o problema e avisa Ricardo. Não avances para o passo seguinte.

### Passo 29 — Confirma que o pull request vai para o main

Este é o único pull request da fase que não vai para o `develop`. Se for junto ao ramo errado, o `main` fica sem a versão e a tag fica no sítio errado.

Por baixo do título do pull request tem de estar escrito `... wants to merge 1 commit into main from release/v1.0.0`.

Se disser `into develop`, **não juntes**. Avisa Ricardo, que corrige o destino no botão **Edit**, à direita do título. Depois de corrigido, atualiza a página e confirma outra vez.

### Passo 30 — Junta o pull request ao main (merge)

**a)** Volta ao separador **Conversation** e desce até ao fundo da página.

**b)** Confirma que as verificações automáticas têm um visto verde.

**c)** O botão verde tem de dizer **Merge pull request**. Se disser *Squash and merge* ou *Rebase and merge*, clica na seta ao lado e escolhe **Create a merge commit**.

**d)** Clica em **Merge pull request** e depois em **Confirm merge**.

**e)** Clica em **Delete branch**. O ramo já não é preciso: os commits ficaram no `main`.

**Deves ver** o símbolo roxo **Merged** no topo da página.

### Passo 31 — Arruma o teu computador

```bash
git switch develop
git branch -D release/v1.0.0
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git branch -D release/v1.0.0` | Apaga a cópia do ramo que criaste para experimentar. O `-D` maiúsculo é preciso porque o `develop` ainda não tem estes commits: chegam lá no pull request seguinte |

### Passo 32 — Avisa Ricardo

Diz a Ricardo que a release v1.0.0 já está no `main`. A partir daqui é a vez de Ricardo: [página de Ricardo](ricardo.md), passos 37 a 42.

---

## Juntar a release v1.0.0 ao develop

É o último pull request da fase.

### Passo 33 — Aprova o pull request que leva a release para o develop

Faz este passo quando Ricardo te avisar.

**a)** Abre https://github.com/Blive77/ADC-Site/pulls e clica em **Juntar a release v1.0.0 ao develop**.

**b)** Confirma que na descrição está `Closes #` seguido do número da issue da release, e não `#N`. Se estiver `#N`, pede a Ricardo para editar a descrição antes de juntares.

**c)** No separador **Files changed**, confirma que as alterações são as da release: o número da versão, o `CHANGELOG.md` e o `README.md`.

**d)** Clica em **Review changes**, escolhe **Approve** e clica em **Submit review**.

### Passo 34 — Junta o pull request ao develop (merge)

**a)** Volta ao separador **Conversation** e desce até ao fundo da página.

**b)** Confirma que as verificações automáticas têm um visto verde.

**c)** O botão verde tem de dizer **Merge pull request**. Se disser *Squash and merge* ou *Rebase and merge*, clica na seta ao lado e escolhe **Create a merge commit**.

**d)** Clica em **Merge pull request** e depois em **Confirm merge**.

**e)** **Não cliques em Delete branch.** O ramo deste pull request é o `main`, que tem de continuar a existir.

**Deves ver** o símbolo roxo **Merged** no topo da página. A issue da release fica fechada sozinha.

### Passo 35 — Atualiza o teu computador e confirma o resultado

```bash
git switch develop
git pull
python ../ctesp-ADC/site/verificar.py 1.4
```

| Comando | O que faz |
|---|---|
| `git switch develop` | Volta ao ramo `develop` |
| `git pull` | Traz do GitHub o `develop` com o pull request já junto |
| `python ../ctesp-ADC/site/verificar.py 1.4` | Confirma que o `develop` do repositório oficial ficou igual ao original no fim da unidade 1.4 |

**Deves ver** `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade 1.4.`

Se aparecer `ERRO`, não avancem. Copia a mensagem e passa-a a Fabio, para a enviar ao Claude.

### Passo 36 — Avisa o grupo

Diz a Ricardo que a release está no `develop` e que já pode arrumar o computador (passo 42 da [página de Ricardo](ricardo.md)).

Esta era a última vez da fase. Falta o fecho, descrito na [página da fase](README.md).

---

## O código que gravaste, explicado

Os commits ficam em teu nome, por isso convém saberes explicar o que está neles. Lê com os ficheiros abertos ao lado.

### Unidade 1.1 — Guia da gestão de campanhas

- **`@docusaurus/theme-mermaid`** é o tema que desenha diagramas a partir de texto. No `docusaurus.config.js`, `markdown.mermaid: true` liga os blocos ` ```mermaid ` e `themes` carrega o tema; `themeConfig.mermaid` escolhe as cores dos diagramas no modo claro e no escuro. O `npm install` acrescentou a dependência ao `package.json` e ao `package-lock.json`.
- **`docs/ciclo-de-vida.md`** tem o diagrama: `flowchart TD` desenha um fluxograma de cima para baixo (*top-down*), `A([...])` é uma caixa arredondada, `B{...}` um losango de decisão e `-- Não -->` uma seta com texto.
- **O cabeçalho de cada página** (entre as linhas `---`) tem o `title`, a `description` (usada pelos motores de busca) e o `sidebar_position`, a posição no menu.
- **`docs/intro.md`** deixa de estar "em construção" e passa a explicar o guia, com uma citação (`>`) e uma caixa `:::tip`.
- As pastas **`docs/planear`** e **`docs/executar-e-medir`** são categorias do menu. O **`_category_.json`** de cada uma dá-lhe o nome, a posição e uma página de índice gerada sozinha (`generated-index`).
- **`docs/planear/canais.md`** usa MDX: o `import` no topo traz os componentes `Tabs` e `TabItem` do Docusaurus, que mostram o texto em separadores. **`objetivos-e-publico.md`** usa `~~texto riscado~~` e uma secção `<details>` que abre e fecha. **`budget.md`** usa tabelas com números alinhados à direita (`--:`) e caixas `:::caution` e `:::danger`.
- **`criativos-e-aprovacao.md`** tem uma lista de tarefas (`- [x]`). **`metricas.md`** tem blocos de código com título e linhas destacadas (` ```js title="..." {6,7} `), uma nota de rodapé (`[^1]`) e `toc_max_heading_level: 3` no cabeçalho, para o índice da direita mostrar também os títulos `###`. **`glossario.md`** liga a outras páginas, algumas diretamente a uma secção (`metricas.md#ctr`). Como o site tem `onBrokenAnchors: 'throw'`, uma ligação para uma secção que não existe faz a construção falhar.
