// Read-only: what does applying take? Gives the Apply type of All jobs. See apply-forms.md.
// Run it in a tab opened at https://freehire.me (a page elsewhere may not read its API), or in Node.
// FORMS.of(link, company) sorts one apply link. await FORMS.letter(link) says whether a Greenhouse form takes a cover letter. await FORMS.find([{id, title, company, location}]) looks jobs up on freehire.me and gives id|type|system|where it was found.
globalThis.FORMS = (() => {
  const QUICK = ['greenhouse', 'lever', 'ashby', 'bamboohr', 'teamtailor', 'pinpoint'];
  const LONG = ['workday', 'icims', 'taleo', 'successfactors', 'oracle', 'ukg', 'adp'];
  const LINKS = [[/greenhouse\.io|[?&]gh_jid=/i, 'greenhouse'], [/\.lever\.co/i, 'lever'], [/ashbyhq\.com|[?&]ashby_jid=/i, 'ashby'], [/\.bamboohr\.com/i, 'bamboohr'], [/\.teamtailor\.com/i, 'teamtailor'],
    [/\.pinpointhq\.com/i, 'pinpoint'], [/myworkday(jobs|site)\.com/i, 'workday'], [/\.icims\.com|\.jibeapply\.com/i, 'icims'], [/\.taleo\.net/i, 'taleo'], [/successfactors\.(com|eu)/i, 'successfactors'],
    [/\.oraclecloud\.com/i, 'oracle'], [/\.ultipro\.(com|ca)|\.ukg\.net/i, 'ukg'], [/workforcenow\.adp\.com|myjobs\.adp\.com/i, 'adp'],
    [/amazon\.jobs|jobs\.apple\.com|google\.com\/about\/careers|careers\.google\.com|metacareers\.com|(jobs\.|apply\.)?careers\.microsoft\.com|tesla\.com\/careers/i, 'own']];
  const OWN = /^(amazon|amazon web services|aws|annapurna labs|apple|google|meta|microsoft|tesla)\b(?! [a-z]*(bank|deepmind|federal|leisure|vacations))/i; // employers with their own application system
  const SAME = { jibe: 'icims', adpmyjobs: 'adp' }; // other names freehire.me uses
  const FRONT = ['radancy']; // only a career site in front of another system, never the form itself
  const markOf = s => s === 'own' ? 'Company site' : QUICK.includes(s) ? 'Resume Only' : LONG.includes(s) ? 'Long' : '';
  const of = (link, company) => { const hit = LINKS.find(([re]) => re.test(link || '')); return hit ? markOf(hit[1]) : OWN.test(String(company || '').trim()) ? 'Company site' : ''; };
  // 'Resume+CL' or 'Resume Only' for a Greenhouse posting, from its public form; '' when the link isn't one or can't be read.
  // A posting on the employer's own site (?gh_jid=) needs the board's name too: letter(link, 'acme').
  async function letter(link, board) {
    const m = String(link || '').match(/greenhouse\.io\/(?:v1\/boards\/)?([^/?]+)\/jobs\/(\d+)/), id = m ? m[2] : (String(link || '').match(/[?&]gh_jid=(\d+)/) || [])[1];
    if (!id || !(m || board)) return '';
    try {
      const r = await fetch('https://boards-api.greenhouse.io/v1/boards/' + encodeURIComponent(board || m[1]) + '/jobs/' + id + '?questions=true', { credentials: 'omit' });
      if (!r.ok) return '';
      return ((await r.json()).questions || []).some(q => /cover letter/i.test(q.label || '') || (q.fields || []).some(f => /^cover_letter/.test(f.name || ''))) ? 'Resume+CL' : 'Resume Only';
    } catch (e) { return ''; }
  }

  const SHORT = { sr: 'senior', jr: 'junior', mgr: 'manager', eng: 'engineer', engr: 'engineer', '&': 'and' };
  const title = t => String(t).toLowerCase().replace(/&/g, ' and ').split(/[^a-z0-9+#]+/).filter(Boolean).map(w => SHORT[w] || w).join(' ');
  const company = c => String(c).toLowerCase().replace(/\(.*?\)|['’.™®]/g, '').replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, ' ')
    .replace(/\b(the|inc|llc|ltd|limited|corp|corporation|co|company|gmbh|plc|technology|technologies|group)\b/g, ' ').replace(/ /g, '');
  const sameCompany = (a, b) => a && b && (a === b || (Math.min(a.length, b.length) > 3 && (a.startsWith(b) || b.startsWith(a))));
  function samePlace(wanted, found) {
    const w = String(wanted || '').toLowerCase(), f = String(found || '').toLowerCase();
    const city = w.replace(/\(.*?\)|\bgreater\b|\b(metropolitan|metro|bay)? ?area\b/g, '').split(/[,;]/)[0].trim();
    if (city && !/^(remote|united states|canada)$/.test(city)) return f.includes(city);
    const country = /canada/.test(w) ? /canada/ : /united states|\bus\b|\busa\b/;
    return country.test(f) || /^\s*remote\s*$/.test(f);
  }
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  async function search(q) {
    for (let i = 0; i < 2; i++) {
      const r = await fetch('https://freehire.me/api/v1/agent/jobs/search?limit=20&q=' + encodeURIComponent(q), { credentials: 'omit' });
      if (r.ok) return (await r.json()).data || [];
      if (r.status !== 429) break;
      await sleep(60000); // 300 requests a minute are allowed
    }
    return null;
  }
  async function find(jobs) {
    const out = [];
    for (const j of jobs) {
      let line = j.id + '||not found|';
      try {
        const hits = await search(j.title.replace(/\(.*?\)/g, ' ').slice(0, 90) + ' ' + j.company.replace(/\(.*?\)|[™®]/g, ''));
        if (!hits) line = j.id + '||lookup failed|';
        else {
          const same = hits.filter(h => h.source_type === 'ats' && !h.closed_at && sameCompany(company(h.company || ''), company(j.company)) && title(h.title) === title(j.title) && samePlace(j.location, h.location));
          const systems = [...new Set(same.map(h => SAME[h.source] || h.source).filter(s => !FRONT.includes(s)))], marks = [...new Set(systems.map(markOf))];
          // Two systems that disagree, or one that isn't in the lists: no mark.
          if (systems.length) line = [j.id, marks.length === 1 ? marks[0] : '', systems.join('+'), 'https://freehire.me/jobs/' + same.find(h => !FRONT.includes(h.source)).public_slug].join('|');
        }
      } catch (e) { line = j.id + '||lookup failed|'; }
      out.push(line);
      await sleep(400);
    }
    return out.join('\n');
  }
  return { of, letter, find };
})();
