# Fase 1 — Conteúdo e entrega

A Fase 1 escreve o conteúdo do site e termina com a versão de entrega, a `v1.0.0`. No fim, o site publicado tem:

- o **guia** completo: introdução, o que é uma campanha, ciclo de vida, Planear (objetivos e público, canais, budget), Executar e medir (criativos e aprovação, métricas), glossário e a página da nossa aplicação;
- a **página inicial** com as três etapas de uma campanha;
- a **calculadora de métricas**;
- dois artigos novos no **blog** e a página **Sobre nós**.

São quatro unidades: três de conteúdo e a release. O método é o mesmo da Fase 0.

**Antes de cada experiência:** a unidade 1.1 acrescenta uma dependência (os diagramas Mermaid). Por isso, nos passos de experimentar, corre sempre `npm ci` antes de `npm start`.

## Páginas de cada um

Cada pessoa segue a sua página, do primeiro ao último passo.

| Pessoa | Página |
|---|---|
| Fabio | [fabio.md](fabio.md) |
| Tomas | [tomas.md](tomas.md) |
| Ricardo | [ricardo.md](ricardo.md) |

Os termos usados estão explicados em [O que é o quê](../../conceitos.md).

## Ordem de trabalho

As unidades assentam umas nas outras, por isso o trabalho é feito à vez, por esta ordem. Cada linha só começa quando a anterior acabou.

| Vez | Quem | O que faz | Onde está explicado |
|---|---|---|---|
| 1 | Fabio | Fazer a unidade 1.1 — Guia da gestão de campanhas | [fabio.md](fabio.md), passos 1 a 10 |
| 2 | Tomas | Rever e juntar a unidade 1.1 (de Fabio) | [tomas.md](tomas.md), passos 1 a 7 |
| 3 | Tomas | Fazer a unidade 1.2 — Página inicial e calculadora de métricas | [tomas.md](tomas.md), passos 8 a 17 |
| 4 | Ricardo | Rever e juntar a unidade 1.2 (de Tomas) | [ricardo.md](ricardo.md), passos 1 a 7 |
| 5 | Ricardo | Fazer a unidade 1.3 — Blog e página Sobre nós | [ricardo.md](ricardo.md), passos 8 a 17 |
| 6 | Fabio | Rever e juntar a unidade 1.3 (de Ricardo) | [fabio.md](fabio.md), passos 11 a 17 |
| 7 | Ricardo | Preparar a release v1.0.0 | [ricardo.md](ricardo.md), passos 18 a 26 |
| 8 | Fabio | Rever a release v1.0.0 e juntá-la ao main | [fabio.md](fabio.md), passos 18 a 25 |
| 9 | Ricardo | Publicar a release v1.0.0 e pedir o regresso ao develop | [ricardo.md](ricardo.md), passos 27 a 32 |
| 10 | Fabio | Juntar a release v1.0.0 ao develop | [fabio.md](fabio.md), passos 26 a 29 |

## Onde estão os ficheiros

Os ficheiros de cada commit estão na pasta [`ficheiros`](ficheiros/), uma subpasta por unidade e, dentro dela, uma por commit:

```text
ctesp-ADC/site/fase-1/ficheiros/
  1.1/    Guia da gestão de campanhas
    commit-1/    docs: escrever a introdução, o que é uma campanha e o ciclo de vida
    commit-2/    docs: escrever a parte Planear do guia: objetivos, público, canais e budget
    commit-3/    docs: escrever criativos, métricas e o glossário
  1.2/    Página inicial e calculadora de métricas
    commit-1/    feat: mostrar na página inicial as etapas de uma campanha e a aplicação
    commit-2/    feat: acrescentar a calculadora de métricas
    commit-3/    feat: ligar a calculadora no menu, no rodapé, na página inicial e nas métricas
  1.3/    Blog e página Sobre nós
    commit-1/    docs: acrescentar as etiquetas do blog e o artigo dos cinco erros
    commit-2/    docs: escrever o estudo de caso da campanha de Natal
    commit-3/    feat: acrescentar a página Sobre nós
  1.4/    Release v1.0.0
    commit-1/    chore(release): passar a versão para 1.0.0
    commit-2/    docs(release): registar as alterações da versão 1.0.0
    commit-3/    docs(release): atualizar o README para a versão 1.0.0
```

O comando `python ../ctesp-ADC/site/copiar.py` copia uma dessas pastas para dentro do repositório oficial. Copiar a pasta à mão, com o Explorador de Ficheiros, dá o mesmo resultado.

## Fecho da fase

Quando todas as vezes estiverem feitas, uma pessoa qualquer confirma que o repositório oficial ficou igual ao original. No terminal, dentro da pasta `ADC-Site`:

```bash
git switch develop
git pull
python ../ctesp-ADC/site/verificar.py 1.4
```

Deve aparecer `Tudo certo: o ramo 'develop' está igual ao original no fim da unidade 1.4.`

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

### Lista de verificação

- [ ] A release `v1.0.0` publicada, com a tag no `main`
- [ ] O fluxo *Publicar o site* do merge da release com um visto verde
- [ ] As duas milestones fechadas
- [ ] Todos os pull requests da fase juntos, cada um aprovado por outra pessoa do grupo (ver https://github.com/Blive77/ADC-Site/pulls?q=is%3Apr+is%3Amerged)
- [ ] `verificar.py 1.4` responde `Tudo certo`
- [ ] `npm run build` termina com `[SUCCESS]`

Quando estiver tudo, o trabalho está pronto para entregar. Fabio avisa o Claude, que confirma pela última vez que o repositório oficial ficou igual ao original, e conta os problemas que o grupo teve, para ficarem no registo das fases.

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
