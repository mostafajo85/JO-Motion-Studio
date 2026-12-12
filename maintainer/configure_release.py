#!/usr/bin/env python3
"""Configure the official download source of a JO Motion Studio release (maintainer tool).

Edits only the `source` block of the release manifest embedded in the Setup Master Prompt
(between the JO-RELEASE-MANIFEST markers) and, optionally, the public RELEASE_MANIFEST.json.
It never changes checksums. Standard library only.

Examples:
  python3 configure_release.py --setup 01_Setup_Master_Prompt_V1.3.md --manifest RELEASE_MANIFEST.json \
      --github owner/repo --tag v1.3.0 --payload JO-Motion-Studio-Payload-v1.3.0.zip
  python3 configure_release.py --setup 01_Setup_Master_Prompt_V1.3.md --gdrive FILE_ID
  python3 configure_release.py --setup 01_Setup_Master_Prompt_V1.3.md --url https://example.org/JO.zip
  python3 configure_release.py --setup 01_Setup_Master_Prompt_V1.3.md --manual https://example.org/release-page
  python3 configure_release.py --setup 01_Setup_Master_Prompt_V1.3.md --show
"""
import argparse, hashlib, json, re, sys
from pathlib import Path

BEGIN, END = '<!-- JO-RELEASE-MANIFEST:BEGIN -->', '<!-- JO-RELEASE-MANIFEST:END -->'
BLOCK = re.compile(re.escape(BEGIN) + r'\s*```json\s*(.*?)\s*```\s*' + re.escape(END), re.S)

def load(setup):
    text = Path(setup).read_text(encoding='utf-8')
    m = BLOCK.search(text)
    if not m:
        sys.exit('Embedded manifest markers not found in ' + setup)
    return text, m, json.loads(m.group(1))

def https(url):
    if not re.fullmatch(r'https://[^\s"\'<>]+', url or ''):
        sys.exit('Refusing a non-HTTPS or malformed URL: %r' % url)
    return url

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--setup', required=True)
    a.add_argument('--manifest')
    a.add_argument('--payload', help='local payload ZIP to check against the embedded SHA-256')
    g = a.add_mutually_exclusive_group()
    g.add_argument('--url'); g.add_argument('--gdrive'); g.add_argument('--manual')
    g.add_argument('--github'); g.add_argument('--show', action='store_true'); g.add_argument('--clear', action='store_true')
    a.add_argument('--tag')
    a.add_argument('--remote-manifest', help='https URL where the public RELEASE_MANIFEST.json is hosted')
    o = a.parse_args()
    text, m, man = load(o.setup)
    if o.show:
        print(json.dumps(man['source'], indent=2)); return
    if o.payload:
        h = hashlib.sha256(Path(o.payload).read_bytes()).hexdigest()
        if h != man['archive']['sha256']:
            sys.exit('Payload SHA-256 %s does not match the embedded %s' % (h, man['archive']['sha256']))
        print('payload hash ok')
    f = man['archive']['file']
    src = {'configured': False, 'method': None, 'archiveUrl': None, 'googleDriveFileId': None,
           'githubRepo': None, 'githubTag': None, 'releasePage': None,
           'maintainerNote': 'Set with maintainer/configure_release.py. Never guessed by an assistant.'}
    if o.url:
        src.update(configured=True, method='direct', archiveUrl=https(o.url))
    elif o.gdrive:
        if not re.fullmatch(r'[A-Za-z0-9_-]{10,}', o.gdrive): sys.exit('Invalid Google Drive file id')
        src.update(configured=True, method='gdrive', googleDriveFileId=o.gdrive,
                   archiveUrl='https://drive.google.com/uc?export=download&id=' + o.gdrive)
    elif o.github:
        if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', o.github) or not o.tag: sys.exit('Use --github owner/repo --tag <tag>')
        src.update(configured=True, method='github', githubRepo=o.github, githubTag=o.tag,
                   archiveUrl='https://github.com/%s/releases/download/%s/%s' % (o.github, o.tag, f))
    elif o.manual:
        src.update(configured=False, method='manual', releasePage=https(o.manual))
    elif not o.clear and not o.remote_manifest:
        sys.exit('Choose --url, --gdrive, --github, --manual, --clear, --remote-manifest or --show')
    if o.url or o.gdrive or o.github or o.manual or o.clear:
        man['source'] = src
    if o.remote_manifest:
        man['remoteManifestUrl'] = https(o.remote_manifest)
    block = BEGIN + '\n```json\n' + json.dumps(man, ensure_ascii=False, indent=2) + '\n```\n' + END
    Path(o.setup).write_text(text[:m.start()] + block + text[m.end():], encoding='utf-8')
    if o.manifest:
        Path(o.manifest).write_text(json.dumps(man, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(man['source'], indent=2))
    print('Updated. Re-run SHA256SUMS for the files you publish; checksums inside the manifest are unchanged.')

if __name__ == '__main__':
    main()
