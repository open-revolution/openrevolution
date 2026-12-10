# Worked example: converts the iMed Hugo site (source repo open-revolution/imedproject.org,
# cloned to SRC; HTML mirror from mirror.py in MIR) into Flowershow Markdown at the old paths under /imed.
# Paths are from the session that ran it; edit S before reuse. Usage: python3 imed2md.py <out-dir>
import os,re,sys,csv,html,subprocess,shutil,io
S='/private/tmp/claude-502/s/093932548701/scratchpad'
SRC=S+'/imed'; MIR=S+'/mirror/site'; OUT=sys.argv[1]
AUTH={'rosehadshar':'Rose Hadshar','sylviebarbier':'Sylvie Barbier','roberthart':'Robert Hart','laurieparma':'Laurie Parma','rufuspollock':'Rufus Pollock'}
def fm_split(t):
    m=re.match(r'---\n(.*?)\n---\n?(.*)',t,re.S)
    return (m.group(1),m.group(2)) if m else ('',t)
def fm_get(fm,k):
    m=re.search(r'(?m)^'+k+r':\s*(.*)$',fm); 
    return m.group(1).strip().strip('"\'') if m else None
def fix_links(b):
    if b.startswith('/') and not b.startswith('/imed/'): return '/imed'+b
    b=re.sub(r'https?://(?:www\.)?imedproject\.org(?=/)','',b)
    b=re.sub(r'(\]\()/(?!/|imed/)',r'\1/imed/',b)
    b=re.sub(r'''((?:src|href)=["'])/(?!/|imed/)''',r'\1/imed/',b)
    b=b.replace('{{ $.Site.BaseURL }}','/imed/')
    return b
def demote(b):
    # demote markdown and html headings one level so the page title is the only h1
    if not re.search(r'(?m)^# |<h1',b): return b
    out=[];fence=False
    for line in b.split('\n'):
        if line.startswith('```'): fence=not fence
        if not fence and re.match(r'#{1,5} ',line): line='#'+line
        out.append(line)
    b='\n'.join(out)
    for n in range(5,0,-1): b=re.sub(r'<(/?)h%d\b'%n,r'<\1h%d'%(n+1),b)
    return b
def nav(extra=''):
    return '<p class="book-nav"><a href="/imed">iMed</a>'+extra+'</p>\n\n'
def write(path,title,body,meta=None,crumb=''):
    rel=path.strip('/')
    f=os.path.join(OUT,(rel+'.md') if rel else 'index.md')
    if os.path.isdir(os.path.join(SRC,'content',rel)) or rel in ('blog','faq','news','research','proposals-database','categories','tags','about','who-we-are','contact','white-paper','horizon-scan'):
        f=os.path.join(OUT,rel,'index.md') if rel else os.path.join(OUT,'index.md')
    os.makedirs(os.path.dirname(f),exist_ok=True)
    fm=['---','title: '+json_str(title)]
    for k,v in (meta or {}).items():
        if v: fm.append(f'{k}: {json_str(v)}')
    fm.append('---\n')
    open(f,'w').write('\n'.join(fm)+'\n'+(nav(crumb) if rel else '')+body.strip()+'\n')
    return f
def json_str(s):
    import json; return json.dumps(str(s),ensure_ascii=False)
def mirror_title(path):
    p=os.path.join(MIR,path.strip('/'),'index.html') if path!='/' else os.path.join(MIR,'index.html')
    t=open(p,encoding='utf-8').read()
    m=re.search(r'<h1 class="page-title">(.*?)</h1>',t,re.S) or re.search(r'<h1[^>]*>(.*?)</h1>',t,re.S) or re.search(r'<title>(.*?)</title>',t,re.S)
    return (html.unescape(re.sub('<[^>]+>','',m.group(1))).strip() if m else ''), t
# index sources by title
src={}
for r,ds,fs in os.walk(SRC+'/content'):
    for f in fs:
        if not f.endswith('.md'): continue
        p=os.path.join(r,f); t=open(p,encoding='utf-8').read(); fm,b=fm_split(t)
        src.setdefault((fm_get(fm,'title') or '').strip(),[]).append((p,fm,b))
paths=[l.strip() for l in open(S+'/imed-paths.txt') if l.strip()]
done={}
def src_for(path,title):
    c=src.get(title,[])
    if len(c)==1: return c[0]
    sect=path.strip('/').split('/')[0]
    for p,fm,b in c:
        rel=os.path.relpath(p,SRC+'/content')
        if rel.startswith(sect+'/') or (sect.isdigit() and rel.startswith('blog/')): return (p,fm,b)
    return c[0] if c else None
