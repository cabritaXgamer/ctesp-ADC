import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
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
        </div>
      </div>
    </header>
  );
}

export default function Inicio() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout title="Início" description={siteConfig.tagline}>
      <Cabecalho />
    </Layout>
  );
}
