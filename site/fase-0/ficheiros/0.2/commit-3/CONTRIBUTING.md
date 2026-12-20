# Como contribuir

Este documento descreve a forma de trabalhar neste repositório: ramos, commits, pull requests e releases.

## Ramos

Segue-se o modelo Git Flow.

| Ramo | Para que serve | Como recebe alterações |
|---|---|---|
| `main` | Versões publicadas. Cada merge no `main` publica o site | Só por pull request de um ramo `release/*` |
| `develop` | Integração do trabalho em curso | Só por pull request de ramos `feature/*` e `fix/*` |
| `feature/<ID>-<descrição>` | Uma página, secção ou tarefa | Commits diretos de quem a desenvolve |
| `fix/<descrição>` | Correção de um erro | Commits diretos de quem a corrige |
| `release/vX.Y.Z` | Preparação de uma versão | Commits de atualização da versão e do registo de alterações |

Nomes de ramos em minúsculas, sem acentos e com hífenes. O ID é o da tarefa:

```
feature/1.1-guia
fix/ligacao-partida-no-blog
release/v1.0.0
```

Nunca se faz commit diretamente em `main` nem em `develop`.

## Ciclo de uma tarefa

1. **Issue.** Criar a issue da tarefa, com o modelo *Tarefa*, e atribuí-la a quem a vai fazer.
2. **Ramo.** Criar o ramo a partir do `develop` atualizado:

   ```bash
   git switch develop
   git pull
   git switch -c feature/1.1-guia
   ```

3. **Commits.** Fazer commits pequenos, cada um com um só propósito.
4. **Verificar.** Antes de enviar, correr `npm run build` e ver as páginas com `npm start`.
5. **Push.** Enviar o ramo com `git push -u origin feature/1.1-guia`.
6. **Pull request.** Abrir o pull request para `develop`, preencher o modelo e escrever `Closes #<número da issue>`.
7. **Revisão.** Outro membro da equipa lê as alterações, abre o site no seu computador e aprova ou pede correções.
8. **Merge.** Com a aprovação e a verificação automática a verde, juntar com *merge commit* ("Create a merge commit") e apagar o ramo.

## Mensagens de commit

Formato: `tipo: descrição curta no infinitivo`.

| Tipo | Quando usar |
|---|---|
| `feat` | Página, secção ou componente novo |
| `docs` | Texto do guia, do blog, do README ou deste ficheiro |
| `fix` | Correção de um erro |
| `style` | Cores, tipos de letra e outros estilos |
| `ci` | Fluxos do GitHub Actions |
| `chore` | Configuração, dependências e versão |

Exemplos:

```
docs: escrever a página do ciclo de vida de uma campanha
feat: acrescentar a calculadora de ROI
ci: construir o site em cada pull request
```

Não se faz commit de ficheiros gerados: `node_modules/`, `build/` e `.docusaurus/` estão no `.gitignore`.

## Escrever páginas

- As páginas do guia ficam em `docs/`, em Markdown (`.md`). O campo `sidebar_position` define a ordem no menu.
- Os artigos do blog ficam em `blog/`, com o nome `AAAA-MM-DD-titulo.md`. Os autores e as etiquetas têm de estar definidos em `blog/authors.yml` e `blog/tags.yml`.
- Uma ligação partida faz falhar a construção do site. Corre `npm run build` antes de enviar.

## Releases

1. Criar o ramo `release/vX.Y.Z` a partir do `develop`.
2. Atualizar a versão no `package.json` e no `package-lock.json` (`npm version X.Y.Z --no-git-tag-version`), o `CHANGELOG.md` e o README.
3. Abrir um pull request para `main`. Depois do merge, o site é publicado automaticamente.
4. Publicar a release no GitHub, com a tag `vX.Y.Z` no `main`.
5. Trazer a release de volta para o `develop` com um pull request de `main` para `develop`.