posts=[]
for path in paths:
    title,h=mirror_title(path)
    s=src_for(path,title)
    if not s: continue
    p,fm,b=s; rel=os.path.relpath(p,SRC+'/content')
    if os.path.basename(p)=='_index.md': continue  # section pages handled below
    meta={'date':fm_get(fm,'date'),'description':fm_get(fm,'description')}
    body=demote(fix_links(b))
    crumb=''
    sect=path.strip('/').split('/')[0]
    if sect.isdigit() or rel.startswith('blog/'):
        a=re.findall(r'\w+',fm_get(fm,'authors') or '')
        by=', '.join(AUTH.get(x,x) for x in a)
        d=fm_get(fm,'date') or ''
        body=(f'*{d}'+(f' · by {by}' if by else '')+'*\n\n')+body
        crumb=' · <a href="/imed/blog">Blog</a>'
        posts.append((d,title,path,by,b))
    elif sect=='faq':
        crumb=' · <a href="/imed/faq">FAQ</a>'; meta['weight']=fm_get(fm,'weight')
    elif sect=='proposals-database':
        crumb=' · <a href="/imed/proposals-database">Proposals database</a>'
        meta.update({'start_date':fm_get(fm,'start_date'),'status':fm_get(fm,'status')})
        line=' · '.join(x for x in [fm_get(fm,'start_date') and '**Start:** '+fm_get(fm,'start_date'), fm_get(fm,'status') and '**Status:** '+fm_get(fm,'status')] if x)
        desc=fm_get(fm,'description')
        body=(line+'\n\n' if line else '')+(desc+'\n\n' if desc else '')+body
    elif sect=='research':
        crumb=' · <a href="/imed/research">Research</a>'
        if path.strip('/')=='research/proposals-database-view':
            rows=list(csv.reader(open(SRC+'/static/data/proposals_database.csv',encoding='utf-8',errors='replace')))
            cols=[0,1,2,3,4,5,6,7,8,9,11,12,13,14]
            def cell(r,i): return (r[i] if i<len(r) else '').replace('|','\\|').replace('\n',' ').strip()
            tbl=['| '+' | '.join(cell(rows[0],i) for i in cols)+' |','|'+'---|'*len(cols)]+['| '+' | '.join(cell(r,i) for i in cols)+' |' for r in rows[1:] if any(r)]
            body=body.strip()+'\n\nDownload: [CSV](/imed/data/proposals_database.csv) · [PDF](/imed/data/proposals_database.pdf)\n\n'+'\n'.join(tbl)
    write(path,title,body,meta,crumb); done[path]=1
# section pages
def secsrc(name):
    p=SRC+'/content/'+name+'/_index.md'
    return fm_split(open(p,encoding='utf-8').read()) if os.path.exists(p) else ('','')
fm,b=fm_split(open(SRC+'/content/_index.md').read())
slides=sorted(set(re.findall(r'img/(imed-front-png\.\d+\.png)',open(SRC+'/layouts/index.html').read())),key=lambda x:int(x.split('.')[1]))
home=('*This is the site of the iMed project (Innovating Medicines Entrepreneurship and Delivery, 2017-18), kept as it was at imedproject.org. For how this work fits into Open Revolution today, see [funding medicines](/funding/areas/medicines).*\n\n'
 +'![iMed](/imed/img/iMed-logo03.png)\n\n'+re.sub(r'(?m)^# ','## ',fix_links(b)).strip()
 +'\n\nDownload our slides and white paper: [Slides](/imed/data/iMed-slide-2018.pdf) · [White Paper](/imed/data/imed-white-paper.pdf)\n\n'
 +'\n\n'.join(f'![](/imed/img/{s})' for s in slides)
 +'\n\n## Contents\n\n* [About](/imed/about)\n* [Who we are](/imed/who-we-are)\n* [White paper](/imed/white-paper)\n* [Horizon scan report](/imed/horizon-scan)\n* [FAQ](/imed/faq)\n* [Blog](/imed/blog)\n* [Research](/imed/research): [funding mechanisms](/imed/research/funding-mechanisms), [proposals database](/imed/proposals-database), [glossary](/imed/research/glossary)\n* [Partners](/imed/partners)\n* [Contact](/imed/contact)\n\n---\n\n'
 +'This work is licensed under a [Creative Commons Attribution 3.0 License](http://creativecommons.org/licenses/by/3.0/) and is [open content](http://opendefinition.org/). iMed was a project of [Art/Earth/Tech](https://artearthtech.com/), funded by the Rockefeller Foundation.')
write('/','iMed: Access and Innovation for Medicines',home,{'description':'The iMed project (2017-18): remuneration rights, a two-part payment system for funding medicines.'}); done['/']=1
for name in ['about','horizon-scan','contact','research']:
    fm,b=secsrc(name); t=fm_get(fm,'title') or name.title()
    write('/'+name+'/',t,demote(fix_links(b)),{'date':fm_get(fm,'date')}); done['/'+name+'/']=1
