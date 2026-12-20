import clsx from 'clsx';
import Link from '@docusaurus/Link';
import Heading from '@theme/Heading';
import styles from './styles.module.css';

/**
 * As três etapas de uma campanha, mostradas em cartões na página inicial.
 * Cada cartão tem um ícone, um título, um texto curto e uma ligação para o guia.
 */
const ETAPAS = [
  {
    titulo: 'Planear',
    texto: 'Defina um objetivo SMART, conheça o público, escolha os canais e divida o budget.',
    ligacao: '/guia/category/planear',
    icone: (
      <svg viewBox="0 0 48 48" aria-hidden="true">
        <circle cx="24" cy="24" r="18" fill="none" stroke="currentColor" strokeWidth="3" />
        <circle cx="24" cy="24" r="10" fill="none" stroke="currentColor" strokeWidth="3" />
        <circle cx="24" cy="24" r="3" fill="currentColor" />
      </svg>
    ),
  },
  {
    titulo: 'Criar',
    texto: 'Produza criativos com uma mensagem clara e faça-os passar pela aprovação do cliente.',
    ligacao: '/guia/executar-e-medir/criativos-e-aprovacao',
    icone: (
      <svg viewBox="0 0 48 48" aria-hidden="true">
        <path d="M10 38l4-12L32 8l8 8-18 18z" fill="none" stroke="currentColor" strokeWidth="3" strokeLinejoin="round" />
        <path d="M28 12l8 8" stroke="currentColor" strokeWidth="3" />
      </svg>
    ),
  },
  {
    titulo: 'Medir',
    texto: 'Acompanhe as métricas certas, do CTR ao ROI, e escreva o relatório final.',
    ligacao: '/guia/executar-e-medir/metricas',
    icone: (
      <svg viewBox="0 0 48 48" aria-hidden="true">
        <path d="M8 40h32" stroke="currentColor" strokeWidth="3" strokeLinecap="round" />
        <rect x="11" y="26" width="6" height="10" fill="currentColor" />
        <rect x="21" y="18" width="6" height="18" fill="currentColor" />
        <rect x="31" y="10" width="6" height="26" fill="currentColor" />
      </svg>
    ),
  },
];

function Etapa({titulo, texto, ligacao, icone}) {
  return (
    <div className={clsx('col col--4', styles.coluna)}>
      <Link to={ligacao} className={styles.cartao}>
        <div className={styles.icone}>{icone}</div>
        <Heading as="h3">{titulo}</Heading>
        <p>{texto}</p>
      </Link>
    </div>
  );
}

export default function Etapas() {
  return (
    <section className={styles.etapas}>
      <div className="container">
        <Heading as="h2" className="text--center">
          Uma campanha em três etapas
        </Heading>
        <div className="row">
          {ETAPAS.map((etapa) => (
            <Etapa key={etapa.titulo} {...etapa} />
          ))}
        </div>
      </div>
    </section>
  );
}
