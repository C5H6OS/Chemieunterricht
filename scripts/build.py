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
for name in ['index.html','admin.html','assets']:
    source=ROOT/name; dest=OUT/name
    shutil.copytree(source,dest) if source.is_dir() else shutil.copy2(source,dest)
q=lambda p:'/'.join(quote(x,safe='') for x in p.split('/'))
esc=lambda s:html.escape(str(s),quote=True)
projects=[]
for kind in ['materialien','apps']:
    (OUT/kind).mkdir()
    for folder in sorted((ROOT/kind).iterdir()):
        if not folder.is_dir() or not (folder/'project.json').is_file(): continue
        slug=folder.name
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',slug): raise ValueError(f'Invalid slug: {folder}')
        meta=json.loads((folder/'project.json').read_text(encoding='utf-8'))
        if meta.get('kind',kind)!=kind: raise ValueError(f'Wrong project kind: {folder}')
        title=meta['title']; desc=meta.get('description',''); tag=meta.get('tag','')
        if not isinstance(title,str) or not title.strip() or not isinstance(desc,str) or not isinstance(tag,str): raise ValueError(f'Invalid metadata: {folder}')
        base=f'{kind}/{slug}/'; dest=OUT/kind/slug;dest.mkdir()
        p=dict(kind=kind,slug=slug,title=title,description=desc,tag=tag,url=base,files=[])
        if kind=='materialien':
            files=folder/'files'
            if files.is_dir():
                shutil.copytree(files,dest/'files')
                for f in sorted(files.rglob('*')):
                    if f.is_file():
                        rel=f.relative_to(files).as_posix(); p['files'].append(dict(name=rel,url='files/'+q(rel),size=f.stat().st_size))
            rows=''.join(f'<div class="file"><div><strong>{esc(f["name"])}</strong><small>{f["size"]/1024:.1f} KB</small></div><a class="btn plain" href="{esc(f["url"])}" download>Download ↓</a></div>' for f in p['files']) or '<p class="empty">Noch keine Dateien veröffentlicht.</p>'
            page=f'''<!doctype html><html lang="de-AT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)} | Chemieunterricht</title><link rel="stylesheet" href="../../assets/style.css"></head><body><header class="nav"><div class="wrap navin"><a class="brand" href="../../index.html">Chemieunterricht</a><nav class="links"><a href="../../index.html#materialien">Alle Materialien</a><a href="../../index.html#lernangebote">Lernangebote</a></nav></div></header><main><section class="minihero"><div class="wrap"><div class="eyebrow">{esc(tag or 'Materialprojekt')}</div><h1>{esc(title)}</h1><p>{esc(desc)}</p></div></section><section class="wrap section"><div class="panel"><h2>Dateien zum Download</h2>{rows}</div><a class="btn plain" href="../../index.html#materialien">← Zur Materialbibliothek</a></section></main></body></html>'''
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
# JS, not fetch: works when opening a local preview using file://.
(OUT/'assets/catalog.js').write_text('window.CHEMIE_CATALOG = '+json.dumps(projects,ensure_ascii=True)+';\n',encoding='utf-8')
(OUT/'.nojekyll').touch()
print(f'Built {len(projects)} projects into {OUT}')
