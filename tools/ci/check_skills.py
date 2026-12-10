#!/usr/bin/env python3
"""個人公開技能正本 repo（ai-skills）的自動檢查。GitHub Actions 每次推送都會跑；本機也能跑。

usage: python3 tools/ci/check_skills.py [REPO_ROOT]

檢查項目（任何一項 ❌ 就以錯誤結束）：
  1. 所有腳本（skills/*/scripts/*.py、tools/**/*.py）語法正確
  2. 每個 skills/<name>/ 都有 SKILL.md，且開頭含 YAML frontmatter（name、description）
  3. AGENTS.md 與 README.md 裡用 `…` 寫到的本 repo 內路徑都存在
  4. 公開 repo 安全檢查：不放交接檔、私人資料夾、token、私鑰或私人聯絡信箱
"""
import glob
import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', '..'))
ERR, OK = [], []


def bad(msg, detail=''):
    ERR.append(msg)
    print('❌ ' + msg)
    if detail:
        print('   ' + detail.replace('\n', '\n   ')[-2000:])


def good(msg):
    OK.append(msg)
    print('✅ ' + msg)


def p(*a):
    return os.path.join(ROOT, *a)


# 1. 語法
scripts = sorted(glob.glob(p('skills', '*', 'scripts', '*.py')) + glob.glob(p('tools', '**', '*.py'), recursive=True))
broken = []
for f in scripts:
    try:
        compile(open(f, encoding='utf-8').read(), f, 'exec')
    except SyntaxError as e:
        broken.append('%s 第 %s 行：%s' % (os.path.relpath(f, ROOT), e.lineno, e.msg))
if broken:
    bad('腳本語法錯誤', '\n'.join(broken))
else:
    good('腳本語法：%d 支都正確' % len(scripts))

# 2. 技能結構與 frontmatter
skill_dirs = sorted(d for d in glob.glob(p('skills', '*')) if os.path.isdir(d))
bad_skills = []
for sd in skill_dirs:
    name = os.path.basename(sd)
    sm = os.path.join(sd, 'SKILL.md')
    if not os.path.exists(sm):
        bad_skills.append(f'skills/{name} 缺少 SKILL.md')
        continue
    text = open(sm, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.S)
    if not m or 'name:' not in m.group(1) or 'description:' not in m.group(1):
        bad_skills.append(f'skills/{name}/SKILL.md 缺少合法 YAML frontmatter（name / description）')
if bad_skills:
    bad('技能格式檢查失敗', '\n'.join(bad_skills))
else:
    good('技能格式：%d 個技能都符合規範' % len(skill_dirs))

# 3. 文件裡寫到的路徑
missing = []
TOP = ('skills/', 'tools/')
for doc in ('AGENTS.md', 'README.md'):
    if not os.path.exists(p(doc)):
        missing.append('%s（檔案本身）' % doc)
        continue
    for ref in re.findall(r'`([^`\s]+)`', open(p(doc), encoding='utf-8').read()):
        if not ref.startswith(TOP) or '<' in ref or '*' in ref:
            continue
        if not os.path.exists(p(ref.rstrip('/'))):
            missing.append('%s 寫到 %s' % (doc, ref))
if missing:
    bad('文件寫到的路徑不存在', '\n'.join(sorted(set(missing))))
else:
    good('AGENTS.md、README.md 寫到的路徑都存在')

# 4. 公開 repo 安全與防洩漏檢查
SECRET = re.compile(r'gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN [A-Z ]*PRIVATE KEY-----')
PRIVATE_REF = re.compile(r'claude\.ai/artifact/(?!(.)\1{9,})[A-Za-z0-9]{10,}|[A-Za-z0-9._%+-]+@gmail\.com')
FORBIDDEN_FILES = {'firebase-config.json', '.env', '交接.md', '工作紀錄.md', 'private-notes.md'}
secret_hits, file_hits, ref_hits = [], [], []
self_rel = os.path.relpath(os.path.abspath(__file__), ROOT)
for dirpath, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d != '.git']
    for d in list(dirs):
        if d in ('handoff', 'docs', 'private-skills'):
            file_hits.append(os.path.relpath(os.path.join(dirpath, d), ROOT) + '/')
    for fn in files:
        f = os.path.join(dirpath, fn)
        rel = os.path.relpath(f, ROOT)
        if fn in FORBIDDEN_FILES:
            file_hits.append(rel)
        if os.path.getsize(f) > 20 * 1024 * 1024:
            continue
        try:
            s = open(f, encoding='utf-8').read()
        except (UnicodeDecodeError, OSError):
            continue
        if SECRET.search(s):
            secret_hits.append(rel)
        if rel != self_rel and PRIVATE_REF.search(s):
            ref_hits.append(rel)
if secret_hits:
    bad('檔案裡有像 token 或私鑰的字串，請移除並到 GitHub 撤銷那組 token', '\n'.join(secret_hits))
elif file_hits:
    bad('公開 repo 出現不該放的私人檔案或資料夾', '\n'.join(sorted(set(file_hits))))
elif ref_hits:
    bad('公開 repo 出現疑似私人聯絡信箱或 Artifact 網址', '\n'.join(sorted(set(ref_hits))))
else:
    good('公開 repo 安全檢查通過（無 token、私人檔案或私人連結）')

print('\n結果：%d 通過，%d 錯誤' % (len(OK), len(ERR)))
sys.exit(1 if ERR else 0)
