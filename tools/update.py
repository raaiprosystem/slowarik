#!/usr/bin/env python3
"""Обновляет сайт из словарика Claude.
Запуск: GH_TOKEN=... python3 tools/update.py <index.html, сохранённый read_artifact>"""
import base64, json, os, re, subprocess, sys, tempfile
from pathlib import Path

repo = Path(__file__).resolve().parent.parent
token = os.environ.get('GH_TOKEN') or sys.exit('Нет GH_TOKEN')
page = Path(sys.argv[1]).read_text(encoding='utf-8')

def tag(name):
    m = re.search(r'<script[^>]*id="%s">(.*?)</script>' % name, page, re.S)
    return m.group(1) if m else sys.exit('В странице нет блока ' + name)

src = tag('src').strip()
out = base64.b64decode(src).decode()
# Репозиторий открыт: слова и код пользователя в файл не кладём.
for mark, value in (('__SR' 'C__', src), ('__SE' 'ED__', '{"stamp":0,"docs":[]}'), ('__SN' 'D__', tag('sounds'))):
    if out.count(mark) != 1:
        sys.exit('Шаблон изменился: ' + mark)
    out = out.replace(mark, value, 1)

with tempfile.TemporaryDirectory() as tmp:
    for i, js in enumerate(re.findall(r'<script>(.*?)</script>', out, re.S)):
        f = Path(tmp) / f'{i}.js'
        f.write_text(js, encoding='utf-8')
        subprocess.run(['node', '--check', str(f)], check=True)

def git(*args, **kw):
    return subprocess.run(['git', '-C', str(repo), *args], check=True, **kw)

git('pull', '-q', '--ff-only', 'origin', 'main')
(repo / 'index.html').write_text(out, encoding='utf-8')
pron = Path(sys.argv[1]).with_name('pron.js')
if not pron.exists():
    sys.exit('Нет файла pron.js рядом со страницей')
(repo / 'pron.js').write_bytes(pron.read_bytes())
if not git('status', '--porcelain', 'index.html', 'pron.js', capture_output=True).stdout:
    sys.exit(print('Изменений нет, сайт уже свежий.'))
git('add', 'index.html', 'pron.js')
git('-c', 'user.name=raaiprosystem', '-c', 'user.email=raaiprosystem@users.noreply.github.com', 'commit', '-qm', 'Обновление словарика')
auth = base64.b64encode(f'x-access-token:{token}'.encode()).decode()
env = dict(os.environ, GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0='http.extraHeader', GIT_CONFIG_VALUE_0='Authorization: Basic ' + auth)
git('push', '-q', 'origin', 'main', env=env)
print('Сайт обновлён.')
