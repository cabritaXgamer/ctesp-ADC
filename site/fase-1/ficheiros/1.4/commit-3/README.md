# Gestão de Campanhas — o site

> [!IMPORTANT]
> O objetivo deste projeto era aprender a usar corretamente o Git e o GitHub para organizar e gerir um projeto em equipa: ramos (Git Flow), issues, milestones, pull requests com revisão e releases. Todo o conteúdo e o código foram escritos com a ajuda de ferramentas de inteligência artificial.

Site sobre gestão de campanhas de marketing, feito com o [Docusaurus](https://docusaurus.io/). É o terceiro trabalho prático (TP3) da unidade curricular de Ambientes de Desenvolvimento Colaborativo, na Universidade do Algarve.

**Site publicado:** https://blive77.github.io/ADC-Site/

O tema é o mesmo da aplicação desenvolvida no TP2, o [Gestor de Campanhas](https://github.com/Blive77/ADC-TrabGrupo).

## O que tem o site

| Secção | Conteúdo |
|---|---|
| Página inicial | As três etapas de uma campanha e a ligação para a aplicação do TP2 |
| Guia | Como se planeia, lança e mede uma campanha de marketing, com glossário |
| Calculadora | Calcula o CTR, o CPC, o CPM, a taxa de conversão, o CPA, o ROI e o ROAS |
| Blog | Artigos sobre o tema, incluindo um estudo de caso |
| Sobre nós | A equipa e a forma como o site foi feito |

## Correr o site no computador

É preciso o [Node.js](https://nodejs.org/) 20 ou superior.

```bash
npm ci
npm start
```

| Comando | O que faz |
|---|---|
| `npm ci` | Instala as dependências, nas versões exatas do `package-lock.json` |
| `npm start` | Arranca o site em http://localhost:3000/ADC-Site/ e atualiza-o a cada alteração |
| `npm run build` | Constrói o site final na pasta `build`. Falha se houver uma ligação partida |
| `npm run serve` | Mostra o site construído pelo `npm run build` |

## Estrutura

```text
docs/                  páginas do guia (Markdown)
blog/                  artigos do blog, autores e etiquetas
src/pages/             páginas soltas, como a página inicial
src/components/        componentes React usados nas páginas
src/css/custom.css     cores e estilos do site
static/img/            imagens, logótipo e ícone
docusaurus.config.js   configuração do site
sidebars.js            menu lateral do guia
.github/workflows/     verificação dos pull requests e publicação
```

## Publicação

O site é publicado no GitHub Pages pelo GitHub Actions:

- em cada **pull request**, o fluxo *Verificar o site* constrói o site e confirma que não há erros;
- quando o **`main`** recebe uma versão nova, o fluxo *Publicar o site* constrói-o e publica-o.

## Versões

| Versão | O que trouxe |
|---|---|
| v0.1.0 | Site criado, configurado e publicado no GitHub Pages |
| **v1.0.0** | Guia completo, calculadora de métricas, blog e página Sobre nós. Versão de entrega |

O detalhe de cada versão está no [CHANGELOG.md](CHANGELOG.md).

## Como contribuir

A forma de trabalhar (ramos, commits, pull requests e releases) está em [CONTRIBUTING.md](CONTRIBUTING.md).

## Equipa

| Nome | GitHub |
|---|---|
| Fabio | [blive77](https://github.com/blive77) |
| Tomas | [GLKIIRA](https://github.com/GLKIIRA) |
| Ricardo | [CabritaXgamer](https://github.com/CabritaXgamer) |
