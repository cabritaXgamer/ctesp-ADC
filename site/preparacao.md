# Preparação do site (TP3)

Faz-se **uma só vez**, antes da Fase 0 do site. No fim, cada pessoa tem a pasta do repositório do site ao lado da pasta do repositório de trabalho, e o repositório do site está pronto para receber trabalho e para ser publicado no GitHub Pages.

- **Parte A** — Ricardo, no seu computador.
- **Parte B** — só Fabio, que cria o repositório do site.

**Ordem:** Fabio faz primeiro a Parte B. Só depois Ricardo faz a Parte A, porque precisa do convite e do repositório já criado.

É o mesmo método do TP2: os ficheiros de cada commit estão preparados no repositório de trabalho (`ctesp-ADC`, agora na subpasta `site`) e cada pessoa copia-os, grava-os em seu nome e passa pelo ciclo issue, ramo, pull request, revisão e merge. Se algum termo não for claro, vê [O que é o quê](../conceitos.md).

---

## Parte A — Ricardo

### Passo A1 — Confirma as ferramentas

Num terminal, confirma que tens o Git, o Python e o Node.js:

```bash
git --version
```

```bash
python --version
```

```bash
node --version
```

**Deves ver** algo como `git version 2.50.0`, `Python 3.12.4` e `v22.11.0`. O Node.js tem de ser 20 ou superior.

Se o `node` não for reconhecido, instala a versão **LTS** de https://nodejs.org/ (deixa as opções da instalação como estão), fecha o terminal, abre outro e repete. O Node.js traz o `npm`, que instala o Docusaurus.

**Se o `npm` der erro no PowerShell** (`npm.ps1 cannot be loaded because running scripts is disabled on this system`), escreve `npm.cmd` em vez de `npm`, em todos os comandos: `npm.cmd ci`, `npm.cmd run build`, `npm.cmd start`. É o mesmo programa, e não é preciso mudar nada no Windows. No Git Bash, o `npm` funciona sem isto.

### Passo A2 — Aceita o convite do repositório do site

Abre https://github.com/Blive77/ADC-Site/invitations e clica em **Accept invitation**. Se a página disser que não há convite, pede a Fabio para te adicionar (passo B4).

### Passo A3 — Cria a pasta do site

Usa a pasta `ADC` do TP2, onde já está a pasta `ctesp-ADC`. No fim fica assim:

```text
ADC/
  ADC-TrabGrupo/     o repositório do TP2 (já não se mexe)
  ctesp-ADC/         o repositório de trabalho: só para ler e copiar
  ADC-Site/          o repositório do site: é aqui que fazes commits
```

**a)** Abre um terminal dentro da pasta `ADC`.

**b)** Atualiza a pasta de trabalho e copia o repositório do site para o teu computador:

```bash
git -C ctesp-ADC pull
```

```bash
git clone https://github.com/Blive77/ADC-Site
```

| Comando | O que faz |
|---|---|
| `git -C ctesp-ADC pull` | Traz para a pasta de trabalho as páginas e os ficheiros do site |
| `git clone https://github.com/Blive77/ADC-Site` | Cria a pasta `ADC-Site` com uma cópia do repositório do site |

**c)** Entra na pasta do site e confirma que as pastas estão no sítio certo:

```bash
cd ADC-Site
```

```bash
python ../ctesp-ADC/site/copiar.py
```

**Deves ver** `Pastas no sítio certo.`, seguido do caminho das duas pastas.

**Todos os comandos dos guias do site são corridos dentro da pasta `ADC-Site`.**

A Parte A está feita.

---

## Parte B — Criar o repositório do site

Só para Fabio.

### Passo B1 — Confirma as ferramentas

Faz o passo A1.

### Passo B2 — Cria o repositório no GitHub

**a)** Abre https://github.com/new

**b)** Preenche:

- **Owner:** `Blive77`
- **Repository name:** `ADC-Site`
- **Description:** `Site sobre gestão de campanhas de marketing (TP3 de ADC)`
- **Public**

**c)** Deixa **desligadas** as opções **Add README**, **Add .gitignore** e **Add license**. O repositório tem de ficar vazio: o primeiro commit vem do repositório de trabalho, no passo seguinte.

**d)** Clica em **Create repository**.

### Passo B3 — Faz o primeiro commit e cria o develop

Abre um terminal dentro da pasta `ADC` do TP2:

