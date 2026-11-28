import { Card, Chip, Code, Doi, FilterTable, LeadBar, Link, Meter, SERIES, Table, Tile } from './ui.jsx';

const strip = (s) => String(s ?? '').replace(/[`*]/g, '');
const saveAs = (p) => <Code>{`data/papers/${p.key}.pdf`}</Code>;

export function Overview({ D, seen, markSeen, go }) {
  const T = D.tasks, V = D.validate;
  const cards = D.cards.length;
  const verified = D.cards.filter((c) => ['verified', 'reproduced'].includes(c.status)).length;
  const queued = D.leads.filter((l) => l.status === 'open' || l.status === 'assigned').length;
  const openChecks = T.checklist.filter((c) => !c.done).length;
  const closed = D.blocks.filter((b) => b.status === 'closed').length;
  const isNew = (d) => d && (!seen || d > seen);
  const recent = D.recent.slice(0, 15);
  const doneChecks = T.checklist.length - openChecks;
  return (
    <>
      <div className="tiles">
        <Tile label="Cards" value={cards} note={`${verified} verified or reproduced`} onClick={() => go('cards')} />
        <Tile label="Leads waiting in the queue" value={queued} note={`${V.proposals.length} more proposed, not yet ranked`} onClick={() => go('leads')} />
        <Tile label="Papers you must fetch" value={T.papers_needed.length}
          note={`${T.papers_likely.length} more in ${D.current_block} have no open copy listed`} onClick={() => go('tasks')} />
        <Tile label="Experiments awaiting approval" value={D.experiments.filter((e) => e.status === 'proposed').length}
          note={`${T.experiments.length} belong to ${D.phase_label}`} onClick={() => go('resources')} />
        <Tile label={`${D.phase_label} checklist`} value={`${doneChecks} / ${T.checklist.length}`}
          note={<span className="progress" style={{ display: 'block' }}><span style={{ width: `${T.checklist.length ? (100 * doneChecks) / T.checklist.length : 0}%` }} /></span>}
          onClick={() => go('tasks')} />
        <Tile label="Blocks closed" value={`${closed} / ${D.blocks.length}`} note={`current block: ${D.current_block}`} />
      </div>

      <Card title="Blocks" how="One row per knowledge block. Counts come from cards/, leads/ and legacy/leads/. Click a column to sort.">
        <div className="legend">
          {SERIES.map((s) => <span key={s.key}><span className="sw" style={{ background: s.color }} />{s.name}</span>)}
          <span>“Proposed” = in leads/inbox, waiting for the curator · “Staged” = legacy leads held until the block opens</span>
        </div>
        <Table rowKey={(b) => b.id} rows={D.blocks} cols={[
          { label: 'Block', key: 'id', render: (b) => (<span><b>{b.id}</b> {b.name}<br /><span className="small">{b.scheduled}</span></span>) },
          { label: 'Status', key: 'status', render: (b) => <Chip value={b.status} /> },
          { label: 'Cards', key: 'cards', num: true },
          { label: 'Verified', key: 'verified', num: true },
          { label: 'Leads in queue', render: (b) => <LeadBar block={b} /> },
          { label: 'Done', key: 'done', num: true },
          { label: 'Open', sortKey: (b) => b.open + b.assigned, render: (b) => b.open + b.assigned, num: true },
          { label: 'Blocked', key: 'blocked', num: true },
          { label: 'Proposed', key: 'proposals', num: true },
          { label: 'Staged', key: 'staged', num: true },
          { label: 'Papers carded (budget)', sortKey: (b) => b.papers_carded, render: (b) => <Meter n={b.papers_carded} max={b.paper_budget} /> },
        ]} />
      </Card>

      <Card title="Recent changes" how={seen ? `Items dated after ${seen} are marked new.` : 'Everything is marked new until you press “Mark all as seen”.'}>
        <Table rows={recent} empty="No cards, finished leads or runs yet. They appear here as agents work." cols={[
          { label: 'Date', key: 'date', render: (r) => (<span className="nw">{r.date}{isNew(r.date) && <span className="new">new</span>}</span>) },
          { label: 'What', key: 'kind' },
          { label: 'Item', key: 'text', wide: true },
          { label: 'File', render: (r) => <Code>{r.path}</Code> },
        ]} />
        {recent.length > 0 && <p><button className="btn" type="button" onClick={markSeen}>Mark all as seen</button></p>}
      </Card>
    </>
  );
}

export function Tasks({ D }) {
  const T = D.tasks;
  const paperCols = [
    { label: 'Paper', key: 'title', wide: true },
    { label: 'Year', key: 'year' },
    { label: 'Block', key: 'block' },
    { label: 'Why', nw: true, render: (p) => p.reason || (p.precheck === 'closed' ? 'no open copy listed' : p.precheck === 'not-found' ? 'not in the index' : '') },
    { label: 'DOI (candidate)', key: 'doi_candidate', render: (p) => <Doi doi={p.doi_candidate} /> },
    { label: 'Save the file as', render: saveAs },
  ];
  const openChecks = T.checklist.filter((c) => !c.done).length;
  const groups = [...new Set(T.checklist.map((c) => c.group))];
  return (
    <>
      <Card title="Papers to fetch" how="Save each file under the name shown, then run: python scripts/papers.py sync. The sheet is papers/access.csv.">
        <h3>Reported unreachable by an agent ({T.papers_needed.length})</h3>
        <Table rows={T.papers_needed} cols={paperCols} empty="No agent has reported an unreachable paper." rowKey={(p) => p.key} />
        <details open>
          <summary>Probably needed for {D.current_block}: {T.papers_likely.length} papers with no open copy listed</summary>
          <p className="how">From an automatic index lookup, not from an attempt to download. Fetching these ahead of time saves a blocked lead each.</p>
          <Table rows={T.papers_likely} cols={paperCols} empty="None." rowKey={(p) => p.key} />
        </details>
      </Card>

      <Card title={`Blocked leads (${T.blocked.length})`} how="Each one stopped for a reason only you can settle.">
        <Table rows={T.blocked} empty="No blocked leads." cols={[
          { label: 'Lead', key: 'ref', nw: true }, { label: 'Block', key: 'block' }, { label: 'Kind', key: 'kind' },
          { label: 'About', key: 'label', wide: true }, { label: 'Reason', key: 'outcome', wide: true },
        ]} />
      </Card>

      <Card title={`Approvals and environments for ${D.phase_label}`}
        how="Edit the files under resources/. Set an experiment to approved and name its machine; set an environment to ready.">
        <h3>Experiments proposed ({T.experiments.length})</h3>
        <Table rows={T.experiments} empty="No experiment is waiting for this phase." cols={[
          { label: 'Id', key: 'id', nw: true }, { label: 'Experiment', key: 'title', wide: true }, { label: 'Tier', key: 'tier' },
          { label: 'GPU class', key: 'gpu_class' }, { label: 'Environment', key: 'env' }, { label: 'Needs first', key: 'depends_on', wide: true },
        ]} />
        <h3>Machines to describe ({T.machines.length})</h3>
        <Table rows={T.machines} empty="All machines are described." cols={[
          { label: 'Tier', key: 'tier' }, { label: 'Machine', key: 'name' }, { label: 'Use for', key: 'use_for', wide: true },
          { label: 'What is missing', key: 'notes', wide: true },
        ]} />
        <h3>Environments to prepare ({T.environments.length})</h3>
        <Table rows={T.environments} empty="No environment is due this phase." cols={[
          { label: 'Environment', key: 'env' }, { label: 'Purpose', key: 'purpose', wide: true }, { label: 'Tiers', key: 'tiers' },
          { label: 'System packages', key: 'system_packages' }, { label: 'Python packages', key: 'python_packages', wide: true },
        ]} />
      </Card>

      <Card title={`${D.phase_label} checklist (${T.checklist.length - openChecks} of ${T.checklist.length} done)`}
        how="From docs/ROADMAP.md. Tick an item there by changing [ ] to [x].">
        {groups.map((g) => (
          <div key={g}>
            <h3>{g || 'Items'}</h3>
            <ul className="check">
              {T.checklist.filter((c) => c.group === g).map((c) => <li key={c.text} className={c.done ? 'done' : ''}>{strip(c.text)}</li>)}
            </ul>
          </div>
        ))}
      </Card>

      <Card title={`Decisions waiting on you (${T.decisions.length})`} how="From section 9 of docs/ROADMAP.md.">
        <Table rows={T.decisions} empty="No open decisions." cols={[
          { label: 'Decision', key: 'title', render: (d) => <b>{d.title}</b> }, { label: 'Detail', render: (d) => strip(d.text), wide: true },
        ]} />
      </Card>
    </>
  );
}

export function Validate({ D, seen }) {
  const V = D.validate;
  const counts = V.legacy_checks.reduce((a, c) => ({ ...a, [c.verdict]: (a[c.verdict] || 0) + 1 }), {});
  const isNew = (d) => d && (!seen || d > seen);
  return (
    <>
      <Card title={`Cards awaiting verification (${V.cards_found.length})`}
        how="Status “found”: written by one agent, not yet checked against the source. Spot-check from here.">
        <Table rows={V.cards_found} rowKey={(c) => c.path} empty="No cards yet. They appear here when the first scout lead finishes." cols={[
          { label: 'Card', key: 'id', render: (c) => <span>{c.id}{isNew(c.updated) && <span className="new">new</span>}</span> },
          { label: 'Type', key: 'type' }, { label: 'Title', key: 'title', wide: true }, { label: 'Blocks', render: (c) => c.blocks.join(', ') },
          { label: 'Updated', key: 'updated' }, { label: 'By', key: 'created_by' }, { label: 'File', render: (c) => <Code>{c.path}</Code> },
        ]} />
      </Card>
      <Card title={`Proposed leads waiting for the curator (${V.proposals.length})`} how="Files in leads/inbox/. The curator ranks them; you can reorder afterwards.">
        <FilterTable rows={V.proposals} rowKey={(l) => l.ref} selects={[{ key: 'kind', label: 'Kind' }, { key: 'priority', label: 'Priority' }]}
          search={['ref', 'label']} empty="No proposals waiting." cols={[
            { label: 'File', key: 'ref' }, { label: 'Block', key: 'block' }, { label: 'Kind', key: 'kind' },
            { label: 'About', key: 'label', wide: true }, { label: 'Priority', key: 'priority', num: true }, { label: 'Hints', key: 'hints', num: true },
          ]} />
      </Card>
      <Card title={`Legacy check results (${V.legacy_checks.length} claims checked)`}
        how={`Scouts compare each old card with the primary source. ${counts.agree || 0} agree, ${counts.disagree || 0} disagree, ${counts['not in source'] || 0} not in source. Agreements are not listed.`}>
        <Table rows={V.legacy_checks.filter((c) => c.verdict !== 'agree')} empty="No scout has compared a legacy card yet." cols={[
          { label: 'Old file', render: (c) => <Code>{c.legacy}</Code> }, { label: 'Old claim', key: 'claim', wide: true },
          { label: 'Source says', key: 'source_says', wide: true }, { label: 'Verdict', key: 'verdict', render: (c) => <Chip value={c.verdict} /> },
          { label: 'Log', render: (c) => <Code>{c.log}</Code> },
        ]} />
      </Card>
      <div className="two">
        <Card title={`Old items held without a lead (${V.holds.length})`} how="In scope, but with no place in the current card types. Decide per item.">
          <Table rows={V.holds} cols={[
            { label: 'Item', key: 'name' }, { label: 'Block', key: 'block' }, { label: 'Reason', key: 'reason', wide: true },
          ]} />
        </Card>
        <Card title={`Old identifiers that failed the registry check (${V.id_failed.length})`} how="Already removed from the leads.">
          <Table rows={V.id_failed} cols={[
            { label: 'Id', key: 'id', nw: true }, { label: 'Old card says', key: 'legacy_title', wide: true },
            { label: 'Registry says', render: (r) => r.registry_title || 'not found', wide: true },
            { label: 'Result', key: 'result', render: (r) => <Chip value={r.result} /> },
          ]} />
        </Card>
      </div>
    </>
  );
}

const lookup = (p) => (p.precheck === 'open' ? 'open copy listed' : p.precheck === 'closed' ? 'no open copy listed' : p.precheck === 'not-found' ? 'not in index' : '');

export function Papers({ D }) {
  const rows = D.papers.map((p) => ({ ...p, lookup: lookup(p) }));
  const by = rows.reduce((a, p) => ({ ...a, [p.status]: (a[p.status] || 0) + 1 }), {});
  return (
    <Card title={`Paper access (${rows.length} papers)`}
      how={`unchecked = nobody has tried yet · fetched = an agent read it · needs-owner = an agent could not get it · provided = you saved it in data/papers/ · unavailable = you could not get it either. Now: ${Object.entries(by).map(([k, v]) => `${v} ${k}`).join(', ')}.`}>
      <FilterTable rows={rows} rowKey={(p) => p.key}
        selects={[{ key: 'block', label: 'Block', initial: D.current_block }, { key: 'status', label: 'Status' }, { key: 'lookup', label: 'Index lookup' }]}
        search={['title', 'key', 'doi_candidate']} empty="No papers match." cols={[
          { label: 'Paper', key: 'title', wide: true }, { label: 'Year', key: 'year' }, { label: 'Block', key: 'block' },
          { label: 'Status', key: 'status', render: (p) => <Chip value={p.status} /> },
          { label: 'Index lookup', key: 'lookup', render: (p) => <Chip value={p.lookup} /> },
          { label: 'Open copy', render: (p) => <Link href={p.open_url}>link</Link> },
          { label: 'DOI (candidate)', key: 'doi_candidate', render: (p) => <Doi doi={p.doi_candidate} /> },
          { label: 'Note', render: (p) => [p.reason, p.tried].filter(Boolean).join(' · ') },
          { label: 'Save as', render: saveAs },
        ]} />
    </Card>
  );
}

export function Leads({ D }) {
  return (
    <Card title={`Leads (${D.leads.length})`} how="Queue, finished leads and proposals. Staged legacy leads for unopened blocks are not listed.">
      <FilterTable rows={D.leads} rowKey={(l) => `${l.ref}-${l.status}`}
        selects={[{ key: 'block', label: 'Block' }, { key: 'status', label: 'Status' }, { key: 'kind', label: 'Kind' }]}
        search={['ref', 'label', 'target']} empty="No leads match." cols={[
          { label: 'Lead', key: 'ref', nw: true }, { label: 'Block', key: 'block' }, { label: 'Kind', key: 'kind' },
          { label: 'About', key: 'label', wide: true }, { label: 'Status', key: 'status', render: (l) => <Chip value={l.status} /> },
          { label: 'Priority', key: 'priority', num: true }, { label: 'Hop', key: 'hop', num: true }, { label: 'From', key: 'from' },
          { label: 'Hints', key: 'hints', num: true }, { label: 'Outcome', key: 'outcome' },
        ]} />
    </Card>
  );
}

export function Cards({ D }) {
  const rows = D.cards.map((c) => ({ ...c, block: c.blocks.join(', ') }));
  return (
    <Card title={`Cards (${rows.length})`} how="Every file under cards/.">
      <FilterTable rows={rows} rowKey={(c) => c.path}
        selects={[{ key: 'type', label: 'Type' }, { key: 'status', label: 'Status' }, { key: 'block', label: 'Blocks' }]}
        search={['id', 'title']} empty="No cards yet. They appear here when the first scout lead finishes." cols={[
          { label: 'Card', key: 'id' }, { label: 'Type', key: 'type' }, { label: 'Title', key: 'title', wide: true },
          { label: 'Blocks', key: 'block' }, { label: 'Status', key: 'status', render: (c) => <Chip value={c.status} /> },
          { label: 'Scope', key: 'scope' }, { label: 'Updated', key: 'updated' }, { label: 'File', render: (c) => <Code>{c.path}</Code> },
        ]} />
    </Card>
  );
}

export function Resources({ D }) {
  const sum = (f) => D.storage.filter(f).reduce((s, r) => s + (parseFloat(r.size_gb) || 0), 0).toFixed(0);
  const unknown = D.storage.filter((r) => r.basis === 'unknown').length;
  return (
    <>
      <Card title={`Experiments (${D.experiments.length})`}
        how="File: resources/experiments.csv. GPU classes: S under 1 GPU-hour, M 1–6, L 6–40, XL over 40 (planning estimates).">
        <FilterTable rows={D.experiments} rowKey={(e) => e.id}
          selects={[{ key: 'phase', label: 'Phase' }, { key: 'tier', label: 'Tier' }, { key: 'status', label: 'Status' }]}
          search={['id', 'title', 'question', 'data']} empty="No experiments match." cols={[
            { label: 'Id', key: 'id', nw: true }, { label: 'Phase', key: 'phase', nw: true },
            { label: 'Experiment', key: 'title', wide: true, render: (e) => (<span><b>{e.title}</b><br /><span className="small">{e.question}</span></span>) },
            { label: 'Data', key: 'data', wide: true }, { label: 'Environment', key: 'env' }, { label: 'Tier', key: 'tier' },
            { label: 'GPU class', key: 'gpu_class' }, { label: 'Status', key: 'status', render: (e) => <Chip value={e.status} /> },
            { label: 'Machine', key: 'machine' },
          ]} />
      </Card>
      <div className="two">
        <Card title="Machines" how="File: resources/machines.csv. Empty cells are yours to fill.">
          <Table rows={D.machines} rowKey={(m) => m.tier} cols={[
            { label: 'Tier', key: 'tier' }, { label: 'Machine', key: 'name' }, { label: 'GPU', key: 'gpu' },
            { label: 'VRAM GB', key: 'vram_gb', num: true }, { label: 'RAM GB', key: 'ram_gb', num: true },
            { label: 'Free disk GB', key: 'free_disk_gb', num: true }, { label: 'Status', key: 'status', render: (m) => <Chip value={m.status} /> },
          ]} />
        </Card>
        <Card title="Environments" how="File: resources/environments.csv.">
          <Table rows={D.environments} rowKey={(e) => e.env} cols={[
            { label: 'Environment', key: 'env' }, { label: 'Tiers', key: 'tiers' }, { label: 'Needed from', key: 'first_needed' },
            { label: 'Status', key: 'status', render: (e) => <Chip value={e.status} /> }, { label: 'Machine', key: 'machine' },
          ]} />
        </Card>
      </div>
      <Card title="Storage"
        how={`File: resources/storage.csv. Measured: ${sum((r) => r.basis === 'measured')} GB. Estimated: ${sum((r) => r.basis === 'estimate')} GB. Not yet known: ${unknown} items.`}>
        <FilterTable rows={D.storage} rowKey={(r) => r.item} selects={[{ key: 'kind', label: 'Kind' }, { key: 'basis', label: 'Basis' }]}
          search={['item', 'notes']} empty="Nothing matches." cols={[
            { label: 'Item', key: 'item' }, { label: 'Kind', key: 'kind' }, { label: 'Block', key: 'block' },
            { label: 'GB', key: 'size_gb', num: true }, { label: 'Basis', key: 'basis', render: (r) => <Chip value={r.basis} /> },
            { label: 'Checked', key: 'checked' }, { label: 'Notes', key: 'notes', wide: true },
          ]} />
      </Card>
    </>
  );
}
