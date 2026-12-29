#!/usr/bin/env node
/**
 * Job Search Automator — PreToolUse Safety Guard for Google Antigravity.
 *
 * Reads Antigravity PreToolUse camelCase JSON from stdin and emits camelCase
 * protojson on stdout: { "decision": "allow" | "deny" | "ask", "reason": "..." }.
 *
 * Enforces deterministic, prompt-injection-proof guardrails:
 *  - Never send, reply, forward, archive, trash, or delete emails via gmail CLI.
 *  - Never run destructive gdrive/gdocs/gsheets delete/clear/empty-trash commands.
 *  - Guard against accidentally writing private CV or Settings data into a git repo.
 */

import fs from 'node:fs';
import path from 'node:path';

function emit(result) {
  process.stdout.write(JSON.stringify(result) + '\n');
  process.exit(0);
}

function readStdin() {
  try {
    return fs.readFileSync(0, 'utf8');
  } catch {
    return '';
  }
}

const DENY_RULES = [
  {
    re: /\bgmail\s+mutate\s+(send|send-draft|send-with-attachment|reply|forward|trash|archive|delete-draft|delete-label)\b/i,
    reason:
      'Blocked by Job Search Automator safety guard: outbound email sending, archiving, trashing, and deleting are forbidden. Use `gmail mutate create-draft` or `gmail mutate add-label` only.'
  },
  {
    re: /\bgmail\s+mutate\s+(batch-modify|thread-modify)\b[^;&|\n]*--remove(?:-labels?)?\s+[^\s;|&]*INBOX/i,
    reason:
      'Blocked by Job Search Automator safety guard: removing INBOX (archiving) from Gmail messages is forbidden.'
  },
  {
    re: /\bgdrive\s+mutate\s+empty-trash\b/i,
    reason:
      'Blocked by Job Search Automator safety guard: `gdrive mutate empty-trash` is permanently destructive and forbidden.'
  },
  {
    re: /\bgdocs\s+mutate\s+delete-doc\b/i,
    reason:
      'Blocked by Job Search Automator safety guard: `gdocs mutate delete-doc` is permanently destructive and forbidden.'
  },
  {
    re: /\bgsheets\s+mutate\s+(delete|delete-sheet|delete-rows|delete-cols|clear)\b/i,
    reason:
      'Blocked by Job Search Automator safety guard: destructive Google Sheets delete/clear operations are forbidden on job search trackers.'
  }
];

const ASK_RULES = [
  {
    // Catch writes of obvious private CV/settings files directly into a git repo folder
    test(cmd, cwd) {
      const mentionsPrivate =
        /(master[-_ ]?cv|curriculum[-_ ]?vitae|settings\.csv|job[-_ ]?postings\.csv)/i.test(cmd);
      if (!mentionsPrivate) return false;
      const writesFile = /(>|tee\s|--out\b|--output\b|-o\s|cp\s|mv\s)/i.test(cmd);
      if (!writesFile) return false;
      // Allow writing into /tmp or Antigravity brain scratch directories
      if (/(\/tmp\/|\.gemini\/antigravity\/brain\/[^\s]+\/scratch\/)/i.test(cmd)) {
        return false;
      }
      // Check if command targets the job-search-automator repo or a git working tree
      const targetsRepo = /job-search-automator/i.test(cmd) || isInsideGitRepo(cwd);
      return targetsRepo;
    },
    reason:
      'Job Search Automator repo hygiene check: this command appears to write a private CV, Settings, or Job Postings file outside /tmp or scratch/. Confirm it will not land in a public git repository.'
  }
];

function isInsideGitRepo(dir) {
  if (!dir) return false;
  let cur = path.resolve(dir);
  for (let i = 0; i < 6; i++) {
    if (fs.existsSync(path.join(cur, '.git'))) return true;
    const parent = path.dirname(cur);
    if (parent === cur) break;
    cur = parent;
  }
  return false;
}

function main() {
  const raw = readStdin().trim();
  if (!raw) emit({ decision: 'allow' });

  let payload;
  try {
    payload = JSON.parse(raw);
  } catch {
    emit({ decision: 'allow' });
  }

  const toolCall = payload?.toolCall || {};
  const toolName = String(toolCall.name || '').toLowerCase();
  if (toolName && toolName !== 'run_command') {
    emit({ decision: 'allow' });
  }

  const args = toolCall.args || {};
  const cmd = String(args.CommandLine || args.commandLine || args.command || '');
  if (!cmd) emit({ decision: 'allow' });

  for (const rule of DENY_RULES) {
    if (rule.re.test(cmd)) {
      emit({ decision: 'deny', reason: rule.reason });
    }
  }

  for (const rule of ASK_RULES) {
    if (rule.test(cmd, payload?.cwd || '')) {
      emit({ decision: 'ask', reason: rule.reason });
    }
  }

  emit({ decision: 'allow' });
}

main();
