#!/usr/bin/env python3
"""Reads the /projects folders and (re)writes projects-data.js.

Runs automatically on GitHub (see .github/workflows/deploy.yml) every time you upload or delete a project.
You can also run it on your own computer:  python3 tools/build-projects.py   (needs:  pip install pillow)
"""
import os, re, json, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATS = {  # folder name -> (filter id used by the site, label shown on the cards)
    'branding':       ('branding',    'Branding'),
    'graphic-design': ('graphic',     'Graphic Design'),
    'packaging':      ('packaging',   'Packaging'),
    'social-media':   ('socialmedia', 'Social Media'),
    'web-app':        ('webapp',      'Web & App'),
    'video':          ('video',       'Video'),
}
EXTS = {'jpg', 'jpeg', 'png', 'webp', 'gif', 'avif'}

def nat(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]

def pretty(folder):
    t = re.sub(r'^\d+[\s._-]+', '', folder)
    t = re.sub(r'[-_]+', ' ', t).strip() or folder
    return t.title()

def url_path(rel):
    return '/'.join(quote(part, safe='') for part in rel.split('/'))

def card_ratio(path):
    try:
        from PIL import Image
        w, h = Image.open(path).size
        return f"{round(max(0.5, min(1.8, w / h)) * 1000)}/1000"
    except Exception:
        return '4/5'

def scan():
    found = []
    for folder, (slug, label) in CATS.items():
        cat_dir = os.path.join(ROOT, 'projects', folder)
        if not os.path.isdir(cat_dir):
            continue
        for name in sorted(os.listdir(cat_dir), key=nat):
            if name[:1] in '._':
                continue
            d = os.path.join(cat_dir, name)
            if not os.path.isdir(d):
                continue
            cover, images = None, []
            for f in sorted(os.listdir(d), key=nat):
                if not os.path.isfile(os.path.join(d, f)):
                    continue
                stem, ext = os.path.splitext(f)
                if ext[1:].lower() not in EXTS:
                    continue
                if stem.lower() == 'cover':
                    cover = f
                    continue
                images.append(f)
            if not images and not cover:
                continue
            if not images:
                images = [cover]
            cover_file = cover or images[0]
            title, desc = pretty(name), ''
            info = os.path.join(d, 'info.txt')
            if os.path.isfile(info):
                lines = open(info, encoding='utf-8-sig').read().strip().splitlines()
                if lines:
                    if lines[0].strip():
                        title = lines[0].strip()
                    desc = ' '.join(l.strip() for l in lines[1:] if l.strip())
            rel = f'projects/{folder}/{name}'
            found.append({
                '_sort': name, 'title': title, 'category': slug, 'catLabel': label, 'desc': desc,
                'ar': card_ratio(os.path.join(d, cover_file)),
                'cover': url_path(f'{rel}/{cover_file}'),
                'gallery': [{'src': url_path(f'{rel}/{f}')} for f in images],
            })
    found.sort(key=lambda p: nat(p['_sort']))
    for p in found:
        p.pop('_sort')
    return found

if __name__ == '__main__':
    data = scan()
    out = os.path.join(ROOT, 'projects-data.js')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(
"""/* Project list - generated automatically from the /projects folders (tools/build-projects.py).
   Used when the host has no PHP (GitHub Pages). On a PHP host the site reads the folders directly (api/projects.php). */
window.PROJECTS_DATA = """ + json.dumps(data, ensure_ascii=False, indent=2) + ";\n")
    with open(os.path.join(ROOT, 'projects-data.json'), 'w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
    print(f'{len(data)} project(s) written to projects-data.js / projects-data.json')
    for p in data:
        print(' -', p['catLabel'], '|', p['title'], '|', len(p['gallery']), 'image(s)')
