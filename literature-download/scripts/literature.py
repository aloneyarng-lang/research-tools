"""Search -> review candidates.json -> download -> audit. No implicit inclusion."""
import argparse, csv, hashlib, json, os, re, sys, time, unicodedata
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
import requests
import pymupdf

def timestamp(): return datetime.now(timezone.utc).isoformat()
def read(p): return json.loads(p.read_text(encoding='utf-8-sig')) if p.exists() else []
def save(p,x):
    tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8');os.replace(tmp,p)
def norm(s):return ''.join(c for c in unicodedata.normalize('NFKC',s).casefold() if c.isalnum())
def doi(s):return re.sub(r'^https?://(?:dx\.)?doi.org/','',s.strip().lower())
def key(r):return doi(r.get('doi','')) or r.get('id') or norm(r.get('title',''))
def request(url,**kwargs):
    for attempt in range(3):
        r=requests.get(url,timeout=(15,45),**kwargs)
        if r.status_code==429 or r.status_code>=500:
            r.close()
            if attempt==2:raise ValueError('来源限流或服务失败，已停止此请求')
            time.sleep(2**attempt);continue
        if r.status_code>=400:
            status=r.status_code;r.close();raise ValueError('HTTP '+str(status))
        return r
def check(path):
    data=path.read_bytes()
    if b'%PDF-' not in data[:1024]:raise ValueError('非PDF内容')
    m=re.search(rb'/Linearized\s+[\d.]+\s*/L\s+(\d+)',data[:1024])
    if m and int(m[1])>len(data):raise ValueError('PDF长度不足，可能下载截断')
    with pymupdf.open(path) as pdf:
        if pdf.needs_pass or len(pdf)<1:raise ValueError('PDF加密或页数为0')
        if pdf.is_repaired:raise ValueError('PDF结构需要修复，暂不算成功')
        for p in pdf:p.get_text()
        return {'sha256':hashlib.sha256(data).hexdigest(),'pages':len(pdf),'bytes':len(data),'first_page_text':pdf[0].get_text()[:6000]}
