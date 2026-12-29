#!/usr/bin/env node
/**
 * Job Search Automator — Safe Google Sheets Batch Helper.
 *
 * Wraps Antigravity's official `gsheets` CLI so large TSV outputs from `collector.js`
 * (`JSA.rows()`, `JSA.postingRows()`) append cleanly in chunks without fragile
 * clipboard pasting and without ever issuing unsafe `copyPaste`/`repeatCell`/`sortSpecs`.
 *
 * Usage:
 *   node gsheets-batch.mjs append-tsv --sheet-id <ID> --tab "All jobs" --tsv <file.tsv> [--value-input RAW] [--batch-size 150] [--scratch /tmp]
 *   node gsheets-batch.mjs validate-ops --ops <ops.json>
 *   node gsheets-batch.mjs unscored --sheet-id <ID> --scratch <dir> [--out <unscored.json>]
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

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

function validateOps(ops) {
  if (!Array.isArray(ops)) throw new Error('ops.json must be a JSON array');
  const allowed = new Set(['read', 'write', 'append']);
  for (let i = 0; i < ops.length; i++) {
    const op = ops[i];
    if (!op || typeof op !== 'object') throw new Error(`op[${i}] must be an object`);
    if (!allowed.has(op.op)) {
      throw new Error(`op[${i}] uses forbidden or unknown op "${op.op}" (allowed: read, write, append)`);
    }
    if ('values' in op) {
      throw new Error(`op[${i}] uses "values" instead of "data" — gsheets batch requires "data"`);
    }
    if ((op.op === 'write' || op.op === 'append') && !Array.isArray(op.data)) {
      throw new Error(`op[${i}] (${op.op}) must provide a 2D array in "data"`);
    }
  }
  return { ok: true, count: ops.length };
}

function parseCsv(text) {
  const rows = [];
  let row = [], cell = '', inQuotes = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (inQuotes) {
      if (ch === '"' && text[i + 1] === '"') {
        cell += '"';
        i++;
      } else if (ch === '"') {
        inQuotes = false;
      } else {
        cell += ch;
      }
    } else if (ch === '"') {
      inQuotes = true;
    } else if (ch === ',') {
      row.push(cell);
      cell = '';
    } else if (ch === '\r') {
      continue;
    } else if (ch === '\n') {
      row.push(cell);
      rows.push(row);
      row = [];
      cell = '';
    } else {
      cell += ch;
    }
  }
  if (cell.length > 0 || row.length > 0) {
    row.push(cell);
    rows.push(row);
  }
  return rows;
}

function appendTsv({ sheetId, tab, tsvPath, valueInput, batchSize, scratchDir }) {
  const raw = fs.readFileSync(tsvPath, 'utf8').trim();
  if (!raw) return { ok: true, appended: 0, batches: 0 };

  const rows = raw
    .split('\n')
    .filter(line => line.length > 0)
    .map(line => line.split('\t'));

  const tmpDir = scratchDir || os.tmpdir();
  fs.mkdirSync(tmpDir, { recursive: true });
  const range = tab.includes(' ') ? `'${tab}'!A1` : `${tab}!A1`;

  let batches = 0;
  for (let i = 0; i < rows.length; i += batchSize) {
    const slice = rows.slice(i, i + batchSize);
    const ops = [{ op: 'append', range, data: slice, value_input: valueInput }];
    validateOps(ops);
    const opsFile = path.join(tmpDir, `jsa-gsheets-batch-${Date.now()}-${batches}.json`);
    fs.writeFileSync(opsFile, JSON.stringify(ops));
    try {
      execFileSync('gsheets', ['mutate', 'batch', sheetId, '-f', opsFile], {
        stdio: 'pipe',
        encoding: 'utf8'
      });
    } finally {
      try {
        fs.unlinkSync(opsFile);
      } catch {}
    }
    batches++;
  }

  return { ok: true, appended: rows.length, batches, tab };
}

function extractUnscored({ sheetId, scratchDir, outPath }) {
  const dir = scratchDir || os.tmpdir();
  fs.mkdirSync(dir, { recursive: true });
  const csvPath = path.join(dir, `jsa-all-jobs-${Date.now()}.csv`);

  execFileSync(
    'gsheets',
    ['readonly', 'export', sheetId, csvPath, '--format', 'csv', '--sheet', 'All jobs'],
    { stdio: 'pipe', encoding: 'utf8' }
  );

  const rows = parseCsv(fs.readFileSync(csvPath, 'utf8'));
  if (!rows.length) return { ok: true, totalRows: 0, unscored: [] };

  const header = rows[0].map(h => h.trim());
  const idx = name => header.findIndex(h => h.toLowerCase() === name.toLowerCase());
  const iStatus = idx('Status') >= 0 ? idx('Status') : 1;
  const iTitle = idx('Title') >= 0 ? idx('Title') : 3;
  const iLink = idx('Job link') >= 0 ? idx('Job link') : 4;
  const iCompany = idx('Company') >= 0 ? idx('Company') : 7;
  const iLocation = idx('Location') >= 0 ? idx('Location') : 8;
  const iPosted = idx('Posted') >= 0 ? idx('Posted') : 10;
  const iGaps = idx('Gaps') >= 0 ? idx('Gaps') : 12;
  const iSource = idx('Source search') >= 0 ? idx('Source search') : 14;
  const iFound = idx('Found') >= 0 ? idx('Found') : 15;
  const iJobId = idx('Job ID') >= 0 ? idx('Job ID') : 17;
  const iScoreType = idx('Score type') >= 0 ? idx('Score type') : 18;
  const iEstimate = idx('Estimate') >= 0 ? idx('Estimate') : 35;

  const appliedStatuses = new Set(['applied', 'received', 'assessment', 'interview', 'offer', 'rejected']);
  const waiting = [];

  for (let r = 1; r < rows.length; r++) {
    const cols = rows[r];
    const status = (cols[iStatus] || '').trim();
    const gaps = (cols[iGaps] || '').trim();
    const scoreType = (cols[iScoreType] || '').trim();
    const isAppliedQuick = appliedStatuses.has(status.toLowerCase()) && scoreType.toLowerCase() === 'quick';
    const isUnscored = status.toLowerCase() === 'unscored' && !gaps;

    if (!isUnscored && !isAppliedQuick) continue;

    waiting.push({
      rowNumber: r + 1,
      jobId: (cols[iJobId] || '').trim(),
      status,
      priorityApplied: isAppliedQuick,
      title: (cols[iTitle] || '').trim(),
      company: (cols[iCompany] || '').trim(),
      location: (cols[iLocation] || '').trim(),
      posted: (cols[iPosted] || '').trim(),
      link: (cols[iLink] || '').trim(),
      source: (cols[iSource] || '').trim(),
      found: (cols[iFound] || '').trim(),
      estimate: Number(cols[iEstimate] || 0) || 0
    });
  }

  const result = {
    ok: true,
    totalRows: rows.length - 1,
    waitingCount: waiting.length,
    csvPath,
    waiting
  };
  if (outPath) fs.writeFileSync(outPath, JSON.stringify(result, null, 2));
  return result;
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  const cmd = args._[0];

  if (!cmd || cmd === 'help' || args.help) {
    console.log(
      'Usage:\n' +
        '  node gsheets-batch.mjs validate-ops --ops <ops.json>\n' +
        '  node gsheets-batch.mjs append-tsv --sheet-id <ID> --tab "<Tab>" --tsv <file.tsv> [--value-input RAW] [--batch-size 150] [--scratch <dir>]\n' +
        '  node gsheets-batch.mjs unscored --sheet-id <ID> --scratch <dir> [--out <unscored.json>]'
    );
    process.exit(0);
  }

  if (cmd === 'validate-ops') {
    const ops = JSON.parse(fs.readFileSync(args.ops, 'utf8'));
    console.log(JSON.stringify(validateOps(ops)));
    return;
  }

  if (cmd === 'append-tsv') {
    if (!args['sheet-id'] || !args.tab || !args.tsv) {
      throw new Error('append-tsv requires --sheet-id, --tab, and --tsv');
    }
    const res = appendTsv({
      sheetId: args['sheet-id'],
      tab: args.tab,
      tsvPath: args.tsv,
      valueInput: args['value-input'] || 'RAW',
      batchSize: Number(args['batch-size'] || 150),
      scratchDir: args.scratch
    });
    console.log(JSON.stringify(res));
    return;
  }

  if (cmd === 'unscored') {
    if (!args['sheet-id']) throw new Error('unscored requires --sheet-id');
    const res = extractUnscored({
      sheetId: args['sheet-id'],
      scratchDir: args.scratch,
      outPath: args.out
    });
    console.log(JSON.stringify({ ok: res.ok, totalRows: res.totalRows, waitingCount: res.waitingCount, csvPath: res.csvPath, out: args.out || null }));
    return;
  }

  throw new Error(`Unknown subcommand: ${cmd}`);
}

try {
  main();
} catch (err) {
  console.error(String(err?.message || err));
  process.exit(1);
}
