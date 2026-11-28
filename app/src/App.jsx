import { useCallback, useEffect, useState } from 'react';
import { Cards, Leads, Overview, Papers, Resources, Tasks, Validate } from './tabs.jsx';

const TABS = [
  { id: 'overview', label: 'Overview' },
  { id: 'tasks', label: 'Your tasks' },
  { id: 'validate', label: 'To validate' },
  { id: 'papers', label: 'Papers' },
  { id: 'leads', label: 'Leads' },
  { id: 'cards', label: 'Cards' },
  { id: 'resources', label: 'Experiments and resources' },
];

function readSeen() {
  try { return localStorage.getItem('lkb-seen') || ''; } catch { return ''; }
}

function counts(D) {
  const T = D.tasks, V = D.validate;
  const openChecks = T.checklist.filter((c) => !c.done).length;
  return {
    tasks: T.papers_needed.length + T.blocked.length + T.decisions.length + openChecks
      + T.experiments.length + T.machines.length + T.environments.length,
    validate: V.cards_found.length + V.proposals.length
      + V.legacy_checks.filter((c) => c.verdict === 'disagree').length + V.holds.length,
  };
}

export default function App() {
  const [D, setD] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [tab, setTab] = useState(() => (TABS.some((t) => t.id === location.hash.slice(1)) ? location.hash.slice(1) : 'overview'));
  const [seen, setSeen] = useState(readSeen);

  const load = useCallback(async () => {
    setLoading(true);
    try {
      const r = await fetch('/api/data', { cache: 'no-store' });
      if (!r.ok) throw new Error(`The server answered ${r.status}.`);
      setD(await r.json());
      setError('');
    } catch (e) {
      setError(`Could not read the repository data: ${e.message} Is python scripts/dashboard.py --serve running?`);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { load(); }, [load]);
  useEffect(() => {
    const onHash = () => { const h = location.hash.slice(1); if (TABS.some((t) => t.id === h)) setTab(h); };
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);
  useEffect(() => {
    const onFocus = () => load();
    window.addEventListener('focus', onFocus);
    return () => window.removeEventListener('focus', onFocus);
  }, [load]);

  const go = (id) => { setTab(id); history.replaceState(null, '', `#${id}`); window.scrollTo({ top: 0 }); };
  const markSeen = () => { try { localStorage.setItem('lkb-seen', D.today); } catch { /* storage blocked */ } setSeen(D.today); };
  const n = D ? counts(D) : {};

  return (
    <>
      <header className="top">
        <div className="top-inner">
          <div className="title-row">
            <div>
              <h1>Layout-KB overview</h1>
              <div className="sub">{D ? `${D.phase} · data read ${D.generated}` : 'Reading the repository…'}</div>
            </div>
            <div className="actions">
              <span>{loading ? 'Reloading…' : 'Reloads when you return to this tab'}</span>
              <button className="btn" type="button" onClick={load} disabled={loading}>Reload data</button>
            </div>
          </div>
          <nav className="tabs" role="tablist" aria-label="Sections">
            {TABS.map((t) => (
              <button key={t.id} className="tab" role="tab" type="button" aria-selected={tab === t.id} onClick={() => go(t.id)}>
                {t.label}{n[t.id] != null && <span className="badge">{n[t.id]}</span>}
              </button>
            ))}
          </nav>
        </div>
      </header>
      <main>
        {error && <div className="banner" role="alert">{error}</div>}
        {!D && !error && <div className="loading">Loading…</div>}
        {D && tab === 'overview' && <Overview D={D} seen={seen} markSeen={markSeen} go={go} />}
        {D && tab === 'tasks' && <Tasks D={D} />}
        {D && tab === 'validate' && <Validate D={D} seen={seen} />}
        {D && tab === 'papers' && <Papers D={D} />}
        {D && tab === 'leads' && <Leads D={D} />}
        {D && tab === 'cards' && <Cards D={D} />}
        {D && tab === 'resources' && <Resources D={D} />}
      </main>
    </>
  );
}
