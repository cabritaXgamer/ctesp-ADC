import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import Etapas from '@site/src/components/Etapas';
import styles from './index.module.css';

/** Faixa do topo da página inicial: título, subtítulo e botão para o guia. */
function Cabecalho() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          {siteConfig.title}
        </Heading>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link className="button button--secondary button--lg" to="/guia/intro">
            Começar o guia
          </Link>
          <Link className={clsx('button button--outline button--lg', styles.botaoClaro)} to="/calculadora">
            Calculadora de métricas
          </Link>
        </div>
      </div>
    </header>
  );
}

/** Faixa que apresenta a aplicação desenvolvida pelo grupo no TP2. */
function Aplicacao() {
  return (
    <section className={styles.aplicacao}>
      <div className="container text--center">
        <Heading as="h2">Do guia à prática</Heading>
        <p>
          O grupo desenvolveu o <strong>Gestor de Campanhas</strong>, uma aplicação de consola em Python
          que segue estas etapas: pedidos, aprovações, criativos, budget e relatórios.
        </p>
        <Link className="button button--primary button--outline" to="/guia/a-nossa-aplicacao">
          Conhecer a aplicação
        </Link>
      </div>
    </section>
  );
}

export default function Inicio() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout title="Início" description={siteConfig.tagline}>
      <Cabecalho />
      <main>
        <Etapas />
        <Aplicacao />
      </main>
    </Layout>
  );
}
