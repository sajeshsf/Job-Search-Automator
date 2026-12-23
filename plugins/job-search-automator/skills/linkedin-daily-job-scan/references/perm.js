// Read-only green card filing lookup. Paste into a tab opened at the Department of Labor's performance data page (see sponsor-lookup.md).
// PERM.load() reads the newest full-year PERM disclosure file linked there; PERM.find([companies]) looks names up. Nothing is saved or sent.
// PERM labor certification is the step before most employer I-140 petitions. USCIS lists I-140s by class and country, not by employer.
window.PERM = (() => {
  const S = { state: 'idle', file: '', rows: 0, certified: 0, names: 0, error: '' };
  let idx = new Map();
  const LEGAL = /\b(inc|incorporated|llc|l l c|ltd|limited|corp|corporation|co|company|lp|llp|plc|pbc|gmbh)\b/g;
  const norm = s => String(s).toLowerCase().replace(/&/g, ' and ').replace(/['’]/g, '').replace(/[^a-z0-9]+/g, ' ').replace(LEGAL, ' ').replace(/\s+/g, ' ').trim().replace(/^the /, '');
  const xml = s => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&amp;/g, '&');
  const text = s => xml([...s.matchAll(/<t(?:\s[^>]*)?>([\s\S]*?)<\/t>/g)].map(m => m[1]).join(''));

  // Files linked on the page, newest fiscal year first; a full year (Q4, or no quarter in the name) before a part of one.
  function links() {
    return [...new Set([...document.querySelectorAll('a[href]')].map(a => a.href).filter(h => /PERM[^/]*\.xlsx/i.test(h) && !/layout/i.test(h)))].map(url => {
      const y = url.match(/FY_?(20\d\d|\d\d)/i), q = url.match(/_Q([1-4])/i);
      return { url, year: y ? (y[1].length === 2 ? 2000 + +y[1] : +y[1]) : 0, full: !q || q[1] === '4' };
    }).sort((a, b) => b.full - a.full || b.year - a.year);
  }

  // Where each file sits inside the .xlsx, which is a zip archive.
  function entries(buf) {
    const v = new DataView(buf), out = {};
    let e = buf.byteLength - 22;
    while (e >= 0 && v.getUint32(e, true) !== 0x06054b50) e--;
    if (e < 0) throw new Error('not an xlsx file');
    let p = v.getUint32(e + 16, true);
    for (let n = v.getUint16(e + 10, true); n > 0 && v.getUint32(p, true) === 0x02014b50; n--) {
      const len = v.getUint16(p + 28, true), at = v.getUint32(p + 42, true);
      const name = new TextDecoder().decode(new Uint8Array(buf, p + 46, len));
      out[name] = { packed: v.getUint16(p + 10, true) === 8, start: at + 30 + v.getUint16(at + 26, true) + v.getUint16(at + 28, true), size: v.getUint32(p + 20, true) };
      p += 46 + len + v.getUint16(p + 30, true) + v.getUint16(p + 32, true);
    }
    return out;
  }
  // Calls each(piece) for every piece of one file that ends in `close`, without holding the whole file as text.
  async function pieces(buf, f, close, each) {
    let s = new Blob([new Uint8Array(buf, f.start, f.size)]).stream();
    if (f.packed) s = s.pipeThrough(new DecompressionStream('deflate-raw'));
    const rd = s.pipeThrough(new TextDecoderStream()).getReader(); let rest = '';
    for (;;) {
      const { done, value } = await rd.read();
      if (value) rest += value;
      const parts = rest.split(close); rest = parts.pop();
      parts.forEach(each);
      if (done) return;
    }
  }

  async function run(url) {
    Object.assign(S, { state: 'loading', file: '', rows: 0, certified: 0, names: 0, error: '' }); idx = new Map();
    try {
      url = url || (links()[0] || {}).url;
      if (!url) throw new Error('no PERM file linked on this page');
      S.file = decodeURIComponent(url.split('/').pop().split('?')[0]);
      const r = await fetch(url);
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const buf = await r.arrayBuffer(), z = entries(buf), strings = [];
      const sheet = Object.keys(z).filter(n => /^xl\/worksheets\/[^/]+\.xml$/.test(n)).sort((a, b) => z[b].size - z[a].size)[0]; // the data, not a notes sheet
      if (!sheet) throw new Error('no sheet in the file');
      if (z['xl/sharedStrings.xml']) await pieces(buf, z['xl/sharedStrings.xml'], '</si>', p => strings.push(text(p)));
      let col = null;
      await pieces(buf, z[sheet], '</row>', p => {
        const c = {};
        for (const m of p.matchAll(/<c r="([A-Z]+)\d+"([^>]*?)(?:\/>|>([\s\S]*?)<\/c>)/g)) {
          if (col && !col.wanted.has(m[1])) continue;
          const val = ((m[3] || '').match(/<v>([\s\S]*?)<\/v>/) || [])[1];
          c[m[1]] = /t="s"/.test(m[2]) ? strings[+val] : /t="inlineStr"/.test(m[2]) ? text(m[3] || '') : xml(val || '');
        }
        if (!col) {
          const at = re => (Object.entries(c).find(([, v]) => re.test(String(v).trim())) || [])[0];
          const status = at(/^CASE_STATUS$/i), name = at(/^(EMP_BUSINESS_NAME|EMPLOYER_NAME)$/i), trade = at(/^(EMP_TRADE_NAME|EMPLOYER_TRADE_NAME|TRADE_NAME_DBA)$/i);
          if (!status || !name) { if (++S.rows > 20) throw new Error('table layout changed'); return; }
          col = { status, name, trade, wanted: new Set([status, name, trade]) }; S.rows = 0; return;
        }
        S.rows++;
        if (!/^certified/i.test(c[col.status] || '')) return; // Certified and Certified-Expired
        S.certified++;
        const full = c[col.name] || '';
        for (const k of new Set([full, c[col.trade] || '', ...full.split(/\s+D\s*[\/.]?\s*B\s*[\/.]?\s*A\s+/i)].map(norm).filter(k => k && k !== 'n a'))) {
          const e = idx.get(k) || { names: new Set(), n: 0 };
          e.names.add(full); e.n++; idx.set(k, e);
        }
      });
      if (!col) throw new Error('table layout changed');
      S.names = idx.size; if (!S.certified) throw new Error('no certified cases');
      S.state = 'ready';
    } catch (e) { S.state = 'failed'; S.error = String(e.message || e); }
  }
  const one = e => `${e.n} filings [${[...e.names].slice(0, 4).join('; ')}]`;
  return {
    links: () => links().slice(0, 8).map(l => l.url).join('\n'),
    load(url) { run(url); return 'loading'; },
    status: () => ({ ...S }),
    async wait(sec = 38) { const end = Date.now() + sec * 1000; while (S.state === 'loading' && Date.now() < end) await new Promise(r => setTimeout(r, 500)); return { ...S }; },
    // company | exact match | employers whose name starts with it (use one only when it is clearly the same employer)
    find(list) {
      if (S.state !== 'ready') return 'load() first';
      return list.map(c => {
        const k = norm(c), e = idx.get(k);
        const near = k.length < 3 ? [] : [...idx].filter(([n]) => n.startsWith(k + ' ')).sort((a, b) => b[1].n - a[1].n).slice(0, 3);
        return `${c} | ${e ? one(e) : 'none'} | ${near.map(([, x]) => one(x)).join(' ; ') || 'none'}`;
      }).join('\n');
    },
    show(t) { document.body.innerHTML = '<article><pre style="white-space:pre-wrap"></pre></article>'; document.querySelector('pre').textContent = t; return 'shown ' + t.length + ' chars'; }
  };
})();
'PERM ready';
