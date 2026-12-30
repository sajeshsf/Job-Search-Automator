// Read-only H-1B sponsor lookup. Paste into a tab opened at the USCIS H-1B Employer Data Hub view (see sponsor-lookup.md).
// SPON.load(year) reads the public table (about 100 MB, about 40 s); SPON.find([companies]) looks names up. Nothing is saved or sent.
window.SPON = (() => {
  const S = { state: 'idle', year: '', rows: 0, names: 0, totals: { all: 0, transfer: 0, fresh: 0 }, error: '' };
  let idx = new Map();
  const LEGAL = /\b(inc|incorporated|llc|l l c|ltd|limited|corp|corporation|co|company|lp|llp|plc|pbc|gmbh)\b/g;
  const norm = s => String(s).toLowerCase().replace(/&/g, ' and ').replace(/['’]/g, '').replace(/[^a-z0-9]+/g, ' ').replace(LEGAL, ' ').replace(/\s+/g, ' ').trim().replace(/^the /, '');
  function cells(line) {
    const out = []; let cur = '', q = false;
    for (const c of line) { if (c === '"') q = !q; else if (c === ',' && !q) { out.push(cur); cur = ''; } else cur += c; }
    out.push(cur); return out;
  }
  function add(line, col) {
    if (!line.includes(' Approval') || /,"?0"?\r?$/.test(line)) return;
    const f = cells(line.replace(/\r$/, '')); const name = f[col.name], n = Number((f[col.value] || '').replace(/,/g, ''));
    if (!name || !n) return;
    if (f[col.year].trim() !== S.year) throw new Error('got rows for ' + f[col.year] + ', not ' + S.year);
    const m = f[col.measure], kind = m.startsWith('Change of Employer') ? 'transfer' : m.startsWith('New Employment') ? 'fresh' : '';
    S.rows++; S.totals.all += n; if (kind) S.totals[kind] += n;
    // A "D B A" name is indexed under the legal name and the trading name.
    for (const part of new Set(name.split(/\s+D\s*[\/.]?\s*B\s*[\/.]?\s*A\s+/i).map(norm).filter(Boolean))) {
      const e = idx.get(part) || { names: new Set(), all: 0, transfer: 0, fresh: 0 };
      e.names.add(name); e.all += n; if (kind) e[kind] += n;
      idx.set(part, e);
    }
  }
  async function run(year) {
    Object.assign(S, { state: 'loading', year: String(year), rows: 0, names: 0, totals: { all: 0, transfer: 0, fresh: 0 }, error: '' }); idx = new Map();
    try {
      // The site's field name ends in three spaces. A wrong name is ignored and gives the newest year, so every row's year is checked too.
      const r = await fetch('/views/H1BEmployerDataHub-Final/H1BPublic.csv?Fiscal%20Year%20%20%20=' + encodeURIComponent(year), { credentials: 'include' });
      if (!r.ok || !/csv/.test(r.headers.get('content-type') || '')) throw new Error('HTTP ' + r.status);
      const rd = r.body.pipeThrough(new TextDecoderStream()).getReader(); let buf = '', col = null;
      for (;;) {
        const { done, value } = await rd.read();
        buf += done ? '\n' : value;
        const lines = buf.split('\n'); buf = lines.pop();
        for (const l of lines) {
          if (!col) {
            const h = cells(l.replace(/^\uFEFF/, '').replace(/\r$/, '')).map(x => x.trim());
            col = { name: h.findIndex(x => /^Employer/.test(x)), year: h.findIndex(x => /^Fiscal Year/.test(x)), measure: h.indexOf('Measure Names'), value: h.indexOf('Measure Values') };
            if (Object.values(col).some(i => i < 0)) throw new Error('table layout changed');
          } else add(l, col);
        }
        if (done) break;
      }
      S.names = idx.size; if (!S.rows) throw new Error('no rows for ' + year);
      S.state = 'ready';
    } catch (e) { S.state = 'failed'; S.error = String(e.message || e); }
  }
  const show1 = e => `${e.all} approvals (${e.transfer} transfers, ${e.fresh} new) [${[...e.names].slice(0, 3).join(' / ')}]`;
  return {
    load(year) { if (S.state !== 'loading') run(year); return 'loading'; },
    status: () => JSON.stringify(S),
    async wait(sec = 40) { const t = Date.now() + Math.min(sec, 40) * 1000; while (S.state === 'loading' && Date.now() < t) await new Promise(r => setTimeout(r, 500)); return JSON.stringify(S); },
    // One line per company: the exact match, then other employers whose name starts with it (a person or Claude must judge those).
    find(list) {
      if (S.state !== 'ready') return 'not loaded: ' + JSON.stringify(S);
      return list.map(c => {
        const k = norm(c), hit = idx.get(k);
        const near = k ? [...idx].filter(([n]) => n.startsWith(k + ' ')).sort((a, b) => b[1].all - a[1].all) : [];
        return `${c} | exact: ${hit ? show1(hit) : 'none'} | starts with: ${near.slice(0, 4).map(([, e]) => show1(e)).join('; ') || 'none'}${near.length > 4 ? ` (+${near.length - 4} more)` : ''}`;
      }).join('\n');
    },
    show(text) { document.body.innerHTML = '<article><pre></pre></article>'; document.querySelector('pre').textContent = text; return text.length; },
  };
})();
'SPON ready';
