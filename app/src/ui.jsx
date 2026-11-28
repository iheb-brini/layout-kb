import { useMemo, useState } from 'react';

// Status words -> dot colour. Text always stays in ink colours; the dot carries the state.
const ROLE = {
  good: ['fetched', 'provided', 'done', 'verified', 'reproduced', 'ready', 'approved', 'measured', 'agree', 'closed', 'open copy listed'],
  warn: ['needs-owner', 'proposed', 'to-confirm', 'estimate', 'unsure', 'proposal', 'assigned', 'found', 'on-demand',
    'unknown', 'no open copy listed', 'not in index', 'running', 'active'],
  crit: ['blocked', 'unavailable', 'dead', 'invalid', 'disagree', 'mismatch', 'not-found', 'error', 'dropped',
    'unreachable', 'not in source'],
};

export function Chip({ value, label }) {
  const v = String(value ?? '');
  if (!v) return null;
  const role = Object.keys(ROLE).find((r) => ROLE[r].includes(v)) || '';
  return (
    <span className="chip"><span className={`dot ${role}`} />{label ?? v}</span>
  );
}

export function Card({ title, how, children, id }) {
  return (
    <section className="card" id={id}>
      {title && <h2>{title}</h2>}
      {how && <p className="how">{how}</p>}
      {children}
    </section>
  );
}

export function Tile({ label, value, note, onClick }) {
  const Tag = onClick ? 'button' : 'div';
  return (
    <Tag className="tile" onClick={onClick} type={onClick ? 'button' : undefined}>
      <div className="label">{label}</div>
      <div className="value">{value}</div>
      <div className="note">{note}</div>
    </Tag>
  );
}

export function Link({ href, children }) {
  if (!href || !/^https?:\/\//.test(href)) return null;
  return <a href={href} target="_blank" rel="noopener noreferrer">{children || href}</a>;
}

export const Doi = ({ doi }) => (doi ? <Link href={`https://doi.org/${doi}`}>{doi}</Link> : null);
export const Code = ({ children }) => (children ? <code>{children}</code> : null);

function cmp(a, b) {
  const na = Number(a), nb = Number(b);
  if (a !== '' && b !== '' && !Number.isNaN(na) && !Number.isNaN(nb)) return na - nb;
  return String(a ?? '').localeCompare(String(b ?? ''));
}

/** cols: [{key, label, render?, num?, wide?, nw?, sortKey?}] */
export function Table({ cols, rows, empty, rowKey }) {
  const [sort, setSort] = useState(null);
  const sorted = useMemo(() => {
    if (!sort) return rows;
    const c = cols.find((x) => x.label === sort.label);
    const get = c.sortKey || ((r) => r[c.key]);
    const out = [...rows].sort((a, b) => cmp(get(a), get(b)));
    return sort.dir === 'desc' ? out.reverse() : out;
  }, [rows, sort, cols]);
  if (!rows.length) return <div className="empty">{empty || 'Nothing here yet.'}</div>;
  const click = (c) => {
    if (!c.key && !c.sortKey) return;
    setSort((s) => (s && s.label === c.label ? (s.dir === 'asc' ? { label: c.label, dir: 'desc' } : null) : { label: c.label, dir: 'asc' }));
  };
  return (
    <div className="scroll">
      <table>
        <thead>
          <tr>
            {cols.map((c) => {
              const canSort = Boolean(c.key || c.sortKey);
              const mark = sort && sort.label === c.label ? (sort.dir === 'asc' ? ' ▲' : ' ▼') : '';
              return (
                <th key={c.label} className={`${c.num ? 'num' : ''} ${canSort ? 'sortable' : ''}`}
                  onClick={() => click(c)} aria-sort={mark ? (sort.dir === 'asc' ? 'ascending' : 'descending') : undefined}>
                  {c.label}{mark}
                </th>
              );
            })}
          </tr>
        </thead>
        <tbody>
          {sorted.map((r, i) => (
            <tr key={rowKey ? rowKey(r) : i}>
              {cols.map((c) => (
                <td key={c.label} className={[c.num && 'num', c.wide && 'wide', c.nw && 'nw'].filter(Boolean).join(' ')}>
                  {c.render ? c.render(r) : r[c.key]}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

/** A table with dropdown filters and a search box above it. */
export function FilterTable({ rows, cols, selects = [], search = [], empty, rowKey }) {
  const [state, setState] = useState(() => Object.fromEntries(selects.map((s) => [s.key, s.initial ?? ''])));
  const [q, setQ] = useState('');
  const options = useMemo(
    () => Object.fromEntries(selects.map((s) => [s.key, [...new Set(rows.map((r) => String(r[s.key] ?? '')))].sort()])),
    [rows, selects],
  );
  const shown = rows.filter((r) => {
    for (const [k, v] of Object.entries(state)) if (v !== '' && String(r[k] ?? '') !== v) return false;
    if (q && !search.some((k) => String(r[k] ?? '').toLowerCase().includes(q.toLowerCase()))) return false;
    return true;
  });
  return (
    <div>
      <div className="filters">
        {selects.map((s) => (
          <select key={s.key} aria-label={s.label} value={state[s.key]}
            onChange={(e) => setState((st) => ({ ...st, [s.key]: e.target.value }))}>
            <option value="">{s.label}: all</option>
            {options[s.key].map((v) => <option key={v} value={v}>{v || '(blank)'}</option>)}
          </select>
        ))}
        {search.length > 0 && (
          <input type="search" placeholder="Search" aria-label="Search" value={q} onChange={(e) => setQ(e.target.value)} />
        )}
        <span className="count">{shown.length} of {rows.length}</span>
      </div>
      <Table cols={cols} rows={shown} empty={empty} rowKey={rowKey} />
    </div>
  );
}

export const SERIES = [
  { key: 'done', name: 'done', color: 'var(--s3)' },
  { key: 'assigned', name: 'assigned', color: 'var(--s2)' },
  { key: 'open', name: 'open', color: 'var(--s1)' },
];

/** Segmented bar of a block's queue, with a hover/focus tooltip. */
export function LeadBar({ block }) {
  const [tip, setTip] = useState(false);
  const total = SERIES.reduce((s, x) => s + block[x.key], 0);
  const label = `${block.id} leads in queue: ${SERIES.map((s) => `${block[s.key]} ${s.name}`).join(', ')}`;
  return (
    <div className={`seg ${total ? '' : 'none'}`} tabIndex={0} role="img" aria-label={label}
      onPointerEnter={() => setTip(true)} onPointerLeave={() => setTip(false)}
      onFocus={() => setTip(true)} onBlur={() => setTip(false)}>
      {SERIES.filter((s) => block[s.key]).map((s) => (
        <i key={s.key} style={{ flex: `${block[s.key]} 1 0`, background: s.color }} />
      ))}
      {tip && (
        <div className="tip">
          <div className="t">{block.id} leads in queue</div>
          {SERIES.map((s) => (
            <div className="r" key={s.key}><span className="k" style={{ background: s.color }} /><b>{block[s.key]}</b>{s.name}</div>
          ))}
        </div>
      )}
    </div>
  );
}

export function Meter({ n, max }) {
  const share = max ? n / max : 0;
  return (
    <span className="meter" role="img" aria-label={`${n} of ${max}`}>
      <span className="track"><span className={`fill ${share >= 0.8 ? 'over' : ''}`} style={{ width: `${Math.min(100, share * 100)}%` }} /></span>
      {n} / {max}
    </span>
  );
}
