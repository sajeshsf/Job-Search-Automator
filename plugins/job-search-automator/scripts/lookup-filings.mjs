#!/usr/bin/env node
/**
 * Job Search Automator — Headless Public Government Filings Wrapper (Node.js).
 *
 * Reuses `skills/linkedin-daily-job-scan/references/filings.js` directly (which
 * natively exposes `globalThis.FILINGS` with Node.js `load(kind, [urls])` support)
 * for US DOL PERM certified filings and Government of Canada positive LMIAs.
 *
 * Usage:
 *   node lookup-filings.mjs --kind perm|lmia --urls <url1,url2> --companies <file.json> [--out <out.json>]
 *   node lookup-filings.mjs --kind perm|lmia --urls <url1,url2> --companies-inline "Acme,Beta"
 *   node lookup-filings.mjs self-test
 */

import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const FILINGS_PATH = path.resolve(
  __dirname,
  '../skills/linkedin-daily-job-scan/references/filings.js'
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

function loadFilings() {
  const code = fs.readFileSync(FILINGS_PATH, 'utf8');
  const sandbox = {
    globalThis: null,
    fetch: globalThis.fetch,
    Blob: globalThis.Blob,
    DecompressionStream: globalThis.DecompressionStream,
    TextDecoderStream: globalThis.TextDecoderStream,
    TextDecoder: globalThis.TextDecoder,
    Uint8Array,
    DataView,
    Map,
    Set,
    Array,
    Object,
    String,
    Number,
    RegExp,
    Math,
    Promise,
    Error,
    Date,
    decodeURIComponent,
    setTimeout,
    clearTimeout,
    console
  };
  sandbox.globalThis = sandbox;
  const ctx = vm.createContext(sandbox);
  const ready = vm.runInContext(code, ctx, { filename: 'filings.js' });
  if (ready !== 'FILINGS ready' || !sandbox.FILINGS) {
    throw new Error(`Unexpected filings.js init result: ${String(ready)}`);
  }
  return sandbox.FILINGS;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args._[0] === 'self-test') {
    const FILINGS = loadFilings();
    console.log(JSON.stringify({ ok: true, filings: FILINGS_PATH, status: FILINGS.status() }));
    process.exit(0);
  }

  if (!args.kind || !args.urls || (!args.companies && !args['companies-inline'])) {
    console.log(
      'Usage:\n' +
        '  node lookup-filings.mjs --kind perm|lmia --urls <url1,url2> --companies <file.json> [--out <out.json>]\n' +
        '  node lookup-filings.mjs --kind perm|lmia --urls <url1,url2> --companies-inline "Acme,Beta"\n' +
        '  node lookup-filings.mjs self-test'
    );
    process.exit(args._[0] === 'help' || args.help ? 0 : 1);
  }

  const urls = String(args.urls)
    .split(',')
    .map(s => s.trim())
    .filter(Boolean);
  const companies = args.companies
    ? JSON.parse(fs.readFileSync(args.companies, 'utf8'))
    : String(args['companies-inline'])
        .split(',')
        .map(s => s.trim())
        .filter(Boolean);

  const FILINGS = loadFilings();
  FILINGS.load(args.kind, urls);
  let status = FILINGS.status();
  while (status.state === 'loading') {
    status = await FILINGS.wait(30);
  }

  if (status.state !== 'ready') {
    console.error(JSON.stringify({ ok: false, status }));
    process.exit(1);
  }

  const matches = FILINGS.find(companies);
  const result = { ok: true, status, matches };
  const json = JSON.stringify(result, null, 2);
  if (args.out) fs.writeFileSync(args.out, json);
  else process.stdout.write(json + '\n');
}

main().catch(err => {
  console.error(String(err?.stack || err));
  process.exit(1);
});
