#!/usr/bin/env python3
"""Build static catalog and project pages; no dependencies."""
from pathlib import Path
import json, shutil, re, sys, html
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'_site'
if OUT != ROOT/'_site': raise SystemExit('Output directory must be _site inside repository')
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir(parents=True)
# Publish only public assets, never the administration editor.
(OUT/'assets').mkdir()
shutil.copy2(ROOT/'assets/style.css', OUT/'assets/style.css')
q=lambda p:'/'.join(quote(x,safe='') for x in p.split('/'))
esc=lambda s:html.escape(str(s),quote=True)
projects=[]
for kind in ['materialien','apps']:
    (OUT/kind).mkdir()
    if not (ROOT/kind).is_dir(): continue
    for folder in sorted((ROOT/kind).iterdir()):
        if not folder.is_dir() or not (folder/'project.json').is_file(): continue
        slug=folder.name
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',slug): raise ValueError(f'Invalid slug: {folder}')
        meta=json.loads((folder/'project.json').read_text(encoding='utf-8'))
        if meta.get('published',True) is False: continue
        if meta.get('kind',kind)!=kind: raise ValueError(f'Wrong project kind: {folder}')
        title=meta['title']; desc=meta.get('description',''); tag=meta.get('tag','')
        if not isinstance(title,str) or not title.strip() or not isinstance(desc,str) or not isinstance(tag,str): raise ValueError(f'Invalid metadata: {folder}')
        base=f'{kind}/{slug}/'; dest=OUT/kind/slug;dest.mkdir()
        p=dict(kind=kind,slug=slug,title=title,description=desc,tag=tag,url=base,files=[])
        if kind=='materialien':
            # Optional cover photo, separate from the downloadable materials.
            cover=folder/'cover.webp'
            if cover.is_file():
                shutil.copy2(cover,dest/'cover.webp')
                p['cover']=base+'cover.webp'
            files=folder/'files'
            if files.is_dir():
                shutil.copytree(files,dest/'files')
                for f in sorted(files.rglob('*')):
                    if f.is_file():
                        rel=f.relative_to(files).as_posix(); p['files'].append(dict(name=rel,url='files/'+q(rel),size=f.stat().st_size))
            rows=''.join(f'<div class="file"><div><strong>{esc(f["name"])}</strong><small>{f["size"]/1024:.1f} KB</small></div><a class="btn plain" href="{esc(f["url"])}" download>Download ↓</a></div>' for f in p['files']) or '<p class="empty">Noch keine Dateien veröffentlicht.</p>'
            page=f'''<!doctype html><html lang="de-AT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)}</title><link rel="stylesheet" href="../../assets/style.css"></head><body><header class="nav"><div class="wrap navin"><a class="brand" href="../../index.html">← Chemieunterricht</a></div></header><main><section class="minihero"><div class="wrap"><h1>{esc(title)}</h1><p>{esc(desc)}</p></div></section><section class="wrap section"><div class="panel"><h2>Dateien zum Download</h2>{rows}</div></section></main></body></html>'''
            (dest/'index.html').write_text(page,encoding='utf-8')
        else:
            entry=meta.get('entry','index.html')
            if not isinstance(entry,str) or any(x in ('','.','..') for x in entry.split('/')) or '\\' in entry or not entry.lower().endswith(('.html','.htm')) or not (folder/entry).is_file(): raise ValueError(f'Missing/invalid entry: {folder}')
            for f in folder.iterdir():
                if f.name=='project.json':continue
                if f.is_dir():shutil.copytree(f,dest/f.name)
                else:shutil.copy2(f,dest/f.name)
            p['entry']=entry;p['url']=base if entry=='index.html' else base+q(entry)
        projects.append(p)
# Render the public overview from published project metadata.
cards=[]
for p in projects:
    icon='↗' if p['kind']=='apps' else '↓'
    href=p['url'] + ('index.html' if p['url'].endswith('/') else '')
    if 'cover' in p:
        art=f'<div class="projectart" style="position:relative;background:#e8f3ee"><img src="{esc(p["cover"])}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;display:block" loading="lazy" decoding="async"></div>'
    elif p['slug']=='uv-perlen' and p['kind']=='materialien':
        art='<div class="projectart" aria-hidden="true"><svg viewBox="0 30 270 190"><defs><radialGradient id="ballGrad" cx="32%" cy="28%" r="75%"><stop offset="0%" stop-color="#d7c3ff"/><stop offset="55%" stop-color="#956df0"/><stop offset="100%" stop-color="#5f46c7"/></radialGradient></defs><text x="84" y="73" text-anchor="middle" class="uv-label">UV</text><path class="wave-line" d="M10 130 C20 99 30 99 40 130 S60 161 70 130 S90 99 100 130 S120 161 130 130 S150 99 160 130 S180 161 190 130"/><circle class="ball" cx="225" cy="130" r="36"/></svg></div>'
    else:
        art=f'<span class="projecticon" aria-hidden="true">{icon}</span>'
    cards.append(f'<a class="projectlink" href="{esc(href)}">{art}<div class="projectbody"><div class="projecttext"><h2>{esc(p["title"])}</h2><p>{esc(p["description"])}</p></div><span class="projectarrow" aria-hidden="true">›</span></div></a>')
template=(ROOT/'index.html').read_text(encoding='utf-8')
if '<!-- PROJECTS -->' not in template: raise ValueError('Missing project placeholder in index.html')
(OUT/'index.html').write_text(template.replace('<!-- PROJECTS -->','\n    '.join(cards)),encoding='utf-8')
(OUT/'.nojekyll').touch()
print(f'Built {len(projects)} public projects into {OUT}')