```bash
git -C ctesp-ADC pull
git clone https://github.com/Blive77/ADC-Site
cd ADC-Site
```

O `git clone` avisa `You appear to have cloned an empty repository.` É normal: o repositório ainda está vazio.

Agora o primeiro commit, com o `README.md` inicial, e o ramo `develop`:

```bash
cp ../ctesp-ADC/site/inicial/README.md README.md
git add README.md
git commit -m "Commit inicial"
git branch -M main
git push -u origin main
git switch -c develop
git push -u origin develop
```

| Comando | O que faz |
|---|---|
| `cp ../ctesp-ADC/site/inicial/README.md README.md` | Copia o README inicial para a pasta do site |
| `git add README.md` e `git commit -m "Commit inicial"` | Grava o primeiro commit |
| `git branch -M main` | Dá ao ramo atual o nome `main` |
| `git push -u origin main` | Envia o `main` para o GitHub |
| `git switch -c develop` | Cria o ramo `develop` a partir do `main` |
| `git push -u origin develop` | Envia o `develop` para o GitHub |

**Deves ver**, no fim: `* [new branch]      develop -> develop`.

Confirma que as pastas estão no sítio certo:

```bash
python ../ctesp-ADC/site/copiar.py
```

**Deves ver** `Pastas no sítio certo.`

### Passo B4 — Adiciona o Ricardo

**a)** Abre https://github.com/Blive77/ADC-Site/settings/access

**b)** Clica em **Add people**, escreve `CabritaXgamer` e confirma.

### Passo B5 — Liga o GitHub Pages

Faz este passo antes do seguinte, enquanto o ramo principal ainda é o `main`.

**a)** Abre https://github.com/Blive77/ADC-Site/settings/pages

**b)** Em **Build and deployment**, na opção **Source**, escolhe **GitHub Actions**.

O site só aparece no ar no fim da Fase 0, quando a release `v0.1.0` chegar ao `main`.

### Passo B6 — Definições do repositório

Abre https://github.com/Blive77/ADC-Site/settings (página **General**).

**a)** **Default branch:** clica no ícone das duas setas, escolhe `develop`, clica em **Update** e confirma.

**b)** **Features:** confirma que **Issues** está marcado.

**c)** **Pull Requests:** deixa marcado só **Allow merge commits**. Desmarca **Allow squash merging** e **Allow rebase merging**.

### Passo B7 — Deixa o main publicar o site

O GitHub só deixa publicar o site a partir de ramos autorizados. Como o ramo principal passou a ser o `develop`, é preciso autorizar o `main`.

**a)** Abre https://github.com/Blive77/ADC-Site/settings/environments e clica em **github-pages**. Se não aparecer, salta este passo: o ambiente é criado na primeira publicação e, se for preciso, a página da Fase 0 diz o que fazer.

**b)** Em **Deployment branches and tags**, se estiver escolhido **Selected branches and tags**, clica em **Add deployment branch or tag rule**, escreve `main` e clica em **Add rule**. Se estiver **No restriction**, não mexas.

### Passo B8 — Protege os ramos principais

**a)** Abre https://github.com/Blive77/ADC-Site/settings/branches

**b)** Clica em **Add classic branch protection rule** (pode aparecer só como **Add rule**).

**c)** Em **Branch name pattern**, escreve `main`.

**d)** Marca **Require a pull request before merging** e, por baixo, **Require approvals** com o valor 1.

**e)** Clica em **Create**.

**f)** Repete de b) a e) para `develop`.

### Passo B9 — Cria a label e as milestones

**a)** Abre https://github.com/Blive77/ADC-Site/labels, clica em **New label** e cria:

| Name | Description | Color |
|---|---|---|
| `tarefa` | Uma página, secção ou outro trabalho no site | `#FBCA04` |

**b)** Abre https://github.com/Blive77/ADC-Site/milestones. Para cada linha, clica em **New milestone**, preenche o título e a data, e clica em **Create milestone**. Copia os títulos tal como estão.

| Title | Due date |
|---|---|
| `Fase 0 — Arranque` | 20/12/2026 |
| `Fase 1 — Conteúdo e entrega` | 20/12/2026 |

### Passo B10 — Avisa o grupo

Diz ao Ricardo que já pode fazer a Parte A. Quando os dois tiverem terminado, começa a [Fase 0](fase-0/README.md).