def export(root,rows):
    fields=['id','doi','title','authors','journal','year','decision','reason','role','status','path','sha256','downloaded_from','downloaded_at','error']
    with (root/'catalog.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
def search(root,args):
    rows=read(root/'candidates.json');known={key(x):x for x in rows};cursor='*';got=0
    token=os.environ.get('OPENALEX_API_KEY');headers={'Authorization':'Bearer '+token} if token else {}
    try:
        while got<args.limit:
            params={'search':args.query,'per_page':min(100,args.limit-got),'cursor':cursor}
            with request('https://api.openalex.org/works',params=params,headers=headers) as response:data=response.json()
            works=data.get('results',[])
            if not works:break
            for w in works:
                words=sorted((pos,word) for word,positions in (w.get('abstract_inverted_index') or {}).items() for pos in positions)
                loc=w.get('primary_location') or {};journal=(loc.get('source') or {}).get('display_name','')
                urls=[x['pdf_url'] for x in [w.get('best_oa_location') or {},*w.get('locations',[])] if x and x.get('pdf_url')]
                row={'id':w['id'],'doi':doi(w.get('doi') or ''),'title':w.get('title') or '',
                     'authors':'; '.join((x.get('author') or {}).get('display_name','') for x in w.get('authorships',[])),
                     'journal':journal,'year':w.get('publication_year'),'abstract':' '.join(word for pos,word in words),
                     'pdf_urls':list(dict.fromkeys(urls)),'decision':'review','reason':'','role':'unclassified','status':'candidate'}
                if key(row) not in known:rows.append(row);known[key(row)]=row
            got+=len(works);save(root/'candidates.json',rows)
            cursor=(data.get('meta') or {}).get('next_cursor')
            if not cursor:break
            if not token:
                print('无OPENALEX_API_KEY，仅获取首个游标页。');break
            time.sleep(.2)
    finally:
        save(root/'candidates.json',rows);export(root,rows)
        with (root/'search-log.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps({'query':args.query,'time':timestamp(),'received':got},ensure_ascii=False)+'\n')
    print('候选总数',len(rows))
def download(root,args):
    rows=read(root/'candidates.json');folder=root/'pdfs';folder.mkdir(exist_ok=True)
    hashes={}
    for r in rows:
        if r.get('path'):
            path=(root/r['path']).resolve()
            if not path.is_relative_to(root):raise ValueError('文献路径越界')
            if path.is_file():
                try:hashes[check(path)['sha256']]=r['path']
                except (ValueError,RuntimeError):pass
    for r in rows:
        if r.get('decision')!='include':continue
        if r.get('path'):
            path=(root/r['path']).resolve()
            try:
                info=check(path)
                if info['sha256']==r.get('sha256'):continue
            except (OSError,ValueError,RuntimeError):pass
        urls=list(r.get('pdf_urls') or [])
        if r.get('pdf_url'):urls.insert(0,r['pdf_url'])
        email=os.environ.get('UNPAYWALL_EMAIL')
        if email and r.get('doi'):
            try:
                with request('https://api.unpaywall.org/v2/'+quote(doi(r['doi']),safe=''),params={'email':email}) as resp:u=resp.json()
                urls.extend(x['url_for_pdf'] for x in [u.get('best_oa_location') or {},*u.get('oa_locations',[])] if x and x.get('url_for_pdf'))
            except (ValueError,requests.RequestException):r['resolver_error']='Unpaywall查询失败'
        r['status']='failed';errors=[]
        ident=hashlib.sha256(key(r).encode()).hexdigest()[:12]
        title=re.sub(r'[\\/:*?"<>|\x00-\x1f]','_',r.get('title','paper')).strip(' .')[:85] or 'paper'
        target=folder/(title+'__'+ident+'.pdf');tmp=folder/(ident+'.part')
        for url in dict.fromkeys(urls):
            if not url.startswith(('https://','http://')):continue
            try:
                with request(url,stream=True,headers={'User-Agent':'literature-download/1.0'}) as resp:
                    with tmp.open('wb') as f:
                        for block in resp.iter_content(1024*256):f.write(block)
                    length=resp.headers.get('Content-Length')
                    if length and not resp.headers.get('Content-Encoding') and tmp.stat().st_size!=int(length):raise ValueError('传输长度不符')
                info=check(tmp);sha=info['sha256']
                if sha in hashes:tmp.unlink();path=hashes[sha]
                else:
                    if target.exists():raise ValueError('目标文件已存在且未验证为相同内容，保留原文件')
                    os.replace(tmp,target);path=target.relative_to(root).as_posix();hashes[sha]=path
                r.update(status='downloaded',path=path,sha256=sha,pages=info['pages'],downloaded_from=url,downloaded_at=timestamp(),error='');break
            except (OSError,ValueError,RuntimeError,requests.RequestException) as exc:
                errors.append(type(exc).__name__+': '+(str(exc) if not isinstance(exc,requests.RequestException) else '网络请求失败'))
            finally:
                if tmp.exists():tmp.unlink()
        if r['status']=='failed':r['error']='; '.join(errors) or '没有可用全文直链'
        save(root/'candidates.json',rows);export(root,rows)
    export(root,rows);print('成功',sum(r.get('status')=='downloaded' for r in rows),'失败',sum(r.get('status')=='failed' for r in rows))
def audit(root,args):
    report=[]
    for path in sorted((root/'pdfs').glob('*.pdf')):
        try:item={'path':path.relative_to(root).as_posix(),'valid':True,**check(path)}
        except (OSError,ValueError,RuntimeError) as exc:item={'path':path.relative_to(root).as_posix(),'valid':False,'error':str(exc)}
        report.append(item)
    save(root/'audit.json',report);print('PDF',len(report),'有效',sum(r['valid'] for r in report))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--workdir',required=True,type=Path)
    sub=p.add_subparsers(dest='command',required=True)
    s=sub.add_parser('search');s.add_argument('--query',required=True);s.add_argument('--limit',type=int,default=100)
    sub.add_parser('download');sub.add_parser('audit');a=p.parse_args()
    root=a.workdir.resolve();root.mkdir(parents=True,exist_ok=True)
    if a.command=='search' and a.limit<1:p.error('limit必须为正数')
    {'search':search,'download':download,'audit':audit}[a.command](root,a)
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,requests.RequestException) as exc:
        print('停止：'+(str(exc) if not isinstance(exc,requests.RequestException) else '网络请求失败，未输出含凭证的URL'),file=sys.stderr);sys.exit(2)