fm,b=secsrc('white-paper')
write('/white-paper/',fm_get(fm,'title'),'[Download the white paper (PDF)](/imed/data/imed-white-paper.pdf)\n\n**Important Note:** This is a draft version. This document is still currently in progress and will evolve in the coming months.\n\n'+demote(fix_links(b)),{'date':fm_get(fm,'date')}); done['/white-paper/']=1
# who-we-are from rendered html
t=open(MIR+'/who-we-are/index.html',encoding='utf-8').read()
ev=re.findall(r'<div class="event">.*?<img src="([^"]+)".*?<h3>(.*?)</h3>(.*?)</div>\s*</div>',t,re.S)
parts=[]
for img,name,rest in ev:
    txt=subprocess.run(['pandoc','-f','html','-t','gfm-raw_html','--wrap=none'],input=rest,capture_output=True,text=True).stdout.strip()
    parts.append(f'## {html.unescape(name)}\n\n<img src="{fix_links(img) if img.startswith("/") else img}" alt="{html.unescape(name)}" width="120">\n\n{txt}')
write('/who-we-are/','Who we are','\n\n'.join(parts)); done['/who-we-are/']=1
# faq index: intro questions from _index, then list of all questions
fm,b=secsrc('faq'); items=[]
for path in paths:
    if path.startswith('/faq/') and path!='/faq/':
        p,f2,b2=src_for(path,mirror_title(path)[0]); items.append((int(fm_get(f2,'weight') or 99),fm_get(f2,'title'),path))
items.sort()
write('/faq/','FAQ','## Our most frequently asked questions\n\n'+fix_links(b).strip()+'\n\n## More questions\n\n'+'\n'.join(f'{w}. [{t}](/imed{p.rstrip("/")})' for w,t,p in items),{'date':fm_get(fm,'date')}); done['/faq/']=1
# proposals index
fm,b=secsrc('proposals-database'); props=[]
for path in paths:
    if path.startswith('/proposals-database/') and path!='/proposals-database/':
        p,f2,b2=src_for(path,mirror_title(path)[0]); props.append((fm_get(f2,'title'),path,fm_get(f2,'start_date'),fm_get(f2,'status'),fm_get(f2,'description')))
props.sort(key=lambda x:x[0].lower())
intro=('This database is a compilation of funding mechanisms similar to the remuneration right model made to date.\n\nEach summary reviews and compares existing and potential proposals and their funding mechanisms for pharmaceutical research and development.\n\n'
 'Proposals can be sorted according to their status, depending whether they have been **proposed** but are not active, currently **operational**, or have been either **completed** or **superseded**. This database was originally created as accompanying material for our first report: [the Horizon Scan Report](/imed/horizon-scan).\n\n'
 '[Proposals database table](/imed/research/proposals-database-view) · [Proposals database (csv)](/imed/data/proposals_database.csv) · [Proposals database (pdf)](/imed/data/proposals_database.pdf)\n\n')
write('/proposals-database/','Proposals database',intro+'\n\n'.join(f'### [{t}](/imed{p.rstrip("/")})\n\n'+' · '.join(x for x in [sd,st and '**Status:** '+st] if x)+('\n\n'+d if d else '') for t,p,sd,st,d in props),{'date':fm_get(fm,'date')}); done['/proposals-database/']=1
# blog, news, archives, categories, tags
posts.sort(reverse=True)
def summary(b):
    t=re.sub(r'<[^>]+>',' ',b); t=re.sub(r'[#*_>\[\]()!]','',t); t=' '.join(t.split()); return (t[:250]+'...') if len(t)>250 else t
bl='\n\n'.join(f'### [{t}](/imed{p.rstrip("/")})\n\n*{d}'+(f' · by {by}' if by else '')+f'*\n\n{summary(b)}' for d,t,p,by,b in posts)
write('/blog/','Blog',bl); done['/blog/']=1
for name in ['categories','tags']:
    write(f'/{name}/',name.title(),'The iMed blog had no '+name+'. See the [blog](/imed/blog).'); done[f'/{name}/']=1
nfm,nb=fm_split(open(SRC+'/content/news/remuneration-right-distribution.md').read())
write('/news/','News',f'### [{fm_get(nfm,"title")}](/imed/news/remuneration-right-distribution)\n\n*{fm_get(nfm,"date")}*'); done['/news/']=1
missing=[p for p in paths if p not in done]
print('written',len(done),'missing',missing)
# static assets
for d in ['img','data']:
    shutil.copytree(SRC+'/static/'+d,os.path.join(OUT,d),dirs_exist_ok=True)
