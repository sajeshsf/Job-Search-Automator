#!/usr/bin/env node
/**
 * Job Search Automator — MIT CAPD Resume & Cover Letter PDF Builder/Verifier (v0.38+).
 *
 * Checks exported PDFs against:
 *  - `resume` mode (`skills/resume-file/references/resume-layout.md`):
 *    Times New Roman (or Tinos/Times serif) via `pdffonts`, max 2 pages,
 *    exact 1 full page or 2 full pages, ~450–550 words/page.
 *  - `cover-letter` mode (`skills/write-cover-letter/references/cover-letter-guide.md`):
 *    Times New Roman serif via `pdffonts`, exactly 1 page, ~250–400 body words.
 *
 * Also supports `build`: uploads HTML/DOCX to Drive as a Google Doc, exports PDF
 * into scratch, and runs `check`.
 *
 * Usage:
 *   node verify-resume-pdf.mjs check --pdf <file.pdf> [--mode resume|cover-letter]
 *   node verify-resume-pdf.mjs build --html <file.html> --name "<Title>" --folder <FOLDER_ID> --scratch <dir> [--mode resume|cover-letter]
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

function run(cmd, cmdArgs) {
  return execFileSync(cmd, cmdArgs, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
}

function checkPdf(pdfPath, mode = 'resume') {
  if (!fs.existsSync(pdfPath)) {
    throw new Error(`PDF not found: ${pdfPath}`);
  }

  const fontOut = run('pdffonts', [pdfPath]);
  const fontLines = fontOut.trim().split('\n').slice(2).filter(Boolean);
  const fonts = fontLines.map(line => line.trim().split(/\s+/)[0]);
  const hasTimes = fonts.some(f => /(times|tinos|liberationserif|nimbusroman)/i.test(f));
  const hasArialOnly = fonts.length > 0 && fonts.every(f => /(arial|arimo|helvetica|sans)/i.test(f));

  const rawText = run('pdftotext', [pdfPath, '-']);
  const pageTexts = rawText.split('\f');
  if (pageTexts.length > 1 && pageTexts[pageTexts.length - 1].trim() === '') {
    pageTexts.pop();
  }

  const pages = pageTexts.length;
  const pageStats = pageTexts.map((txt, idx) => {
    const words = (txt.match(/\b[\w+#./'-]+\b/g) || []).length;
    const nonEmptyLines = txt
      .split('\n')
      .map(l => l.trim())
      .filter(Boolean).length;
    return { page: idx + 1, words, nonEmptyLines };
  });

  const totalWords = pageStats.reduce((s, p) => s + p.words, 0);
  const warnings = [];

  if (hasArialOnly || !hasTimes) {
    warnings.push(
      `Font check: expected Times New Roman (or Tinos/Times serif), found [${fonts.join(', ')}]. If Google Docs ignored the CSS stylesheet and used Arial, trash the Doc and re-upload.`
    );
  }

  if (mode === 'cover-letter') {
    if (pages !== 1) {
      warnings.push(`Cover letter must be exactly 1 page (got ${pages} pages).`);
    }
    if (totalWords < 250 || totalWords > 480) {
      warnings.push(
        `Cover letter total words = ${totalWords} (target ~250–400 body words plus header/recipient/closing).`
      );
    }
  } else {
    if (pages > 2) {
      warnings.push(`Page count is ${pages} (maximum allowed is 2 full pages).`);
    }
    for (const ps of pageStats) {
      if (ps.words < 400 || ps.words > 600) {
        warnings.push(`Page ${ps.page} has ${ps.words} words (target ~450–550 words per full page).`);
      }
    }
    if (pages === 2 && pageStats[0].nonEmptyLines > 0) {
      const fillRatio = pageStats[1].nonEmptyLines / pageStats[0].nonEmptyLines;
      if (fillRatio < 0.8) {
        warnings.push(
          `Page 2 appears partially filled (~${Math.round(fillRatio * 100)}% of Page 1's line count). Fill page 2 with more relevant master-CV lines or trim to 1 full page.`
        );
      }
    }
  }

  return {
    ok: warnings.length === 0,
    mode,
    pdf: pdfPath,
    pages,
    totalWords,
    pageStats,
    fonts,
    hasTimes,
    warnings
  };
}

function buildDoc({ htmlPath, name, folderId, scratchDir, mode = 'resume' }) {
  const dir = scratchDir || os.tmpdir();
  fs.mkdirSync(dir, { recursive: true });

  const ext = path.extname(htmlPath) || '.html';
  const staged = path.join(dir, `${name}${ext}`);
  if (path.resolve(htmlPath) !== path.resolve(staged)) {
    fs.copyFileSync(htmlPath, staged);
  }

  const uploadArgs = [
    'mutate',
    'upload',
    staged,
    '--mime-type',
    'application/vnd.google-apps.document',
    '--json'
  ];
  if (folderId) uploadArgs.push('--parent', folderId);

  const uploadOut = run('gdrive', uploadArgs);
  let docId = '';
  try {
    const parsed = JSON.parse(uploadOut);
    docId = parsed.id || parsed.Id || parsed.fileId || '';
  } catch {
    const m = uploadOut.match(/\b([a-zA-Z0-9_-]{20,})\b/);
    docId = m ? m[1] : '';
  }
  if (!docId) {
    throw new Error(`Could not extract Google Doc ID from gdrive upload output: ${uploadOut}`);
  }

  const outPdf = path.join(dir, `${name}.pdf`);
  run('gdocs', ['readonly', 'export', docId, '--format', 'pdf', '--output', outPdf]);

  let docUrl = `https://docs.google.com/document/d/${docId}/edit`;
  try {
    const urlOut = run('gdocs', ['readonly', 'get-url', docId]).trim();
    const m = urlOut.match(/https:\/\/docs\.google\.com\/document\/d\/[^\s]+/);
    if (m) docUrl = m[0];
  } catch {}

  const verification = checkPdf(outPdf, mode);
  return { docId, docUrl, pdfPath: outPdf, verification };
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  const cmd = args._[0];
  const mode = args.mode || 'resume';

  if (!cmd || cmd === 'help' || args.help) {
    console.log(
      'Usage:\n' +
        '  node verify-resume-pdf.mjs check --pdf <file.pdf> [--mode resume|cover-letter]\n' +
        '  node verify-resume-pdf.mjs build --html <file.html|.docx> --name "<Title>" --folder <FOLDER_ID> --scratch <dir> [--mode resume|cover-letter]'
    );
    process.exit(0);
  }

  if (cmd === 'check') {
    if (!args.pdf) throw new Error('check requires --pdf <file.pdf>');
    console.log(JSON.stringify(checkPdf(args.pdf, mode), null, 2));
    return;
  }

  if (cmd === 'build') {
    if (!args.html || !args.name) {
      throw new Error('build requires --html <file.html|.docx> and --name "<Title>"');
    }
    const res = buildDoc({
      htmlPath: args.html,
      name: args.name,
      folderId: args.folder || '',
      scratchDir: args.scratch,
      mode
    });
    console.log(JSON.stringify(res, null, 2));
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
