// @ts-check
// Configuração do site. Documentação de todas as opções:
// https://docusaurus.io/docs/api/docusaurus-config

import {themes as prismThemes} from 'prism-react-renderer';

/** Endereço do repositório no GitHub, usado nas ligações "Editar esta página". */
const repositorio = 'https://github.com/Blive77/ADC-Site';

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Gestão de Campanhas',
  tagline: 'Planear, lançar e medir campanhas de marketing, passo a passo',
  favicon: 'img/favicon.svg',

  future: {
    v4: true,
  },

  // Endereço público do site, no GitHub Pages: https://blive77.github.io/ADC-Site/
  url: 'https://blive77.github.io',
  baseUrl: '/ADC-Site/',
  trailingSlash: false,

  // Dono e nome do repositório, usados na publicação no GitHub Pages.
  organizationName: 'Blive77',
  projectName: 'ADC-Site',

  // Uma ligação partida faz falhar a construção do site, para nunca chegar ao ar.
  onBrokenLinks: 'throw',
  onBrokenAnchors: 'throw',
  markdown: {
    // Permite desenhar diagramas com blocos de código ```mermaid.
    mermaid: true,
    hooks: {
      onBrokenMarkdownLinks: 'throw',
    },
  },
  themes: ['@docusaurus/theme-mermaid'],

  // O site está todo em português de Portugal.
  i18n: {
    defaultLocale: 'pt-PT',
    locales: ['pt-PT'],
    localeConfigs: {
      'pt-PT': {
        label: 'Português',
        htmlLang: 'pt-PT',
      },
    },
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          routeBasePath: 'guia',
          sidebarPath: './sidebars.js',
          editUrl: `${repositorio}/edit/develop/`,
          showLastUpdateTime: true,
        },
        blog: {
          showReadingTime: true,
          blogTitle: 'Blog',
          blogDescription: 'Artigos sobre gestão de campanhas de marketing',
          blogSidebarTitle: 'Artigos recentes',
          feedOptions: {
            type: ['rss', 'atom'],
            xslt: true,
          },
          editUrl: `${repositorio}/edit/develop/`,
          onInlineTags: 'warn',
          onInlineAuthors: 'warn',
          onUntruncatedBlogPosts: 'warn',
        },
        theme: {
          customCss: './src/css/custom.css',
        },
        sitemap: {
          changefreq: 'weekly',
          priority: 0.5,
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      metadata: [
        {name: 'keywords', content: 'marketing, campanhas, publicidade, budget, criativos, métricas'},
        {name: 'description', content: 'Guia prático de gestão de campanhas de marketing.'},
      ],
      colorMode: {
        respectPrefersColorScheme: true,
      },
      docs: {
        sidebar: {
          hideable: true,
        },
      },
      navbar: {
        title: 'Gestão de Campanhas',
        logo: {
          alt: 'Logótipo do site Gestão de Campanhas',
          src: 'img/logo.svg',
        },
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'guia',
            position: 'left',
            label: 'Guia',
          },
          {to: '/calculadora', label: 'Calculadora', position: 'left'},
          {to: '/blog', label: 'Blog', position: 'left'},
          {to: '/sobre', label: 'Sobre nós', position: 'right'},
          {
            href: repositorio,
            label: 'GitHub',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Guia',
            items: [
              {
                label: 'Começar',
                to: '/guia/intro',
              },
              {
                label: 'Métricas',
                to: '/guia/executar-e-medir/metricas',
              },
              {
                label: 'Calculadora',
                to: '/calculadora',
              },
            ],
          },
          {
            title: 'Mais',
            items: [
              {
                label: 'Blog',
                to: '/blog',
              },
              {
                label: 'Sobre nós',
                to: '/sobre',
              },
              {
                label: 'Código do site',
                href: repositorio,
              },
              {
                label: 'A aplicação no GitHub',
                href: 'https://github.com/Blive77/ADC-TrabGrupo',
              },
            ],
          },
        ],
        copyright: `Copyright © ${new Date().getFullYear()} Trabalho de Grupo UAlg — Ambientes de Desenvolvimento Colaborativo. Feito com Docusaurus.`,
      },
      mermaid: {
        theme: {light: 'neutral', dark: 'dark'},
      },
      prism: {
        theme: prismThemes.github,
        darkTheme: prismThemes.dracula,
      },
    }),
};

export default config;
