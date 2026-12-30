// Read-only lookup of employers in public government files (see sponsor-lookup.md). Nothing is saved or sent.
// FILINGS.load('perm'), in a tab at the US Department of Labor's performance data page: certified PERM applications, the step before most
// employer I-140 petitions, from the newest full-year file. USCIS lists I-140s by class and country, not by employer.
// FILINGS.load('lmia'), in a tab at the Government of Canada's positive LMIA employers list: approved LMIAs, from the newest 4 quarters.
// Then FILINGS.find([companies]). Outside a browser, node runs it too: load(kind, [file links]).
globalThis.FILINGS = (() => {
  const S = { state: 'idle', kind: '', files: [], rows: 0, counted: 0, names: 0, error: '' };
  let idx = new Map();
  const LEGAL = /\b(inc|incorporated|llc|l l c|ltd|limited|corp|corporation|co|company|lp|llp|plc|pbc|gmbh)\b/g;
  const norm = s => String(s).toLowerCase().replace(/&/g, ' and ').replace(/['’]/g, '').replace(/[^a-z0-9]+/g, ' ').replace(LEGAL, ' ').replace(/\s+/g, ' ').trim().replace(/^the /, '');
  const xml = s => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&amp;/g, '&');
  const text = s => xml([...s.matchAll(/<t(?:\s[^>]*)?>([\s\S]*?)<\/t>/g)].map(m => m[1]).join(''));

  // What to look for in each kind of file. `need` columns must be there. count: how many a row stands for (0: skip it); extra: how many of those are counted apart.
  const num = v => Math.max(0, Math.round(+String(v).replace(/,/g, '')) || 0);
  const KINDS = {
    perm: {
      cols: { status: /^CASE_STATUS$/i, name: /^(EMP_BUSINESS_NAME|EMPLOYER_NAME)$/i, trade: /^(EMP_TRADE_NAME|EMPLOYER_TRADE_NAME|TRADE_NAME_DBA)$/i }, need: ['status', 'name'],
      count: r => /^certified/i.test(r.status || '') ? 1 : 0, extra: () => 0, // Certified and Certified-Expired
      show: e => `${e.n} filings`,
      // Newest fiscal year first; a full year (Q4, or no quarter in the name) before a part of one.
      pick: all => all.filter(h => /PERM[^/]*\.xlsx/i.test(h) && !/layout/i.test(h)).map(url => {
        const y = url.match(/FY_?(20\d\d|\d\d)/i), q = url.match(/_Q([1-4])/i);
        return { url, year: y ? (y[1].length === 2 ? 2000 + +y[1] : +y[1]) : 0, full: !q || q[1] === '4' };
      }).sort((a, b) => b.full - a.full || b.year - a.year).slice(0, 1).map(x => x.url)
    },
    lmia: {
      cols: { stream: /^(program )?stream$/i, name: /^employer( name)?$/i, n: /^(approved|positive) LMIAs?$/i }, need: ['stream', 'name', 'n'],
      count: r => num(r.n), extra: r => /global talent/i.test(r.stream || '') ? num(r.n) : 0,
      show: e => `${e.n} LMIAs, ${e.x} Global Talent Stream`,
      pick: all => all.map(url => [url, url.match(/(20\d\d)q([1-4])[^/]*pos[^/]*_en[^/]*\.xlsx/i)]).filter(([, m]) => m).sort(([, a], [, b]) => b[1] - a[1] || b[2] - a[2]).slice(0, 4).map(([url]) => url)
    }
  };
  const links = kind => KINDS[kind].pick([...new Set([...document.querySelectorAll('a[href]')].map(a => a.href))]);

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

  async function readFile(url, K) {
    const r = await fetch(url);
    if (!r.ok) throw new Error('HTTP ' + r.status);
    const buf = await r.arrayBuffer(), z = entries(buf), strings = [];
    const sheet = Object.keys(z).filter(n => /^xl\/worksheets\/[^/]+\.xml$/.test(n)).sort((a, b) => z[b].size - z[a].size)[0]; // the data, not a notes sheet
    if (!sheet) throw new Error('no sheet in the file');
    if (z['xl/sharedStrings.xml']) await pieces(buf, z['xl/sharedStrings.xml'], '</si>', p => strings.push(text(p)));
    let col = null, before = 0;
    await pieces(buf, z[sheet], '</row>', p => {
      const c = {};
      for (const m of p.matchAll(/<c r="([A-Z]+)\d+"([^>]*?)(?:\/>|>([\s\S]*?)<\/c>)/g)) {
        if (col && !col.has(m[1])) continue;
        const val = ((m[3] || '').match(/<v>([\s\S]*?)<\/v>/) || [])[1];
        c[m[1]] = /t="s"/.test(m[2]) ? strings[+val] : /t="inlineStr"/.test(m[2]) ? text(m[3] || '') : xml(val || '');
      }
      if (!col) { // title lines may come before the header row
        const at = new Map();
        for (const [k, re] of Object.entries(K.cols)) { const hit = Object.entries(c).find(([, v]) => re.test(String(v).trim())); if (hit) at.set(hit[0], k); }
        if (K.need.every(k => [...at.values()].includes(k))) col = at;
        else if (++before > 20) throw new Error('table layout changed');
        return;
      }
      const row = {}; for (const [letter, k] of col) row[k] = c[letter];
      if (!row.name) return;
      S.rows++;
      const n = K.count(row), x = K.extra(row);
      if (!n) return;
      S.counted += n;
      for (const k of new Set([row.name, row.trade || '', ...row.name.split(/\s+D\s*[\/.]?\s*B\s*[\/.]?\s*A\s+/i)].map(norm).filter(k => k && k !== 'n a'))) {
        const e = idx.get(k) || { names: new Set(), n: 0, x: 0 };
        e.names.add(row.name.trim()); e.n += n; e.x += x; idx.set(k, e);
      }
    });
    if (!col) throw new Error('table layout changed');
  }
  async function run(kind, urls) {
    Object.assign(S, { state: 'loading', kind, files: [], rows: 0, counted: 0, names: 0, error: '' }); idx = new Map();
    try {
      if (!KINDS[kind]) throw new Error("kind is 'perm' or 'lmia'");
      urls = urls && urls.length ? [].concat(urls) : links(kind);
      if (!urls.length) throw new Error('no ' + kind + ' file linked on this page');
      for (const url of urls) { await readFile(url, KINDS[kind]); S.files.push(decodeURIComponent(url.split('/').pop().split('?')[0])); }
      S.names = idx.size; if (!S.counted) throw new Error('nothing counted');
      S.state = 'ready';
    } catch (e) { S.state = 'failed'; S.error = String(e.message || e); }
  }
  const one = e => `${KINDS[S.kind].show(e)} [${[...e.names].slice(0, 4).join('; ')}]`;
  return {
    links: kind => links(kind).join('\n'),
    load(kind, urls) { run(kind, urls); return 'loading'; },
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
'FILINGS ready';
