from pathlib import Path
import sys, subprocess
root = Path(__file__).resolve().parent
required = [
    'index.html','privacy.html','rights.html','404.html','README.md','LICENSE','.nojekyll',
    'Tatsiana_Dzemesh_CV_English.pdf','Tatsiana_Dzemesh_CV_Polski.pdf',
    'Tatsiana_Dzemesh_Cover_Letter_English_No_Date.pdf',
    'Tatsiana_Dzemesh_List_Motywacyjny_Polski_Bez_Daty.pdf'
]
errors=[]
for name in required:
    if not (root/name).is_file(): errors.append(f'Missing: {name}')
html=(root/'index.html').read_text(encoding='utf-8')
for name in required[7:]:
    if name not in html: errors.append(f'HTML does not link: {name}')
for name in required[7:]:
    if (root/name).read_bytes()[:4] != b'%PDF': errors.append(f'Invalid PDF signature: {name}')
for p in root.iterdir():
    if p.name == 'validate.py':
        continue
    if not p.is_file():
        continue
    if p.suffix.lower() in {'.html','.md','.txt','.py','.svg'} or p.name == 'LICENSE':
        try: text=p.read_text(encoding='utf-8')
        except Exception: continue
        for bad in ['Tatiana Dzamesh','Tatiana_Dzamesh','tatiana-profile.jpg','19 July 2026','19 lipca 2026']:
            if bad in text: errors.append(f'Forbidden stale text in {p.name}: {bad}')
for name in required[7:]:
    try:
        text=subprocess.check_output(['pdftotext', str(root/name), '-'], text=True, errors='ignore')
    except Exception:
        text=''
    if ('Tatiana ' + 'Dzamesh') in text:
        errors.append(f'Forbidden stale name in {name}')
    if 'Tatsiana Dzemesh' not in text:
        errors.append(f'Updated name missing in {name}')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print('Validation passed: updated name, links, filenames and PDFs verified.')
