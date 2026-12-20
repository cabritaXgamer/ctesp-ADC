# Fase 1 — Passo a passo de Tomas

Esta página tem tudo o que **Tomas** faz na Fase 1 (Conteúdo e entrega), por ordem. Cada passo diz o que fazer, onde, e o que deves ver no fim. Não saltes passos e não avances se o resultado não for o esperado.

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

### Passo 11 — Copia e grava os 3 commits

São 3 commits. Cada um faz-se em dois tempos: primeiro copias os ficheiros, depois gravas.

| Comando | O que faz |
|---|---|
| `python ../ctesp-ADC/site/copiar.py 1.2 1` | Copia para esta pasta os ficheiros do commit 1 da unidade 1.2. Eles estão na pasta `ctesp-ADC/site/fase-1/ficheiros/1.2/commit-1`. Antes de copiar, confirma que estás no ramo certo e que não saltaste nenhum commit |
| `git add -A` | Diz ao Git que as alterações que estão na pasta são para entrar no próximo commit |
| `git commit -m "mensagem"` | Grava essas alterações num commit **teu**, com o teu nome e a mensagem entre aspas |

Faz um commit de cada vez, pela ordem em que estão aqui. Se o primeiro comando responder com `ERRO`, para e lê a mensagem: ela diz o que está mal e o que fazer. Não corras os comandos seguintes.

Se aparecerem linhas começadas por `warning:` a falar de `LF` e `CRLF`, podes ignorá-las. São avisos sobre o tipo de fim de linha dos ficheiros e não afetam nada.

**Commit 1 de 3**

```bash
python ../ctesp-ADC/site/copiar.py 1.2 1
```

**Deves ver** `Copiados 4 ficheiros`: `src/components/Etapas/index.js`, `src/components/Etapas/styles.module.css`, `src/pages/index.js`, `src/pages/index.module.css`.

```bash
git add -A
git commit -m "feat: mostrar na página inicial as etapas de uma campanha e a aplicação"
```

**Deves ver** uma linha a terminar em `4 files changed, 141 insertions(+)`.

**Commit 2 de 3**

```bash
python ../ctesp-ADC/site/copiar.py 1.2 2
```

**Deves ver** `Copiados 3 ficheiros`: `src/components/Calculadora/index.js`, `src/components/Calculadora/styles.module.css`, `src/pages/calculadora.mdx`.

```bash
git add -A
git commit -m "feat: acrescentar a calculadora de métricas"
```

**Deves ver** uma linha a terminar em `3 files changed, 186 insertions(+)`.

**Commit 3 de 3**

```bash
python ../ctesp-ADC/site/copiar.py 1.2 3
```

**Deves ver** `Copiados 4 ficheiros`: `docs/executar-e-medir/metricas.md`, `docusaurus.config.js`, `src/pages/index.js`, `src/pages/index.module.css`.

```bash
git add -A
git commit -m "feat: ligar a calculadora no menu, no rodapé, na página inicial e nas métricas"
```

**Deves ver** uma linha a terminar em `4 files changed, 30 insertions(+)`.


### Passo 12 — Confirma que ficou igual ao original

```bash
python ../ctesp-ADC/site/verificar.py 1.2
git log --oneline -3
```

| Comando | O que deves ver |
|---|---|
| `python ../ctesp-ADC/site/verificar.py 1.2` | `Tudo certo: o ramo 'feature/1.2-pagina-inicial-e-calculadora' está igual ao original no fim da unidade 1.2.` Este comando compara o que gravaste com o que está no repositório de trabalho. Não altera nada |
| `git log --oneline -3` | Os teus 3 commits, do mais recente para o mais antigo |

A lista do `git log` deve ser esta. No lugar de `xxxxxxx` aparece um código diferente em cada commit, que é a identificação que o Git lhe deu:

```text
xxxxxxx feat: ligar a calculadora no menu, no rodapé, na página inicial e nas métricas
xxxxxxx feat: acrescentar a calculadora de métricas
xxxxxxx feat: mostrar na página inicial as etapas de uma campanha e a aplicação
```

### Passo 13 — Experimenta o que gravaste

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

O pull request é o pedido para juntar o teu ramo ao `develop`. É nele que Ricardo vai rever o teu trabalho.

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

- **Reviewers:** Ricardo (no GitHub, `CabritaXgamer`)
- **Assignees:** tu
- **Labels:** `tarefa`
- **Milestone:** `Fase 1 — Conteúdo e entrega`

**f)** Clica no botão verde **Create pull request**.

**g)** No fundo da página aparecem as verificações automáticas (*Verificar o site / Construir o site*). Espera um ou dois minutos até ficarem com um visto verde.

### Passo 16 — Avisa Ricardo

Diz a Ricardo que o pull request da unidade 1.2 está pronto para rever. A partir daqui é a vez de Ricardo: [página de Ricardo](ricardo.md), passos 1 a 7.

### Passo 17 — Quando Ricardo disser que juntou, arruma o teu computador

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

## O código que gravaste, explicado

Os commits ficam em teu nome, por isso convém saberes explicar o que está neles. Lê com os ficheiros abertos ao lado.

### Unidade 1.2 — Página inicial e calculadora de métricas

- **Commit 1.** **`src/components/Etapas/index.js`** é um componente React: uma função que devolve o HTML (em JSX) dos três cartões. Os dados de cada cartão (título, texto, ligação e ícone) estão na lista `ETAPAS`, e o `ETAPAS.map(...)` cria um cartão por cada elemento. Os ícones são desenhados em SVG. **`styles.module.css`** é um módulo CSS: as classes ficam só para este componente, sem colidir com as do resto do site. Usa variáveis do Infima, como `--ifm-color-primary`, para as cores mudarem no modo escuro.
- **`src/pages/index.js`** passa a mostrar o componente `Etapas` e uma faixa nova, `Aplicacao`, que liga à página do guia sobre a aplicação do TP2.
- **Commit 2.** **`src/components/Calculadora/index.js`** guarda os valores escritos com `useState`, o "estado" do React: sempre que um valor muda, o componente volta a desenhar-se com as métricas recalculadas. A função `calcular` faz as contas das fórmulas da página Métricas e devolve `null` quando uma conta divide por zero, para mostrar `—`. `Intl.NumberFormat('pt-PT')` escreve os números à portuguesa (`3,85 €`).
- **`src/pages/calculadora.mdx`** é uma página MDX: Markdown que pode importar e usar componentes React. Fica no endereço `/calculadora` por estar em `src/pages`.
- **Commit 3** liga a calculadora: um item no menu do topo e dois no rodapé (no `docusaurus.config.js`), um botão na página inicial e uma caixa `:::tip` na página Métricas.
