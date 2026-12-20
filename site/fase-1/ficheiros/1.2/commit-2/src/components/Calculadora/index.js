import {useState} from 'react';
import styles from './styles.module.css';

/** Valores iniciais: a campanha dos cabazes de Natal, o exemplo da página Métricas. */
const EXEMPLO = {
  impressoes: 200000,
  cliques: 4000,
  conversoes: 520,
  custo: 2000,
  receita: 18200,
};

const CAMPOS = [
  {chave: 'impressoes', rotulo: 'Impressões', ajuda: 'Quantas vezes o anúncio foi mostrado'},
  {chave: 'cliques', rotulo: 'Cliques', ajuda: 'Quantas vezes alguém clicou'},
  {chave: 'conversoes', rotulo: 'Conversões', ajuda: 'Compras, inscrições ou outra ação pretendida'},
  {chave: 'custo', rotulo: 'Custo (€)', ajuda: 'Quanto se gastou na campanha'},
  {chave: 'receita', rotulo: 'Receita (€)', ajuda: 'Quanto se vendeu por causa da campanha'},
];

const numero = new Intl.NumberFormat('pt-PT', {maximumFractionDigits: 2});
const euros = new Intl.NumberFormat('pt-PT', {style: 'currency', currency: 'EUR'});

/** Divide dois números. Devolve `null` se o divisor for zero, para não mostrar "Infinity". */
function dividir(a, b) {
  return b > 0 ? a / b : null;
}

/** Calcula todas as métricas a partir dos valores escritos. */
export function calcular({impressoes, cliques, conversoes, custo, receita}) {
  const percentagem = (a, b) => (b > 0 ? (a / b) * 100 : null);
  return [
    {nome: 'CTR', valor: percentagem(cliques, impressoes), formato: 'percentagem', formula: 'cliques ÷ impressões × 100'},
    {nome: 'CPC', valor: dividir(custo, cliques), formato: 'euros', formula: 'custo ÷ cliques'},
    {nome: 'CPM', valor: impressoes > 0 ? (custo / impressoes) * 1000 : null, formato: 'euros', formula: 'custo ÷ impressões × 1000'},
    {nome: 'Taxa de conversão', valor: percentagem(conversoes, cliques), formato: 'percentagem', formula: 'conversões ÷ cliques × 100'},
    {nome: 'CPA', valor: dividir(custo, conversoes), formato: 'euros', formula: 'custo ÷ conversões'},
    {nome: 'ROI', valor: custo > 0 ? ((receita - custo) / custo) * 100 : null, formato: 'percentagem', formula: '(receita − custo) ÷ custo × 100'},
    {nome: 'ROAS', valor: dividir(receita, custo), formato: 'numero', formula: 'receita ÷ custo'},
  ];
}

function mostrar(valor, formato) {
  if (valor === null) {
    return '—';
  }
  if (formato === 'euros') {
    return euros.format(valor);
  }
  if (formato === 'percentagem') {
    return `${numero.format(valor)} %`;
  }
  return numero.format(valor);
}

export default function Calculadora() {
  const [valores, setValores] = useState(EXEMPLO);

  function mudar(chave, texto) {
    const valor = Number(texto);
    setValores({...valores, [chave]: Number.isFinite(valor) && valor >= 0 ? valor : 0});
  }

  return (
    <div className={styles.calculadora}>
      <form className={styles.campos} onSubmit={(e) => e.preventDefault()}>
        {CAMPOS.map(({chave, rotulo, ajuda}) => (
          <label key={chave} className={styles.campo}>
            <span className={styles.rotulo}>{rotulo}</span>
            <input
              type="number"
              min="0"
              step="any"
              value={valores[chave]}
              onChange={(e) => mudar(chave, e.target.value)}
            />
            <small>{ajuda}</small>
          </label>
        ))}
        <button type="button" className="button button--secondary" onClick={() => setValores(EXEMPLO)}>
          Repor o exemplo
        </button>
      </form>
      <table className={styles.resultados}>
        <thead>
          <tr>
            <th>Métrica</th>
            <th>Resultado</th>
            <th>Fórmula</th>
          </tr>
        </thead>
        <tbody>
          {calcular(valores).map(({nome, valor, formato, formula}) => (
            <tr key={nome}>
              <td>{nome}</td>
              <td className={styles.valor}>{mostrar(valor, formato)}</td>
              <td>
                <code>{formula}</code>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
