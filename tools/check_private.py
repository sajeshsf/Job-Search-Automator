"""Fail when a tracked file, or a file about to be added, holds personal data. This repo is public.

It finds the usual forms only (see RULES). It can't know a name or an employer, so read your diff as well.
Usage: python3 tools/check_private.py
"""
import re,subprocess,sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
RULES={
 'email address':re.compile(r'\b[\w.+-]+@(?!example\.|users\.noreply\.|linkedin\.com|anthropic\.com)[\w-]+\.(?:com|net|org|edu|io|ca|co|dev|me)\b',re.I),
 'phone number':re.compile(r'(?<![\w/.-])(?:\+?1[ .-])?\(?[2-9]\d{2}\)?[ .-](?!555)[2-9]\d{2}[ .-]\d{4}(?![\w-])'),
 'Google file link or id':re.compile(r'(?:/d/|/folders/|[?&]id=)[\w-]{25,}|(?<![\w/-])1[A-Za-z0-9_-]{43}(?![\w-])'),
 'LinkedIn profile':re.compile(r'linkedin\.com/in/(?!handle\b|example\b|\.\.\.|<|\{|%|["\'`)*\\])[\w-]+',re.I),
 'project link or id':re.compile(r'\b(?:chan|cmsg|user|session|cse|trig)_01[A-Za-z0-9]{10,}'),
 'connector id':re.compile(r'\bmcp__?[A-Za-z_]+_[0-9a-f]{8}\b|Google_(?:Drive|Sheets|Docs)_[0-9a-f]{8}'),
}

def find(text):
    """[(line number, what, the match)]"""
    return [(n,what,m[0]) for n,line in enumerate(text.split('\n'),1) for what,rx in RULES.items() for m in rx.finditer(line)]

def files():
    out=subprocess.run(['git','ls-files','-co','--exclude-standard'],cwd=ROOT,capture_output=True,text=True,check=True).stdout
    return [ROOT/f for f in out.splitlines() if (ROOT/f).is_file()]

def main():
    bad=0
    for f in files():
        try: text=f.read_text(encoding='utf-8')
        except UnicodeDecodeError: continue
        for n,what,_ in find(text): print(f'{f.relative_to(ROOT)}:{n}: {what}'); bad+=1   # the value is not printed: CI logs are public
    print('No personal data found.' if not bad else f'{bad} to remove.')
    return bool(bad)

if __name__=='__main__': sys.exit(main())
