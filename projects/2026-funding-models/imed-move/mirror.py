# Worked example: mirrors every page in a live site's sitemap (plus linked assets) to <out-dir>, logging status per path.
# Usage: python3 mirror.py <out-dir>
import re,sys,os,urllib.request,urllib.parse,time
BASE='https://imedproject.org'; OUT=sys.argv[1]
def get(u):
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (site-archive)'})
    try:
        r=urllib.request.urlopen(req,timeout=30); return r.status,r.headers.get('content-type',''),r.read(),r.geturl()
    except urllib.error.HTTPError as e: return e.code,'',b'',u
    except Exception as e: return 0,str(e),b'',u
sm=get(BASE+'/sitemap.xml')[2].decode()
queue=['/']+re.findall(r'<loc>([^<]*)',sm)+['/sitemap.xml','/index.xml','/404.html','/robots.txt','/favicon.ico']
seen=set(); log=[]
def norm(href,cur):
    href=href.strip()
    if not href or href.startswith(('#','mailto:','javascript:','data:','tel:')): return None
    u=urllib.parse.urljoin(BASE+cur,href); p=urllib.parse.urlparse(u)
    if p.netloc not in ('imedproject.org','www.imedproject.org'): return None
    return p.path or '/'
while queue:
    path=queue.pop(0)
    if path in seen: continue
    seen.add(path)
    st,ct,body,final=get(BASE+urllib.parse.quote(path,safe='/%'))
    fp=urllib.parse.urlparse(final).path
    log.append(f'{st}\t{path}\t{fp if fp!=path else ""}\t{ct}')
    if st!=200: continue
    ishtml='html' in ct
    rel=urllib.parse.unquote(fp).lstrip('/')
    if fp.endswith('/') or rel=='': rel+='index.html'
    elif ishtml and not os.path.splitext(rel)[1]: rel+='/index.html'
    dest=os.path.join(OUT,rel); os.makedirs(os.path.dirname(dest),exist_ok=True)
    open(dest,'wb').write(body)
    if ishtml or 'css' in ct or 'xml' in ct:
        t=body.decode('utf-8','replace')
        refs=re.findall(r"""(?:href|src|data-src|poster)\s*=\s*["']([^"']+)["']""",t)+re.findall(r"""url\(\s*["']?([^"')]+)""",t)
        for s_ in re.findall(r"""srcset\s*=\s*["']([^"']+)""",t): refs+=[x.strip().split(' ')[0] for x in s_.split(',')]
        for h in refs:
            n=norm(h,fp)
            if n and n not in seen: queue.append(n)
    time.sleep(0.05)
open(os.path.join(OUT,'..','mirror-log.tsv'),'w').write('\n'.join(log))
print(len(seen),'fetched')
