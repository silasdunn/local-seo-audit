"""Small, dependency-free website SEO audit CLI."""
import argparse, json, re
from html.parser import HTMLParser
from urllib.request import urlopen, Request
from urllib.parse import urljoin, urlsplit

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.title=''; self.in_title=False; self.meta={}; self.links=[]; self.h1=0; self.images=0; self.missing_alt=0; self.schema=False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='title': self.in_title=True
        if tag=='meta': self.meta[a.get('name','').lower()]=a.get('content','')
        if tag=='h1': self.h1+=1
        if tag=='a' and a.get('href'): self.links.append(a['href'])
        if tag=='img': self.images+=1; self.missing_alt+=int('alt' not in a)
        if tag=='script' and a.get('type')=='application/ld+json': self.schema=True
    def handle_endtag(self, tag):
        if tag=='title': self.in_title=False
    def handle_data(self, data):
        if self.in_title: self.title+=data

def analyze(html, url):
    p=Page(); p.feed(html); issues=[]
    if not p.title.strip(): issues.append('Add a descriptive page title.')
    if not p.meta.get('description'): issues.append('Add a meta description.')
    if p.h1!=1: issues.append('Review heading structure; expected one primary H1.')
    if p.missing_alt: issues.append('Review images missing alt attributes.')
    if not p.schema: issues.append('Consider relevant structured data such as LocalBusiness.')
    if not p.meta.get('viewport'): issues.append('Add a mobile viewport declaration.')
    if urlsplit(url).scheme!='https': issues.append('Use HTTPS.')
    if not re.search(r'(?:\+1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}', html): issues.append('No US-format phone number detected; verify contact information manually.')
    return {'url':url,'title':p.title.strip(),'description':p.meta.get('description',''),'h1_count':p.h1,'images':p.images,'missing_alt':p.missing_alt,'json_ld_present':p.schema,'links':len(p.links),'recommendations':issues}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('url'); args=ap.parse_args()
    if urlsplit(args.url).scheme not in ('http','https'): ap.error('Provide an http or https URL.')
    try:
        with urlopen(Request(args.url,headers={'User-Agent':'LocalSEOAudit/0.1'}),timeout=15) as r:
            html=r.read(2_000_000).decode(r.headers.get_content_charset() or 'utf-8',errors='replace'); result=analyze(html,r.geturl())
        print(json.dumps(result,indent=2))
    except (OSError,ValueError) as e: ap.exit(1,f'Audit failed: {e}\n')
if __name__=='__main__': main()
