// Job Search Automator: in-page LinkedIn collector (read-only).
// Paste this whole file into one javascript_tool call on a linkedin.com tab. It only defines window.JSA.
// Usage and rules: collector.md. It never clicks, applies, messages or saves anything.
(() => {
  const S = { knownIds: new Set(), cards: {}, order: [], searches: {}, jds: {}, open: {}, apply: {}, swept: {}, given: new Set(), saved: new Set(), unstored: {}, paused: 0, known: [], openings: {}, boards: {}, stopped: null, running: 0, boarding: 0, log: [] };
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const gap = c => sleep(c.gapMs[0] + Math.random() * (c.gapMs[1] - c.gapMs[0]));
  const txt = s => (s || '').replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/&#39;|&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
  const grab = (b, re) => txt((b.match(re) || [])[1]);
  const DROP = ['currentJobId', 'origin', 'refId', 'trackingId', 'eBP', 'originToLandingJobPostings', 'showHowYouFit', 'start'];
  const normCo = s => s.toLowerCase().replace(/[.,]/g, ' ').replace(/\b(inc|llc|ltd|limited|corp|corporation|co|gmbh|plc)\b\s*$/g, '').replace(/[^a-z0-9 ]/g, '').replace(/\s+/g, ' ').trim();
  const flat = s => (s || '').toLowerCase().replace(/[^a-z0-9+#]+/g, ' ').trim();
  const normTi = s => flat(s).replace(/\b(remote|hybrid|on ?site)\b/g, '').replace(/\s+/g, ' ').trim();
  // Only the same company, title and place is a repost. "Manager - Firmware" and "Manager - Web", or two cities, are different jobs.
  const key = c => normCo(c.c) + '|' + normTi(c.t) + '|' + flat(c.l);
  // Levels: higher is more senior. The first match wins, so longer phrases come first.
  const LEVELS = [[/\b(svp|evp|vice president|vp)\b/i, 8], [/\bsenior director|sr\.? director\b/i, 7], [/\b(head of|director)\b/i, 6],
    [/\b(senior|sr\.?) (engineering |software |firmware )?manager\b/i, 5], [/\b(principal|staff|lead|manager)\b/i, 4],
    [/\b(senior|sr\.?)\b/i, 3], [/\b(junior|jr\.?|associate|entry)\b/i, 1], [/\bintern(ship)?\b/i, 0]];
  const level = t => { for (const [re, n] of LEVELS) if (re.test(t)) return n; return 2; };
  const anyRe = (list, s) => (list || []).some(p => new RegExp(p, 'i').test(s));

  function quickScore(c, P, today) {
    const t = c.t;
    if (anyRe(P.exclude, t)) return 0; // the title only: a company, a place or sponsorship never drops a job before it is read
    let s = anyRe(P.same, t) ? 40 : anyRe(P.adjacent, t) ? 25 : anyRe(P.domain, t) ? 10 : 0;
    // levels: [lowest, highest] the user is looking for, all worth the same. An older profile with one level means that level or one step up.
    const [lo, hi] = P.levels || [P.level, P.level + 1], n = level(t);
    s += (n >= lo && n <= hi) ? 25 : n === lo - 1 ? 15 : 5;
    s += Math.min(20, (P.domain || []).filter(p => new RegExp(p, 'i').test(t)).length * 7);
    s += (!P.locations || !P.locations.length || anyRe(P.locations, c.l) || (P.remote && /remote/i.test(c.l))) ? 10 : 0;
    const age = c.d ? (today - Date.parse(c.d)) / 864e5 : 99;
    s += age <= 3 ? 5 : age <= 7 ? 3 : 0;
    return s;
  }

  // Does the title fit? Every job whose title matches is read in full, so any one pattern is enough. `also` holds patterns added by match().
  const fits = (c, P) => [P.same, P.adjacent, P.domain, P.also].some(l => anyRe(l, c.t));

  function parse(h) {
    return h.split('<li>').slice(1).map(b => ({
      id: (b.match(/jobPosting:(\d+)/) || [])[1],
      t: grab(b, /base-search-card__title[^>]*>([\s\S]*?)<\/h3>/),
      c: grab(b, /base-search-card__subtitle[^>]*>([\s\S]*?)<\/h4>/),
      l: grab(b, /job-search-card__location[^>]*>([\s\S]*?)<\/span>/),
      d: (b.match(/datetime="(\d{4}-\d{2}-\d{2})"/) || [])[1] || ''
    })).filter(c => c.id && c.t);
  }

  // Request budget. LinkedIn limits an account by its requests over time, across runs, so they are counted in this browser over
  // the last 6 hours. Sweeps stop at maxRequests; reading postings may use EXTRA more. After a 429, nothing
  // is requested for COOLDOWN hours. (Runs of about 690 requests were fine; about 1,000 in little over an hour got a 429, 2026-12-23.)
  const HOUR = 36e5, SPAN = 6, COOLDOWN = 8, EXTRA = 200;
  const load = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } };
  let tally = load('jsa_requests', []);
  const used = () => tally.reduce((n, [t, k]) => n + (Date.now() - t < SPAN * HOUR ? k : 0), 0);
  function count() {
    const now = Date.now(), saved = load('jsa_requests', tally); // another tab may have added some
    tally = saved.filter(([t]) => now - t < SPAN * HOUR);
    const last = tally[tally.length - 1];
    if (last && now - last[0] < HOUR / 6) last[1]++; else tally.push([now, 1]);
    try { localStorage.setItem('jsa_requests', JSON.stringify(tally)); } catch (e) {}
  }
  const coolUntil = () => load('jsa_limited', 0) + COOLDOWN * HOUR;

  // The user's rule (2026-12-24): 2 seconds between any two LinkedIn operations. Every request waits its turn here, one at a time,
  // whichever part of the collector asks, and counts from the end of the last one, also after a reload or in another tab.
  const PACE = 2000;
  let turn = Promise.resolve(), lastDone = Date.now(); // loading this page was an operation too
  const markDone = () => { lastDone = Date.now(); try { localStorage.setItem('jsa_last_request', lastDone); } catch (e) {} };
  function request(path) {
    const mine = turn.then(async () => {
      const wait = Math.max(lastDone, load('jsa_last_request', 0)) + PACE - Date.now();
      if (wait > 0) await sleep(Math.min(wait, PACE));
      return send(path);
    });
    turn = mine.catch(() => {});
    return mine;
  }

  // Every LinkedIn request goes through here (job boards: boardGet). Returns the response, null when the run must stop, undefined for a passing error.
  async function send(path) {
    if (!/(^|\.)linkedin\.com$/.test(location.hostname)) { S.stopped = S.stopped || 'this tab is not on linkedin.com'; return null; }
    if (Date.now() < coolUntil()) { S.stopped = S.stopped || 'LinkedIn limited requests earlier (429). Wait until ' + new Date(coolUntil()).toLocaleString(); return null; }
    if (used() >= conf().maxRequests + EXTRA) { S.stopped = S.stopped || 'request budget used up for now (not a LinkedIn stop)'; return null; }
    count();
    let r;
    try { r = await fetch(path, { credentials: 'include' }); } catch (e) { return undefined; } finally { markDone(); }
    if (/checkpoint|authwall|login|uas\//i.test(r.url) || r.status === 999 || r.status === 429 || r.status === 403) {
      if (r.status === 429) try { localStorage.setItem('jsa_limited', Date.now()); } catch (e) {}
      S.stopped = S.stopped || `LinkedIn returned ${r.status} at ${r.url.split('?')[0]} (${r.status === 429 ? 'rate limit' : 'sign-in or verification'})`;
      return null;
    }
    return r;
  }

  // Text of the page; '' when LinkedIn has none (400 is how a list ends); null when the run must stop; undefined for a passing error.
  async function get(path) {
    const r = await request(path);
    return !r ? r : r.ok ? r.text() : r.status === 400 ? '' : undefined;
  }

  // When each search was last swept and saved, kept in this browser. The key is the search's own filters, so an edited search starts over.
  const lastSweeps = () => { try { return JSON.parse(localStorage.getItem('jsa_last_sweep') || '{}'); } catch (e) { return {}; } };
  const OVERLAP = 12 * 3600, DAY = 86400, MONTH = 2592000;

  // One search's place in the sweep. stage: 'new' (only postings since its last saved sweep), 'own' (its own time filter) or 'month'.
  function open(s, C, stage) {
    const u = new URL(s.url, location.origin), q = new URLSearchParams();
    for (const [k, v] of u.searchParams) if (!DROP.includes(k)) q.set(k, v);
    const id = [...q].map(x => x.join('=')).sort().join('&'), own = Number((q.get('f_TPR') || '').replace(/^r/, '')) || Infinity;
    const last = s.company || stage !== 'new' ? 0 : Date.parse(lastSweeps()[id] || s.last) || 0;
    if (stage === 'month') q.set('f_TPR', 'r' + MONTH);
    else if (last) {
      const since = Math.max(DAY, Math.ceil((Date.now() - last) / 1000) + OVERLAP);
      if (since < own) q.set('f_TPR', 'r' + since);
    }
    if (C.laterRun) q.set('sortBy', 'DD'); // newest first, so a later run can stop once it reaches cards it already swept
    const st = S.searches[s.name] = S.searches[s.name] || { ids: new Set(), new: 0, requests: 0 };
    Object.assign(st, { why: '', window: q.get('f_TPR') || 'any time' });
    return { s, q, st, id, stage, enough: Math.min(s.max || C.max, last ? 50 : 100), at: new Date().toISOString(), start: 0, empty: 0, errors: 0, emptyRuns: 0, sameRuns: 0, prev: '' };
  }

  // Remembered only by commit(), after the rows are in the sheet. A search the run had to leave early counts as swept once its
  // best results were read (`enough` cards), so one late stop doesn't make the next run read every search again.
  const swept = w => { if (w.stage === 'new' && !w.s.company) S.swept[w.id] = w.at; };
  const leave = (w, why) => { w.st.why = why; if (w.start >= w.enough) swept(w); };

  // Reads the next result page of one search. Returns true while the search has more to read.
  async function page(w, C) {
    const { s, q, st } = w;
    const end = (why, whole) => { st.why = why; if (whole) swept(w); return false; };
    q.set('start', w.start);
    const h = await get('/jobs-guest/jobs/api/seeMoreJobPostings/search?' + q);
    st.requests++;
    if (h === null) { leave(w, 'stopped'); return false; }
    if (h === undefined) return ++w.errors >= 3 ? end('page errors') : true; // try the same page again on this search's next turn
    w.errors = 0;
    const cards = parse(h);
    if (!cards.length) return ++w.empty >= 2 ? end('results ended', true) : true; // retry an empty page once
    w.empty = 0;
    const sig = cards.map(c => c.id).join();
    if (sig === w.prev) { if (++w.sameRuns >= 2) return end('same page repeated', true); } else w.sameRuns = 0;
    w.prev = sig;
    let fresh = 0;
    for (const c of cards) {
      st.ids.add(c.id);
      if (q.get('f_AL') === 'true') S.apply[c.id] = S.apply[c.id] || 'Easy Apply'; // the search's own filter says so (tested 2026-12-23)
      if (s.company && normCo(c.c) !== normCo(s.company)) continue; // company lookup: only that company's own jobs
      const k = key(c);
      const had = S.cards[c.id];
      if (had && !s.company && C.searches.findIndex(x => x.name === s.name) < C.searches.findIndex(x => x.name === had.s)) had.s = s.name; // the user's first-ranked search that lists it
      if (C.seenIds.has(c.id) || had) continue;
      if (alreadyListed(c.t, c.c, c.l)) { S.reposts = (S.reposts || 0) + 1; continue; } // the company's own board listed it first
      if (C.seenKeys.has(k)) { S.reposts = (S.reposts || 0) + 1; continue; }
      C.seenKeys.add(k);
      c.s = s.name; c.q = quickScore(c, C.profile, C.today);
      S.cards[c.id] = c; S.order.push(c.id); st.new++; fresh++;
    }
    w.emptyRuns = fresh ? 0 : w.emptyRuns + 1;
    if (C.laterRun && w.emptyRuns >= 5) return end('5 pages in a row with nothing new', true);
    w.start += 10;
    return w.start < (s.max || C.max) ? true : end('max reached', true);
  }

  // All searches move forward together: page 1 of each, then page 2 of each. One request at a time.
  async function sweepAll(searches, C, stage, goal) {
    const queue = searches.map(s => open(s, C, stage));
    const lane = async () => {
      while (queue.length && !S.stopped) {
        if (goal && cardsRead() >= goal) { queue.splice(0).forEach(w => { w.st.why = 'enough cards'; }); return; }
        if (used() >= C.maxRequests) { queue.splice(0).forEach(w => leave(w, 'request budget')); return; }
        const w = queue.shift();
        if (await page(w, C)) queue.push(w);
        await gap(C);
      }
    };
    S.running++;
    try { await lane(); }
    finally { queue.forEach(w => leave(w, 'stopped')); S.running--; }
  }
  const cardsRead = () => Object.values(S.searches).reduce((n, x) => n + x.ids.size, 0);

  // Apply type from the guest job page: an offsite-apply icon means the company's site, a plain apply button Easy Apply (tested 2026-12-19).
  // What was seen (kept as it is in Postings) in the words of the Apply type column.
  const sheetType = v => ({ 'Easy Apply': 'Resume Only', 'Company site (quick)': 'Resume Only', 'Company site (quick, cover letter)': 'Resume+CL' })[v] || '';
  function applyType(h) { return /offsite-apply/i.test(h) ? 'Company site' : /apply-button/i.test(h) ? 'Easy Apply' : ''; }

  // Is the posting on this page still open? 'open', 'closed' (No longer accepting applications) or 'unknown'.
  const stateOf = h => /closed-job__flavor--closed|No longer accepting applications/i.test(h) ? 'closed' : /show-more-less-html__markup|topcard__title/.test(h) ? 'open' : 'unknown';
  const localDay = (t = Date.now()) => new Date(t).toLocaleDateString('en-CA'); // YYYY-MM-DD
  // '3 days ago' as a date. Weeks and months are only as exact as LinkedIn shows them.
  function agoDay(s) {
    const m = s.match(/(\d+)\s*(minute|hour|day|week|month|year)/i);
    return m ? localDay(Date.now() - m[1] * { minute: 6e4, hour: 36e5, day: 864e5, week: 6048e5, month: 2592e6, year: 31536e6 }[m[2].toLowerCase()]) : '';
  }

  // Postings read in full but not yet in the user's Postings tab. Kept in this browser, so a run cut short doesn't lose them.
  // The browser gives this site about 5 MB in all, and the request budget needs a little of it too. So past STORE_MAX characters (about 200
  // postings) reading pauses until postingsSaved(). A posting that no longer fits stays in this tab, and postingRows() still gives it.
  const STORE_MAX = 1500000;
  const pending = () => Object.assign(load('jsa_postings', {}), S.unstored);
  function store(all) {
    const text = JSON.stringify(all);
    if (text.length > STORE_MAX) return false;
    try { localStorage.setItem('jsa_postings', text); S.unstored = {}; return true; } catch (e) { return false; }
  }
  function keep(id, p) {
    if (store(Object.assign(pending(), { [id]: p }))) return;
    S.unstored[id] = p; S.log.push('posting ' + id + ' kept in this tab only: the browser store is full');
  }
  // Waits while postings are waiting that the browser store has no room for.
  async function room() {
    S.paused++;
    try { while (Object.keys(S.unstored).length && S.stopped !== STOPPED) await sleep(1000); } finally { S.paused--; }
  }
  const STOPPED = 'stopped by the run';

  // HTML as text with its line breaks.
  const NAMED = { quot: '"', apos: "'", nbsp: ' ', lt: '<', gt: '>', ndash: '–', mdash: '—', lsquo: '‘', rsquo: '’', ldquo: '“', rdquo: '”', bull: '•', hellip: '…', amp: '&' };
  const decode = s => s.replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16))).replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&([a-z]+);/gi, (m, n) => NAMED[n.toLowerCase()] || m);
  const plain = h => decode(h.replace(/<br\s*\/?>|<\/(p|li|ul|ol|div|h\d)>/gi, '\n').replace(/<li[^>]*>/gi, '- ').replace(/<[^>]+>/g, '')).replace(/[ \t\u00a0]+/g, ' ').replace(/\n\s*\n+/g, '\n').trim();

  // Everything worth keeping from a job page: the whole description and the facts around it.
  function readPosting(h, id) {
    const card = S.cards[id] || {}, poster = (h.match(/message-the-recruiter([\s\S]*?)<\/section>/) || [])[1] || '';
    const who = grab(poster, /base-main-card__title[^>]*>([\s\S]*?)<\/h3>/), role = grab(poster, /base-main-card__subtitle[^>]*>([\s\S]*?)<\/h4>/);
    const link = (poster.match(/href="(https:\/\/[^"?]*linkedin\.com\/in\/[^"?]*)/) || [])[1];
    const m = h.match(/show-more-less-html__markup[^>]*>([\s\S]*?)<\/div>/);
    return {
      saved: localDay(), state: stateOf(h), apply: applyType(h) || S.apply[id] || '',
      t: grab(h, /topcard__title[^>]*>([\s\S]*?)<\/h[1-3]>/) || card.t || '', c: grab(h, /topcard__org-name-link[^>]*>([\s\S]*?)<\/a>/) || card.c || '',
      l: grab(h, /topcard__flavor--bullet[^>]*>([\s\S]*?)<\/span>/) || card.l || '', d: card.d || agoDay(grab(h, /posted-time-ago__text[^>]*>([\s\S]*?)<\/span>/)),
      poster: [who, role && '(' + role + ')', link].filter(Boolean).join(' '),
      crit: [...h.matchAll(/job-criteria-subheader[^>]*>([\s\S]*?)<\/h3>[\s\S]*?job-criteria-text[^>]*>([\s\S]*?)<\/span>/g)].map(x => txt(x[1]) + ': ' + txt(x[2])),
      full: plain(m ? m[1] : '')
    };
  }

  // The short version used for scoring: work-authorization and years lines from the full text, then the text without boilerplate.
  function brief(full, C) {
    const flags = full.match(/[^.\n]*\b(sponsor\w*|visas?|H-?1-?Bs?|work authori[sz]ation|authori[sz]ed to work|citizen\w*|green card|permanent resident|ITAR|EAR|U\.?S\.? persons?|export control\w*|security clearance|clearance|TS\/SCI|top secret)\b[^.\n]*/gi) || [];
    const years = full.match(/[^.\n]*\b\d{1,2}\s*\+?\s*(?:years|yrs)\b[^.\n]*/gi) || [];
    const BOIL = /(equal opportunity|EEO|veteran|disabilit|accommodation|401\(k\)|benefits|paid time off|privacy notice|pay range|salary range|base pay|compensation)/i;
    let body = full.split('\n').filter(l => !BOIL.test(l)).join('\n');
    // Skip a long company introduction: keep the first lines, then jump to the role itself.
    const role = body.search(/\n[^\n]*(about the role|role summary|the opportunity|responsibilit|what you.ll do|job description|role and responsibilit|requirements|qualifications)/i);
    if (role > 600) body = body.slice(0, 300) + '\n[…company introduction skipped…]' + body.slice(role);
    return { flags: [...new Set(flags.map(f => f.trim()))].slice(0, 8), years: [...new Set(years.map(y => y.trim()))].slice(0, 6), text: body.slice(0, C.jdChars) };
  }

  async function fetchJDs(ids, C) {
    let i = 0;
    const worker = async () => {
      while (i < ids.length && !S.stopped) {
        await room();
        if (S.stopped) break;
        const id = ids[i++];
        if (S.jds[id] && S.jds[id].full) continue;
        const had = pending()[id]; // read by an earlier run and not in the sheet yet: no second request
        if (had) { S.jds[id] = Object.assign({}, had, brief(had.full, C)); S.open[id] = had.state; S.apply[id] = had.apply; continue; }
        let h = await get('/jobs-guest/jobs/api/jobPosting/' + id);
        if (!h && h !== null) { await gap(C); h = await get('/jobs-guest/jobs/api/jobPosting/' + id); }
        if (h === null) break; // stopped: not this posting's fault
        const p = h && readPosting(h, id);
        if (p && p.full) { keep(id, p); S.jds[id] = Object.assign({}, p, brief(p.full, C)); S.open[id] = p.state; S.apply[id] = p.apply; }
        else S.jds[id] = { unavailable: true };
        await gap(C);
      }
    };
    S.running++;
    try { await worker(); } finally { S.running--; }
  }

  // Company job boards. Greenhouse, Lever and Ashby publish each company's open jobs through a public read-only API made for this,
  // so a posting found there needs no LinkedIn request. Only a clear match is used: that company's board, the same title and the same place.
  const BOARDS = {
    greenhouse: { list: b => 'https://boards-api.greenhouse.io/v1/boards/' + b + '/jobs', jobs: j => (j.jobs || []).map(x => ({ t: x.title, l: [(x.location || {}).name], url: x.absolute_url, d: x.first_published, id: x.id, more: x.id })),
      full: async (b, x) => { const j = await boardGet('https://boards-api.greenhouse.io/v1/boards/' + b + '/jobs/' + x.more + '?questions=true'); if (!j) return ''; x.letter = takesLetter(j); return plain(decode(j.content || '')); } },
    lever: { list: b => 'https://api.lever.co/v0/postings/' + b + '?mode=json', jobs: j => (Array.isArray(j) ? j : []).map(x => ({ t: x.text, l: [...((x.categories || {}).allLocations || [(x.categories || {}).location]), x.workplaceType], url: x.hostedUrl, d: x.createdAt, id: x.id,
      full: [x.descriptionPlain, ...(x.lists || []).map(k => k.text + '\n' + plain(k.content || '')), x.additionalPlain].filter(Boolean).join('\n') })) },
    ashby: { list: b => 'https://api.ashbyhq.com/posting-api/job-board/' + b, jobs: j => (j.jobs || []).map(x => ({ t: x.title, l: [x.location, ...(x.secondaryLocations || []).map(k => k.location), x.isRemote ? 'Remote' : ''], url: x.jobUrl, d: x.publishedAt, id: x.id, full: x.descriptionPlain || plain(x.descriptionHtml || '') })) }
  };
  // Does the Greenhouse form have a place for a cover letter? Lever and Ashby don't publish their forms.
  const takesLetter = j => (j.questions || []).some(q => /cover letter/i.test(q.label || '') || (q.fields || []).some(f => /^cover_letter/.test(f.name || '')));
  // The JSON; null when there is no such board; undefined for a passing error.
  async function boardGet(url) {
    try {
      const r = await fetch(url, { credentials: 'omit', referrerPolicy: 'no-referrer' });
      return r.ok ? await r.json() : r.status === 404 ? null : undefined;
    } catch (e) { return undefined; } finally { await sleep(1000); }
  }
  // Board names to try for a company: its whole name, also without a last word like "Technologies" or "USA". Never its first word alone, which may be another company.
  function boardNames(company) {
    const w = company.toLowerCase().replace(/\(.*?\)/g, ' ').replace(/&/g, ' and ').replace(/['’.]/g, '').replace(/[^a-z0-9]+/g, ' ').trim().split(' ');
    while (w.length > 1 && /^(inc|llc|ltd|limited|corp|corporation|co|company|gmbh|plc|pbc)$/.test(w[w.length - 1])) w.pop();
    const short = w.length > 1 && /^(usa|us|technology|technologies|group|holdings|labs)$/.test(w[w.length - 1]) ? w.slice(0, -1) : w;
    return [...new Set([w.join(''), w.join('-'), short.join(''), short.join('-')])].filter(Boolean);
  }
  // The company's jobs on its board, or null. The board found is remembered in this browser, and so is a company without one, for 30 days.
  async function boardJobs(company, named) {
    const k = normCo(company), known = load('jsa_boards', {})[k];
    if (!named && known && !known.b && Date.now() - known.at < 30 * 24 * HOUR) return null;
    const tries = named ? [named] : known && known.b ? [known.b] : boardNames(company).flatMap(n => Object.keys(BOARDS).map(b => b + '/' + n));
    let failed = false;
    for (const b of tries) {
      const [site, name] = b.split('/');
      if (!BOARDS[site] || !name) continue;
      const j = await boardGet(BOARDS[site].list(encodeURIComponent(name)));
      if (j === undefined) failed = true;
      const jobs = j ? BOARDS[site].jobs(j) : [];
      if (!jobs.length) continue;
      remember(k, b);
      return { site, name, jobs };
    }
    if (!failed && !named) remember(k, '');
    return null;
  }
  function remember(k, b) { try { localStorage.setItem('jsa_boards', JSON.stringify(Object.assign(load('jsa_boards', {}), { [k]: { b, at: Date.now() } }))); } catch (e) {} }
  const words = t => t.toLowerCase().replace(/\bsr\b/g, 'senior').replace(/\bjr\b/g, 'junior').replace(/\bmgr\b/g, 'manager').replace(/&/g, ' and ').replace(/[^a-z0-9+#]+/g, ' ').trim().split(' ').sort();
  function likeness(a, b) { const x = new Set(words(a)), y = new Set(words(b)), both = [...x].filter(w => y.has(w)).length; return both / (x.size + y.size - both); }
  function samePlace(card, places) {
    const all = places.filter(Boolean).join(' | ').toLowerCase(), city = card.toLowerCase().split(',')[0].replace(/\(.*?\)|\bgreater\b|\b(metropolitan|metro|bay)? ?area\b/g, '').trim();
    if (city && city !== 'remote' && all.includes(city)) return true;
    return (/remote/i.test(card) || !/,|\barea\b/i.test(card)) && /remote|anywhere/.test(all); // a card with only a country, or marked remote
  }
  async function takeBoard(job, board, x) {
    const full = x.full || (BOARDS[board.site].full ? await BOARDS[board.site].full(encodeURIComponent(board.name), x) : '');
    if (!full || full.length < 300) return false; // no real description there
    const id = String(job.id), day = x.d ? localDay(new Date(x.d).getTime()) : '';
    // Greenhouse, Lever and Ashby forms are one page without an account.
    const p = { saved: localDay(), state: 'open', apply: S.apply[id] === 'Easy Apply' ? 'Easy Apply' : x.letter ? 'Company site (quick, cover letter)' : 'Company site (quick)', t: job.title, c: job.company, l: job.location || '', d: job.posted || day, poster: '', crit: ['Read from: ' + x.url], full };
    keep(id, p); S.jds[id] = Object.assign({}, p, brief(full, conf())); S.open[id] = p.state; S.apply[id] = p.apply;
    return true;
  }
  async function fetchBoards(list) {
    S.running++; S.boarding++;
    try {
      const seen = {};
      for (const job of list) {
        await room();
        const id = String(job.id), had = pending()[id];
        if (had && !S.jds[id]) S.jds[id] = Object.assign({}, had, brief(had.full, conf()));
        if (S.jds[id] && S.jds[id].full) { S.boards[id] = { how: 'already read' }; continue; }
        const k = job.board || normCo(job.company);
        const board = k in seen ? seen[k] : seen[k] = await boardJobs(job.company, job.board);
        if (!board) { S.boards[id] = { how: 'no board' }; continue; }
        const same = board.jobs.filter(x => words(x.t).join() === words(job.title).join() && samePlace(job.location || '', x.l));
        if (same.length === 1 && await takeBoard(job, board, same[0])) { S.boards[id] = { how: 'found', url: same[0].url }; continue; }
        const near = board.jobs.map(x => [likeness(x.t, job.title), x]).filter(([n]) => n >= 0.6).sort((a, b) => b[0] - a[0]).slice(0, 3).map(([, x]) => x);
        S.boards[id] = near.length ? { how: 'unsure', job, board, near } : { how: 'not listed' };
      }
    } finally { S.running--; S.boarding--; }
  }

  // Is this job already in the list under another ID? known: jobs at the companies of interest that are in the sheet or were just found.
  const alreadyListed = (t, c, l) => S.known.some(k => normCo(k.c) === normCo(c) && words(k.t).join() === words(t).join() && (samePlace(k.l || '', [l]) || samePlace(l || '', [k.l])));
  const placeFits = (places, P) => !P.locations || !P.locations.length || !places.filter(Boolean).length || places.filter(Boolean).some(l => anyRe(P.locations, l) || (P.remote && /remote/i.test(l)));

  // Openings on the companies' own job boards whose title and place fit, with their full postings. No LinkedIn request.
  async function openings(list) {
    S.running++; S.boarding++;
    try {
      for (const { name, board, source, places } of list) {
        const found = S.openings[name] = { board: '', open: 0, fit: 0, new: 0 };
        const b = await boardJobs(name, /^(greenhouse|lever|ashby)\//.test(board || '') ? board : '');
        if (!b) continue;
        found.board = b.site + '/' + b.name; found.open = b.jobs.length;
        for (const x of b.jobs) {
          const l = x.l.filter(Boolean).join('; '), id = found.board + '/' + x.id;
          const c = { id, t: String(x.t || '').trim(), c: name, l, d: x.d ? localDay(new Date(x.d).getTime()) : '', url: x.url, s: source || 'Companies of Interest' };
          if (!x.id || !c.t || !fits(c, C.profile) || anyRe(C.profile.exclude, c.t) || !placeFits(x.l, C.profile) || (places && !x.l.some(p => anyRe([places], p || '')))) continue;
          await room();
          found.fit++;
          if (S.cards[id] || S.knownIds.has(id) || alreadyListed(c.t, name, l)) continue;
          c.q = quickScore(c, C.profile, C.today);
          S.cards[id] = c; S.order.push(id); S.known.push({ t: c.t, c: name, l }); found.new++;
          if (!await takeBoard({ id, title: c.t, company: name, location: l, posted: c.d }, b, x)) S.log.push('no full description for ' + id);
        }
      }
    } finally { S.running--; S.boarding--; }
  }

  // Checks postings again, only when the user asks: 'open', 'closed', 'removed' (404/410) or 'unknown'.
  async function checkOpen(ids, C) {
    let i = 0;
    const worker = async () => {
      while (i < ids.length && !S.stopped) {
        const id = ids[i++];
        let state = 'unknown';
        const r = await request('/jobs-guest/jobs/api/jobPosting/' + id);
        if (r === null) break; // stopped: this posting wasn't checked
        if (r && (r.status === 404 || r.status === 410)) state = 'removed';
        else if (r && r.ok) {
          const h = await r.text();
          state = stateOf(h);
          if (state === 'open') S.apply[id] = applyType(h);
        }
        S.open[id] = state;
        await gap(C);
      }
    };
    S.running++;
    try { await worker(); } finally { S.running--; }
  }

  const full = () => S.paused > 0 && Object.keys(S.unstored).length > 0;
  const DEFAULTS = { max: 1000, maxRequests: 250, gapMs: [2000, 2000], jdChars: 4500, laterRun: false };
  let C = null;
  const conf = () => C || Object.assign({}, DEFAULTS); // the scoring job may load the collector without a sweep
  window.JSA = {
    // cfg: {day:'YYYY-MM-DD', searches:[{name,url,last}], max, maxRequests, gapMs:[min,max], jdChars, laterRun, seenIds:[], seenKeys:[], profile:{same,adjacent,domain,exclude,locations,remote,levels:[min,max]}}
    start(cfg) {
      // A second start in the same tab (the widened sweep) keeps the job IDs and repost keys already collected.
      const prevKeys = (C && C.seenKeys) || new Set(), prevIds = (C && C.seenIds) || new Set();
      C = Object.assign({}, DEFAULTS, cfg);
      C.gapMs = [...C.gapMs];
      C.gapMs[0] = Math.max(PACE, C.gapMs[0]); C.gapMs[1] = Math.max(C.gapMs[0], C.gapMs[1]);
      C.seenIds = new Set([...prevIds, ...(cfg.seenIds || [])]);
      C.seenKeys = new Set([...prevKeys, ...(cfg.seenKeys || [])]);
      C.today = Date.now();
      // Cards swept by earlier runs today (kept in this browser) count as seen, so later runs only read what's new.
      try { const p = JSON.parse(localStorage.getItem('jsa_swept') || '{}'); if (p.day === C.day) { S.earlier = p.ids.length; p.ids.forEach(id => C.seenIds.add(id)); } } catch (e) {}
      sweepAll(cfg.searches, C, 'new');
      return 'started ' + cfg.searches.length + ' searches';
    },
    // Before the LinkedIn sweep: openings at the companies of interest, from their own job boards.
    // cfg: {day, profile, companies:[{name, board, source, places}], known:[{id,t,c,l}]}: source is the Source search text, places a pattern the opening's place must match (both optional), known holds the All jobs rows at those companies. Then wait() until running is false.
    openings(cfg) {
      C = Object.assign({}, DEFAULTS, C || {}, { day: cfg.day, profile: cfg.profile, today: Date.now() });
      (cfg.known || []).forEach(k => { S.known.push(k); if (k.id) S.knownIds.add(String(k.id)); });
      openings(cfg.companies);
      return 'looking at ' + cfg.companies.length + ' companies';
    },
    // company|board found (blank: none, use a web search)|open jobs|title and place fit|new
    openingsReport() { return Object.entries(S.openings).map(([n, x]) => [n, x.board, x.open, x.fit, x.new].join('|')).join('\n'); },
    // Call after rows() are in the sheet: rows() won't give them again. commit() does this too.
    rowsSaved() { S.order.forEach(id => S.saved.add(id)); return S.saved.size + ' rows saved'; },
    // Daily floor: read further back until `goal` cards are read. widen('own', 1000) uses each search's own time filter, widen('month', 1000) the past month.
    widen(stage, goal) {
      if (!C || !C.searches) return 'run start() first';
      if (S.running > 0) return 'still running';
      if (cardsRead() >= goal) return 'already ' + cardsRead() + ' cards';
      sweepAll(C.searches, Object.assign(C, { laterRun: false }), stage, goal);
      return 'widening to ' + stage;
    },
    // Other openings at the companies in the list: companies([{name, words}]), after the sweep has finished.
    // Reuses the sweep's profile and seen jobs, and its first 2 places. Reads at most 30 cards per company and place.
    companies(list) {
      if (!C || !C.searches) return 'run start() first';
      if (S.running > 0) return 'still running';
      const places = [...new Set(C.searches.map(s => {
        const u = new URL(s.url, location.origin).searchParams, q = new URLSearchParams();
        for (const k of ['geoId', 'location']) if (u.get(k)) q.set(k, u.get(k));
        return q.toString();
      }))].slice(0, 2);
      const base = C.searches, searches = [];
      for (const { name, words } of list) places.forEach((p, i) => searches.push({
        name: 'Company: ' + name + (i ? ' (2)' : ''), company: name, max: 30,
        url: '/jobs/search/?' + new URLSearchParams({ keywords: (name + ' ' + (words || '')).trim(), f_TPR: 'r2592000' }) + (p ? '&' + p : '') }));
      const r = this.start(Object.assign({}, C, { searches, laterRun: false, seenIds: [], seenKeys: [] }));
      C.searches = base; // so a second call still finds the sweep's places
      return r;
    },
    // Short totals (they fit in one javascript_tool answer). searchTotals() has a line per search: read it with show().
    status() {
      const all = Object.values(S.searches);
      return { running: S.running > 0, stopped: S.stopped, paused: full() ? 'browser store is full: save the waiting postings (postingRows, postingsSaved), then it goes on' : '', searchesDone: all.filter(x => x.why).length + ' of ' + all.length, cardsRead: cardsRead(), newCards: S.order.length, sweptEarlierToday: S.earlier || 0, reposts: S.reposts || 0, requests: used() + ' of ' + conf().maxRequests, jds: Object.keys(S.jds).length, postingsToSave: Object.keys(pending()).length, checked: Object.keys(S.open).length, rowsTotal: S.order.filter(id => S.cards[id].q > 0 && !S.saved.has(id)).length, titleMatches: C && C.profile ? S.order.filter(id => S.cards[id].q > 0 && fits(S.cards[id], C.profile)).length : 0 };
    },
    // name|cards read|new cards|requests|time filter used|why it ended
    searchTotals() { return Object.entries(S.searches).map(([n, x]) => [n, x.ids.size, x.new, x.requests, x.window, x.why || 'running'].join('|')).join('\n'); },
    async wait(sec = 40) {
      const end = Date.now() + Math.min(sec, 40) * 1000;
      while (S.running > 0 && !full() && (!S.stopped || S.boarding) && Date.now() < end) await sleep(1000);
      return this.status();
    },
    // Compact lines, best quick score first: q|id|title|company|location|posted|search
    top(n = 150, from = 0) {
      return S.order.map(id => S.cards[id]).sort((a, b) => b.q - a.q || (b.d > a.d ? 1 : -1)).slice(from, from + n)
        .map(c => [c.q, c.id, c.t, c.c, c.l, c.d, c.s].join('|')).join('\n');
    },
    card(id) { return S.cards[id]; },
    // New jobs whose title matched no profile pattern, as distinct titles: 'number of jobs|title'. Read them once per run, then add
    // patterns for any that do fit with match(['<pattern>', ...]). rows() marks the rest `Title not a match`, and they aren't read.
    unmatched() {
      const n = {};
      S.order.map(id => S.cards[id]).filter(c => c.q > 0 && !fits(c, C.profile)).forEach(c => { n[c.t] = (n[c.t] || 0) + 1; });
      return Object.entries(n).sort((a, b) => b[1] - a[1]).map(([t, k]) => k + '|' + t).join('\n');
    },
    match(patterns) {
      C.profile.also = [...(C.profile.also || []), ...patterns];
      return this.status().titleMatches + ' jobs match by title';
    },
    // Before fetchJDs: looks for the postings on the companies' own job boards, with no LinkedIn request.
    // fetchBoards([{id, title, company, location, posted}]), then wait() until running is false. board: 'greenhouse/<name>' (or lever, ashby) names a board found another way.
    fetchBoards(list) { fetchBoards(list); return 'looking for ' + list.length + ' postings'; },
    // id|found, already read, no board, not listed or unsure. An unsure job lists up to 3 like it: take(id, n) uses one, only when it is clearly the same job.
    boardReport() {
      return Object.entries(S.boards).map(([id, b]) => id + '|' + b.how + (b.url ? '|' + b.url : '') + (b.near ? '|wanted: ' + b.job.title + ' @ ' + (b.job.location || '') + b.near.map((x, i) => '\n  ' + i + ': ' + x.t + ' @ ' + x.l.filter(Boolean).join('; ') + ' ' + x.url).join('') : '')).join('\n');
    },
    async take(id, n) {
      const b = S.boards[id];
      if (!b || !b.near || !b.near[n]) return 'no such choice';
      if (!await takeBoard(b.job, b.board, b.near[n])) return 'no full description there';
      S.boards[id] = { how: 'found', url: b.near[n].url };
      return 'taken';
    },
    fetchJDs(ids) { fetchJDs(ids, conf()); return 'fetching ' + ids.length + ' JDs'; },
    // Postings tab rows for every posting not saved there yet, tab-separated: Job ID, Saved on, Title, Company, Location, Posted,
    // Apply type, State, Criteria, Work authorization lines, Experience lines, Hiring contact, Description. A line break inside a cell is ' ¶ '.
    // Once the rows are in the sheet and read back, postingsSaved() forgets the ones postingRows() gave.
    postingRows(from = 0, n = 25) {
      const cell = v => { const s = String(v || '').replace(/\s*\n\s*/g, ' ¶ ').replace(/[\t\r]+/g, ' ').trim(); return (/^[=+\-@']/.test(s) ? '¶ ' + s : s).slice(0, 45000); };
      const some = Object.entries(pending()).slice(from, from + n);
      some.forEach(([id]) => S.given.add(id));
      return some.map(([id, p]) => { const b = brief(p.full, conf());
        return [id, p.saved, p.t, p.c, p.l, p.d, p.apply, p.state, p.crit.join('; '), b.flags.join(' || '), b.years.join(' || '), p.poster, p.full].map(cell).join('\t'); }).join('\n');
    },
    // Look at what is waiting without marking it: id|title|company|characters. postingRows() marks every row it gives,
    // and postingsSaved() then forgets them all, so call postingRows() only for rows about to be written.
    postingsWaiting() { return Object.entries(pending()).map(([id, p]) => [id, p.t, p.c, String(p.full || '').length + (S.given.has(id) ? ' given' : '')].join('|')).join('\n'); },
    postingsSaved() {
      const left = pending(), n = S.given.size;
      S.given.forEach(id => { delete left[id]; delete S.unstored[id]; }); S.given.clear();
      if (!store(left)) { // still too many: at least drop the saved ones from the browser's copy
        const kept = Object.fromEntries(Object.entries(left).filter(([id]) => !(id in S.unstored)));
        try { localStorage.setItem('jsa_postings', JSON.stringify(kept)); } catch (e) { return 'failed: ' + e.message; }
      }
      return n + ' postings saved, ' + Object.keys(left).length + ' left';
    },
    // Asked by the user only: start it, wait() until running is false, then read openStates() (id:state, one per line).
    checkOpen(ids) { checkOpen(ids, conf()); return 'checking ' + ids.length + ' postings'; },
    // id:Apply type, in the words of All jobs. A plain company site gives nothing: its form isn't known yet.
    applyTypes() { return Object.entries(S.apply).filter(([, v]) => sheetType(v)).map(([k, v]) => k + ':' + sheetType(v)).join('\n'); },
    // New cards as tab-separated All jobs rows, columns A to AL (Job Ref .. Estimate), best quick score first; quick score 0 is left out.
    // A job whose title doesn't fit gets `Title not a match` in Gaps (M), which keeps it off the list of jobs to read.
    // Column D (Total score) stays empty: a formula fills it. The quick score goes to AL (Estimate). Column order: the All jobs tab, A to AO.
    rows(found, from = 0, n = 200) {
      const clean = v => String(v == null ? '' : v).replace(/[\t\n\r]+/g, ' ').trim();
      return S.order.map(id => S.cards[id]).filter(c => c.q > 0 && !S.saved.has(c.id)).sort((a, b) => b.q - a.q || (b.d > a.d ? 1 : -1)).slice(from, from + n)
        .map(c => ['', c.c, c.t, '', 'Pre-score', sheetType(S.apply[c.id]), c.url || 'https://www.linkedin.com/jobs/view/' + c.id + '/', '', '', '', c.l, '', fits(c, C.profile) ? '' : 'Title not a match', '', '', c.s, c.d, found, '', '', '', c.id, 'Quick', ...Array(14).fill(''), c.q].map(clean).join('\t')).join('\n');
    },
    openStates(onlyNotOpen = false) { return Object.entries(S.open).filter(([, v]) => !onlyNotOpen || v !== 'open').map(([k, v]) => k + ':' + v).join('\n'); },
    // Trimmed JDs for scoring, a few at a time: keep each call under about 45 KB.
    jd(ids) { return ids.map(id => { const j = S.jds[id] || {}; return `### ${id}\n` + (!S.jds[id] ? 'not fetched' : j.unavailable ? 'JD unavailable' : `criteria: ${(j.crit || []).join('; ')}\nstate: ${j.state}\napply: ${j.apply || 'unknown'}\nflags: ${(j.flags || []).join(' || ') || 'none'}\nyears: ${(j.years || []).join(' || ') || 'none'}\n${j.text}`); }).join('\n\n'); },
    // javascript_tool returns only about 1,000 characters. To read more (top lines, JDs), show it in the page
    // with JSA.show(JSA.top(150)) or JSA.show(JSA.jd([...])), then read it with get_page_text (about 45 KB at most).
    // JSA.show(text, 60000) pads a shorter text, for a session that saves long page reads to a file instead of showing them.
    show(text, min = 0) {
      if (text.length < min) text += '\n' + ('.'.repeat(99) + '\n').repeat(Math.ceil((min - text.length) / 100));
      document.getElementById('jsa-out')?.remove();
      const a = document.createElement('article'); a.id = 'jsa-out';
      const p = document.createElement('pre'); p.style.cssText = 'white-space:pre-wrap;font:12px monospace'; p.textContent = text; a.appendChild(p);
      const host = document.querySelector('main') || document.body;
      [...host.children].forEach(e => { e.style.display = 'none'; }); host.prepend(a);
      return 'shown ' + text.length + ' chars';
    },
    jdFull(id) { return (S.jds[id] || {}).full || ''; },
    // Call once, after the new cards are saved in the sheet. Remembers in this browser today's swept job IDs and when each
    // finished search was swept, so the next run asks only for newer postings. Before that, a run cut short loses nothing.
    commit() {
      try {
        const p = JSON.parse(localStorage.getItem('jsa_swept') || '{}');
        const ids = new Set(p.day === C.day ? p.ids : []); S.order.forEach(id => ids.add(id));
        localStorage.setItem('jsa_swept', JSON.stringify({ day: C.day, ids: [...ids] }));
        localStorage.setItem('jsa_last_sweep', JSON.stringify(Object.assign(lastSweeps(), S.swept)));
        this.rowsSaved();
        return 'saved ' + ids.size + ' job IDs, ' + Object.keys(S.swept).length + ' searches';
      } catch (e) { return 'commit failed: ' + e.message; }
    },
    stop() { S.stopped = S.stopped || STOPPED; return 'stopping'; }
  };
  return 'JSA ready';
})();
