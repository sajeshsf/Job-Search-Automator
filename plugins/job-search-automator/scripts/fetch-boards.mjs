#!/usr/bin/env node
/**
 * Job Search Automator — Headless Public Job Boards Wrapper (Node.js).
 *
 * Reuses `skills/linkedin-daily-job-scan/references/collector.js` directly inside a
 * lightweight `node:vm` sandbox so Greenhouse, Lever, and Ashby public API logic
 * stays a single source of truth (zero duplicated parser or normalization code).
 *
 * Usage:
 *   node fetch-boards.mjs openings --input <cfg.json> [--found "YYYY-MM-DD HH:MM"] [--cache <cache.json>] [--out <out.json>]
 *   node fetch-boards.mjs fetch-boards --input <jobs.json> [--cache <cache.json>] [--out <out.json>]
 *   node fetch-boards.mjs self-test
 *
 * Never contacts linkedin.com; rejects LinkedIn URLs/methods by design.
 */

import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const COLLECTOR_PATH = path.resolve(
  __dirname,
  '../skills/linkedin-daily-job-scan/references/collector.js'
);

function parseArgs(argv) {
  const args = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const key = a.slice(2);
      const next = argv[i + 1];
      if (!next || next.startsWith('--')) {
        args[key] = true;
      } else {
        args[key] = next;
        i++;
      }
    } else {
      args._.push(a);
    }
  }
  return args;
}

function createStorage(cachePath) {
  const store = new Map();
  if (cachePath && fs.existsSync(cachePath)) {
    try {
      const data = JSON.parse(fs.readFileSync(cachePath, 'utf8'));
      for (const [k, v] of Object.entries(data)) store.set(k, String(v));
    } catch {
      // Ignore corrupt cache
    }
  }
  return {
    getItem(k) {
      return store.has(k) ? store.get(k) : null;
    },
    setItem(k, v) {
      store.set(k, String(v));
    },
    removeItem(k) {
      store.delete(k);
    },
    flush() {
      if (!cachePath) return;
      fs.mkdirSync(path.dirname(cachePath), { recursive: true });
      const obj = Object.fromEntries(store.entries());
      // Persist board discovery cache only (keep pending postings ephemeral per run)
      const persisted = {};
      if (obj.jsa_boards) persisted.jsa_boards = obj.jsa_boards;
      fs.writeFileSync(cachePath, JSON.stringify(persisted, null, 2));
    }
  };
}

function loadCollector(cachePath) {
  const code = fs.readFileSync(COLLECTOR_PATH, 'utf8');
  const localStorage = createStorage(cachePath);

  const safeFetch = async (url, opts) => {
    const s = String(url);
    if (!/^https:\/\/(boards-api\.greenhouse\.io|api\.lever\.co|api\.ashbyhq\.com)\//i.test(s)) {
      throw new Error(`Blocked non-public-ATS URL in headless fetch-boards.mjs: ${s}`);
    }
    return globalThis.fetch(s, opts);
  };

  const sandbox = {
    window: {},
    globalThis: null,
    location: { origin: 'https://api.lever.co', href: 'https://api.lever.co/v0/postings/lever?mode=json' },
    localStorage,
    fetch: safeFetch,
    URL,
    URLSearchParams,
    Date,
    Math,
    JSON,
    Set,
    Map,
    RegExp,
    Array,
    Object,
    String,
    Number,
    Boolean,
    Promise,
    Error,
    setTimeout,
    clearTimeout,
    console
  };
  sandbox.globalThis = sandbox;
  sandbox.window = sandbox;

  const ctx = vm.createContext(sandbox);
  const ready = vm.runInContext(code, ctx, { filename: 'collector.js' });
  if (ready !== 'JSA ready' || !sandbox.JSA) {
    throw new Error(`Unexpected collector.js init result: ${String(ready)}`);
  }
  return { JSA: sandbox.JSA, localStorage };
}

function drainPostings(JSA) {
  const chunks = [];
  for (;;) {
    const st = JSA.status();
    if (!st.postingsToSave) break;
    const tsv = JSA.postingRows(0, 50);
    if (!tsv) break;
    chunks.push(tsv);
    JSA.postingsSaved();
  }
  return chunks.join('\n');
}

function drainRows(JSA, found) {
  const chunks = [];
  for (;;) {
    const st = JSA.status();
    if (!st.rowsTotal) break;
    const tsv = JSA.rows(found, 0, 200);
    if (!tsv) break;
    chunks.push(tsv);
    JSA.rowsSaved();
  }
  return chunks.join('\n');
}

async function waitDone(JSA, onBatch) {
  for (;;) {
    const st = await JSA.wait(30);
    if (onBatch) onBatch();
    if (!st.running) return st;
  }
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const cmd = args._[0];

  if (!cmd || cmd === '--help' || cmd === 'help') {
    console.log(
      'Usage:\n' +
        '  node fetch-boards.mjs openings --input <cfg.json> [--found "YYYY-MM-DD HH:MM"] [--cache <cache.json>] [--out <out.json>]\n' +
        '  node fetch-boards.mjs fetch-boards --input <jobs.json> [--cache <cache.json>] [--out <out.json>]\n' +
        '  node fetch-boards.mjs self-test'
    );
    process.exit(0);
  }

  if (cmd === 'self-test') {
    const { JSA } = loadCollector(null);
    const st = JSA.status();
    console.log(JSON.stringify({ ok: true, collector: COLLECTOR_PATH, status: st }));
    process.exit(0);
  }

  if (!args.input) {
    console.error('Error: --input <json-file> is required.');
    process.exit(1);
  }

  const input = JSON.parse(fs.readFileSync(args.input, 'utf8'));
  const { JSA, localStorage } = loadCollector(args.cache || null);
  const postingsParts = [];
  const rowsParts = [];
  const found =
    args.found ||
    new Date().toISOString().slice(0, 16).replace('T', ' ');

  if (cmd === 'openings') {
    JSA.openings(input);
    const status = await waitDone(JSA, () => {
      const p = drainPostings(JSA);
      if (p) postingsParts.push(p);
    });
    const finalPostings = drainPostings(JSA);
    if (finalPostings) postingsParts.push(finalPostings);
    const finalRows = drainRows(JSA, found);
    if (finalRows) rowsParts.push(finalRows);

    localStorage.flush();
    const out = {
      status,
      report: JSA.openingsReport(),
      rowsTsv: rowsParts.join('\n'),
      postingsTsv: postingsParts.join('\n')
    };
    const json = JSON.stringify(out, null, 2);
    if (args.out) fs.writeFileSync(args.out, json);
    else process.stdout.write(json + '\n');
    return;
  }

  if (cmd === 'fetch-boards') {
    const list = Array.isArray(input) ? input : input.jobs || [];
    JSA.fetchBoards(list);
    const status = await waitDone(JSA, () => {
      const p = drainPostings(JSA);
      if (p) postingsParts.push(p);
    });
    const finalPostings = drainPostings(JSA);
    if (finalPostings) postingsParts.push(finalPostings);

    localStorage.flush();
    const out = {
      status,
      report: JSA.boardReport(),
      postingsTsv: postingsParts.join('\n')
    };
    const json = JSON.stringify(out, null, 2);
    if (args.out) fs.writeFileSync(args.out, json);
    else process.stdout.write(json + '\n');
    return;
  }

  console.error(`Unknown subcommand: ${cmd}`);
  process.exit(1);
}

main().catch(err => {
  console.error(String(err?.stack || err));
  process.exit(1);
});
